"""AI audit runner.

    python -m audit.run                # transparent rules only
    python -m audit.run --with-desks   # + continental desks: 6 analyst agents per continent
    python -m audit.run --panel-size 3 # fewer panelists per desk (cost control)
    python -m audit.run --dry-run      # compute, print, post nothing
"""
import argparse
import json
import os
import sys
from datetime import datetime, timezone

import httpx

from .continents import group_by_desk
from .criteria import audit_event, recency
from .desks import run_panel
from .promotion import promotable

import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0, str(_Path(__file__).parent.parent))
from common import api_headers  # noqa: E402

API_URL = os.environ.get("GPAI_API_URL", "http://localhost:8000")

# A rules-only cycle still writes an ai_audit, but with no llm_opinion — and
# promotable() refuses to promote without a panel. Because `ai_audit is None`
# never matches such an event again, its one promotion chance is spent in
# whatever cycle happened to ingest it. The desks window has to re-open these
# explicitly or they stay unpublishable for good. Capped per desk: the panel
# digests a whole desk in one prompt and desks.py drops a lens whose output
# hits max_tokens, so an unbounded backlog would cost the panel, not just time.
BACKLOG_PER_DESK = int(os.environ.get("GPAI_REAUDIT_BACKLOG_PER_DESK", "25"))


def awaiting_panel(all_events: list[dict], now: datetime) -> list[dict]:
    """Unverified events carrying a rules-only audit: freshest first, capped
    per desk. Stale events are left out because promotable() rejects them on
    recency, so re-auditing one could not change its outcome."""
    cands = [
        e for e in all_events
        if e.get("verification_status") == "unverified"
        and e.get("ai_audit") is not None
        and not ((e["ai_audit"].get("llm_opinion") or {}).get("panelists"))
        and recency(e["date_time"], now)[0] != "stale"
    ]
    cands.sort(key=lambda e: e["date_time"], reverse=True)
    out: list[dict] = []
    for desk_events in group_by_desk(cands).values():
        out.extend(desk_events[:BACKLOG_PER_DESK])
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--with-desks", action="store_true",
                    help="deploy the continental analyst panels (6 agents per desk)")
    ap.add_argument("--panel-size", type=int, default=6)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    resp = httpx.get(f"{API_URL}/events", params={"limit": 1000}, timeout=30, headers=api_headers())
    resp.raise_for_status()
    all_events = resp.json()
    unaudited = [e for e in all_events if e.get("ai_audit") is None]
    backlog = awaiting_panel(all_events, datetime.now(timezone.utc))
    print(f"{len(unaudited)} unaudited event(s), "
          f"{len(backlog)} awaiting a panel opinion", file=sys.stderr)

    # Continental desks: one panel of analyst agents per continent with work.
    # AI stages run at most once per GPAI_DESKS_INTERVAL_H (default daily) —
    # ingestion and the transparent rules stay on every cycle, they are free.
    # Decided before the rules pass because it decides what the rules pass is
    # for: outside the window, re-auditing the backlog would only rewrite the
    # same rules-only verdict it already carries.
    import llm_budget
    has_work = bool(unaudited or backlog)
    desks_due = args.with_desks and has_work and llm_budget.throttle(
        "desks_run", llm_budget.interval_h("GPAI_DESKS_INTERVAL_H", 24.0))
    if args.with_desks and has_work and not desks_due:
        print("desks: outside daily AI window — rules-only this cycle", file=sys.stderr)
    targets = unaudited + (backlog if desks_due else [])

    # 1. transparent rules for every event (corroboration is recomputed against
    # the current corpus, so a backlog event can pass on counts it missed)
    audits: dict[str, dict] = {}
    for ev in targets:
        audits[ev["event_id"]] = audit_event(ev, all_events)
        ev["_rules_audit"] = audits[ev["event_id"]]

    # 2. run the panels
    if desks_due:
        panels_ran = 0
        for desk, desk_events in sorted(group_by_desk(targets).items()):
            print(f"[desk:{desk}] digest of {len(desk_events)} event(s), "
                  f"deploying {args.panel_size} analysts", file=sys.stderr)
            panel = run_panel(desk, desk_events, args.panel_size)
            if panel is None:
                print(f"[desk:{desk}] LLM layer unavailable — rules only", file=sys.stderr)
                continue
            panels_ran += 1
            for ev in desk_events:
                res = panel.get(ev["event_id"])
                audit = audits[ev["event_id"]]
                audit["engine"] += f"+desk:{desk}x{panel['_panelists_ran']}"
                audit["llm_opinion"] = {
                    "desk": desk, "panelists": panel["_panelists_ran"],
                    "concerns": res["concerns"] if res else [],
                    "consensus_count": res["consensus_count"] if res else 0,
                    "digest_notes": panel["_digest_notes"],
                    "model": llm_budget.PANEL_MODEL,
                }
                if res and res["concerns"]:
                    audit["reasons"] += res["concerns"]
                    if audit["verdict"] == "credible_recent":
                        audit["verdict"] = "needs_additional_verification"  # doubt only downgrades

        # No desk reached a panel: the window went unused, and promotion is
        # fail-closed on a panel opinion, so burning it here stalls publication
        # for a whole interval on what may be a transient fault.
        if panels_ran == 0:
            llm_budget.release("desks_run")

    counts: dict[str, int] = {}
    promoted = 0
    for ev in targets:
        audit = audits[ev["event_id"]]
        counts[audit["verdict"]] = counts.get(audit["verdict"], 0) + 1
        label = f"[{audit['verdict']}] {ev['title'][:60] or ev['event_id'][:8]}"
        if args.dry_run:
            print(label)
            continue
        r = httpx.post(f"{API_URL}/events/{ev['event_id']}/audit", json=audit, timeout=30, headers=api_headers())
        r.raise_for_status()
        if promotable(audit["signals"], audit.get("llm_opinion"), ev):
            pr = httpx.post(f"{API_URL}/events/{ev['event_id']}/ai-corroborate", timeout=30, headers=api_headers())
            if pr.status_code == 200:
                promoted += 1
                label += " -> ai_corroborated"
        print(label)
    counts["promoted_ai_corroborated"] = promoted
    print(json.dumps(counts))


if __name__ == "__main__":
    main()
