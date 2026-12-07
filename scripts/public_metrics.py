"""Public-metrics reporter: the figures any outside party can verify.

Reads only the public, unauthenticated snapshot API that the edge worker
serves (docs/DARK_ORIGIN.md) and prints the measured state of the platform.
No credentials, no origin access, no database: a jury, a reviewer or a
research partner can run this against production and reproduce every number
we publish about ourselves.

    python scripts/public_metrics.py              # human-readable report
    python scripts/public_metrics.py --markdown   # Markdown table
    python scripts/public_metrics.py --json       # machine-readable

Used to generate the figures in docs/applications/: award and registration
submissions quote this script's output rather than hand-counted numbers, so
a stale claim in a submission is a reproducible discrepancy rather than an
unverifiable assertion.

Deliberately absent: any visitor, traffic or unique-user metric. Visitor IPs
are never stored and the basemap is proxied so the tile host never sees
visitors (docs/SECURITY.md). The absence is a privacy decision, not a gap,
so it is reported as such rather than silently omitted.
"""
import argparse
import collections
import json
import sys
import urllib.error
import urllib.request

BASE = "https://globalpeace.ai/api/public"
TIMEOUT = 60
UA = "globalpeace-public-metrics/1.0 (+https://globalpeace.ai)"

# Endpoint to what it answers. Every figure below traces to one of these.
ENDPOINTS = {
    "meta": "/meta",
    "events": "/events?limit=5000",
    "solutions": "/solutions",
    "hra": "/hra/position",
}


def get(path: str):
    req = urllib.request.Request(f"{BASE}{path}", headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return json.loads(resp.read())


def collect(base: str = BASE) -> dict:
    global BASE
    BASE = base
    raw = {}
    for name, path in ENDPOINTS.items():
        try:
            raw[name] = get(path)
        except (urllib.error.URLError, json.JSONDecodeError, TimeoutError) as exc:
            print(f"✗ {name} ({path}): {exc}", file=sys.stderr)
            raw[name] = None

    meta, events = raw["meta"] or {}, raw["events"] or []
    solutions, hra = raw["solutions"] or [], raw["hra"] or {}

    status = collections.Counter(e.get("verification_status") for e in events)
    countries = collections.Counter(e.get("country") for e in events)
    kinds = collections.Counter(e.get("event_type") for e in events)
    langs = collections.Counter(e.get("source_language") for e in events)
    # A human decision is a verification_status no machine may ever write:
    # pipelines can only move an event out of `unverified` into
    # `ai_corroborated` (docs/REVIEW_SECURITY_POLICY.md).
    machine_only = {"unverified", "ai_corroborated"}
    human_decided = [e for e in events if e.get("verification_status") not in machine_only]

    return {
        "generated_at": meta.get("generated_at"),
        "last_complete_at": meta.get("last_complete_at"),
        "snapshot_complete": meta.get("complete"),
        "snapshot_keys": meta.get("keys"),
        "events_published": len(events),
        "events_by_status": dict(status.most_common()),
        "events_human_decided": len(human_decided),
        "countries_published": len(countries),
        "countries_by_events": dict(countries.most_common()),
        "event_types": dict(kinds.most_common()),
        "source_languages": dict(langs.most_common()),
        "solution_situations": len(solutions),
        "solution_approaches": sum(len(s.get("approaches", [])) for s in solutions),
        "solution_countries": len({s.get("country") for s in solutions}),
        "hra_countries_with_vitals": len(hra.get("vitals") or {}),
        "hra_priorities": len(hra.get("priorities") or []),
        "hra_position_at": hra.get("created_at"),
        "visitors": None,  # never measured: see module docstring
    }


def render_markdown(m: dict) -> str:
    def pct(n, d):
        return f"{100 * n / d:.1f} %" if d else "n/d"

    total = m["events_published"]
    by_status = ", ".join(f"{k} {v}" for k, v in m["events_by_status"].items())
    rows = [
        ("Snapshot público gerado em", m["generated_at"] or "n/d"),
        ("Eventos publicados com rasto de verificação", f"{total}, em {m['countries_published']} países"),
        ("Repartição por estado de verificação", by_status or "n/d"),
        ("Eventos com decisão humana registada",
         f"{m['events_human_decided']} ({pct(m['events_human_decided'], total)} do corpo publicado)"),
        ("Propostas de paz publicadas",
         f"{m['solution_approaches']} abordagens em {m['solution_situations']} situações "
         f"({m['solution_countries']} países)"),
        ("Países com sistemas vitais avaliados", m["hra_countries_with_vitals"]),
        ("Prioridades ativas do Agente de Direitos Humanos", m["hra_priorities"]),
        ("Línguas de origem processadas",
         ", ".join(f"{k} {v}" for k, v in m["source_languages"].items()) or "n/d"),
        ("Tipos de evento", ", ".join(f"{k} {v}" for k, v in m["event_types"].items()) or "n/d"),
        ("Visitantes únicos", "deliberadamente não medido (IPs nunca armazenados)"),
    ]
    out = ["| Indicador | Valor |", "|---|---|"]
    out += [f"| {k} | {v} |" for k, v in rows]
    return "\n".join(out)


def render_text(m: dict) -> str:
    lines = [f"globalpeace.ai public metrics @ {m['generated_at']}", ""]
    for key, value in m.items():
        if key == "visitors":
            lines.append(f"{key:32} never measured (privacy decision)")
        elif isinstance(value, dict):
            lines.append(f"{key:32} {json.dumps(value, ensure_ascii=False)}")
        else:
            lines.append(f"{key:32} {value}")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", default=BASE, help=f"API base (default: {BASE})")
    ap.add_argument("--markdown", action="store_true", help="Markdown table for submissions")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args()

    metrics = collect(args.base)
    if metrics["events_published"] == 0 and metrics["generated_at"] is None:
        print("✗ no public data reachable. Is the edge serving snapshots?", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(metrics, ensure_ascii=False, indent=2))
    elif args.markdown:
        print(render_markdown(metrics))
    else:
        print(render_text(metrics))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
