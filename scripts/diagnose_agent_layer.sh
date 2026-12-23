#!/usr/bin/env bash
# Agent-layer doctor — the uptime probe says the corpus stopped; this says why.
#
# promotable() is fail-closed on a panel opinion (pipelines/audit/promotion.py),
# so whenever the agent layer degrades to rules-only nothing new can ever be
# published — while ingest, the publisher and every other probe stay green.
# Degradation is always loud on stderr (pipelines/llm_budget.py), so the cause
# is in the logs; this collects the public symptoms and the host evidence.
#
# Usage: scripts/diagnose_agent_layer.sh [days]      (default: 3 days of logs)
# Runs the host half over SSH when infra/.vps_ip exists, else locally.
set -uo pipefail
cd "$(dirname "$0")/.."

DAYS=${1:-3}
STALE_H=72   # same threshold as .github/workflows/uptime.yml

echo "→ public surfaces (no SSH needed)"
python3 - "$STALE_H" <<'PY'
import datetime, json, sys, urllib.request

stale_h = float(sys.argv[1])
BASE = "https://globalpeace.ai/api/public"
now = datetime.datetime.now(datetime.timezone.utc)


def get(path):
    # the edge 403s the default python-urllib agent — send a real one
    req = urllib.request.Request(f"{BASE}/{path}", headers={"User-Agent": "gpai-doctor/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def age_h(ts):
    t = datetime.datetime.fromisoformat(ts.replace("Z", "+00:00"))
    return (now - t).total_seconds() / 3600


def probe(label, fn):
    try:
        h = fn()
    except Exception as exc:  # noqa: BLE001 — a dead surface is a finding, not a crash
        print(f"  {label:<16} {'unreachable':>12}   ✗ {type(exc).__name__}")
        return None
    if h is None:
        print(f"  {label:<16} {'empty':>12}   ✗ nothing published")
        return None
    mark = "✓" if h < stale_h else "✗ frozen"
    print(f"  {label:<16} {h:>9.1f}h ago   {mark}")
    return h


def newest(rows, field):
    stamps = [r[field] for r in rows if r.get(field)]
    return min(age_h(s) for s in stamps) if stamps else None


publisher = probe("publisher", lambda: age_h(get("meta")["last_complete_at"]))
corpus = probe("corpus", lambda: newest(get("events"), "last_updated"))
hra = probe("hra position", lambda: age_h((get("hra/position") or {})["created_at"]))
solutions = probe("solutions", lambda: newest(get("solutions"), "created_at"))

agents = [a for a in (corpus, hra, solutions) if a is not None]
print()
if publisher is None or len(agents) < 3:
    print("  ✗ VERDICT: could not read every public surface — diagnosis incomplete.")
    print("    Treat this as unknown, never as healthy; check the edge before the agent layer.")
    sys.exit(4)
if publisher < stale_h and min(agents) >= stale_h:
    print(f"  ✗ VERDICT: publisher alive, agent layer dead for ~{min(agents) / 24:.0f}d.")
    print("    Promotion is fail-closed on the panel, so nothing new can be published.")
    print("    The host section below has the cause.")
    sys.exit(2)
if publisher >= stale_h:
    print("  ✗ VERDICT: the publisher itself is stale — this is not an agent-layer fault.")
    print("    Check the pipeline timer and R2 credentials first (docs/DARK_ORIGIN.md).")
    sys.exit(3)
print("  ✓ VERDICT: corpus is advancing; the agent layer is doing its job.")
PY
verdict=$?

echo
probe_host() {
  cat <<'REMOTE'
cd /opt/gpai 2>/dev/null || cd "$HOME/Documents/Github/Peace" 2>/dev/null || exit 1
env_file=infra/.env
kill_switch=$(grep -c '^GPAI_LLM_DISABLED=[^0]' "$env_file" 2>/dev/null)
has_key=$(grep -c '^ANTHROPIC_API_KEY=.\+' "$env_file" 2>/dev/null)
[ "$kill_switch" = "0" ] && echo "  kill switch       not set            ✓" \
                         || echo "  kill switch       GPAI_LLM_DISABLED  ✗ agent layer off by hand"
[ "$has_key" = "1" ]     && echo "  ANTHROPIC_API_KEY present            ✓" \
                         || echo "  ANTHROPIC_API_KEY MISSING            ✗ every call fails, caught, rules-only"
ver=$(.venv/bin/python -c 'import anthropic; print(anthropic.__version__)' 2>/dev/null)
[ -n "$ver" ] && echo "  anthropic package $ver              ✓" \
              || echo "  anthropic package MISSING            ✗ ImportError → run_panel() returns None"
.venv/bin/python - <<'INNER' 2>/dev/null || echo "  budget state      (none — no agent stage has ever run here)"
import datetime, json, pathlib
d = json.loads(pathlib.Path("pipelines/.state/llm_budget.json").read_text())
print(f"  budget today      {d.get('calls', 0)}/120 calls on {d.get('date')}")
now = datetime.datetime.now(datetime.timezone.utc)
# throttle() stamps on ATTEMPT, not on success: a failed stage still burns its
# 24h window, so a broken key retries only once a day. These are the next slots.
for stage, ts in sorted((d.get("ts") or {}).items()):
    due = datetime.datetime.fromisoformat(ts) + datetime.timedelta(hours=24)
    left = (due - now).total_seconds() / 3600
    print(f"  {stage:<17} next run {'now' if left <= 0 else f'in {left:.1f}h'}")
INNER
REMOTE
}

log_grep() {
  cat <<REMOTE
log_dir=/var/log/gpai; [ -d "\$log_dir" ] || log_dir="\$HOME/Library/Logs/gpai"
echo
echo "→ log evidence (last $DAYS days, \$log_dir)"
files=\$(ls -1t "\$log_dir"/pipelines-*.log 2>/dev/null | head -$DAYS)
[ -n "\$files" ] || { echo "  (no pipeline logs found)"; exit 0; }
grep -hoE 'llm_budget: [A-Za-z_ ]+|LLM layer unavailable|outside daily AI window|desks: [a-z ]+|[A-Za-z]*(Error|Exception)' \$files \
  | sort | uniq -c | sort -rn | head -12 | sed 's/^/  /'
REMOTE
}

if [[ -f infra/.vps_ip ]]; then
  VPS_IP=$(cat infra/.vps_ip)
  echo "→ origin host (root@$VPS_IP)"
  { probe_host; log_grep; } | ssh -o ConnectTimeout=10 root@"$VPS_IP" bash -s \
    || echo "  ✗ could not reach the origin host over SSH"
else
  echo "→ this machine (no infra/.vps_ip — not an operator machine for the VPS)"
  { probe_host; log_grep; } | bash
fi

echo
case $verdict in
  2) echo "✗ agent layer down. Fix the ✗ above. Note the throttle windows: a failed"
     echo "  stage still burns its 24h slot, so clear pipelines/.state/llm_budget.json"
     echo "  (the \"ts\" block) to retry on the next window instead of tomorrow." ;;
  3) echo "✗ publisher stale — start with the pipeline timer, not the agent layer." ;;
  4) echo "✗ diagnosis incomplete — public surfaces unreadable. Unknown, not healthy." ;;
  *) echo "✓ nothing to do." ;;
esac
exit "$verdict"
