# Internal Backlog

Mission anchor: the competitive advantage is **promoting peace** — machine
power generates and promotes solutions at scale; a named human remains the
accountable signature on every outbound action (docs/GOVERNANCE.md;
docs/references/apdsi-un-charter-reform.md, Art. 86-C). AI proposes, humans
dispose, the system keeps receipts.

Status markers: `[ ]` todo · `[~]` partial · `[x]` done (kept for context).

---

## P0 — Operational trust (do first)

The platform is live at globalpeace.ai; these make it dependable.

- [ ] **Migrate origin off the laptop** — VPS or small cloud box running the
      compose stack + tunnel; laptop closing currently takes the data layer down
- [ ] **Alembic migrations** — replace startup `create_all` + manual `ALTER TABLE`
- [x] **Deploy guard** — `deploy.sh` that refuses to run off `main`
      (compose rebuild + `wrangler deploy` as one ritual); branch flow is dev → main
- [x] **Scheduled pipeline runs** — ingestion 4x/day at fixed UTC times
      (05:00/12:00/17:00/23:00), audit after each ingest run. Was every 30 min
      on `OnUnitActiveSec`; retimed 2026-12-01 after measuring that ReliefWeb
      publishes ~69 reports/day in working-hours blocks, so 48 runs/day bought
      no freshness the ±7-day corroboration window could even use. Fixed
      `OnCalendar` times also keep runs clear of the 03:30 backup, which a
      drifting interval could not guarantee.
- [x] **Anthropic API credentials on the pipeline host** — activates the six
      continental audit desks (code shipped, degrades to rules-only today)
- [~] **LLM cost guardrails** (incident 2026-11-01→03: ~$187 in two days —
      6 desks × 6 Opus panelists every 30 min + full solutions redrafts; key
      `gpai-audit-desks` revoked). Nota D (DPO, 2026-11-04): incident also
      logged in the MBU DPO register — Anthropic is a processor in this
      pipeline and must be declared as such (see D15 below). Shipped: central `pipelines/llm_budget.py` — drafting model
      claude-sonnet-5 (GPAI_LLM_MODEL) with claude-haiku-4-5 for high-volume
      desk panels (GPAI_LLM_PANEL_MODEL), daily call cap **120**
      (GPAI_LLM_DAILY_CALL_CAP), kill switch (GPAI_LLM_DISABLED=1), desks /
      HRA self-audit / HRA statement / solutions all throttled to **24h**
      (GPAI_DESKS_INTERVAL_H, GPAI_HRA_AUDIT_INTERVAL_H,
      GPAI_HRA_STATEMENT_INTERVAL_H, GPAI_SOLUTIONS_INTERVAL_H), solutions
      redraft only when a situation's event set changes; cap/disable degrade
      loudly to rules-only. (These figures were last corrected against the
      code on 2026-12-01 — the entry previously claimed cap 400 and 6h/3h
      HRA intervals, which no longer matched `llm_budget.py`.) Because every
      agent stage is 24h-throttled, pipeline run frequency does not move LLM
      spend at all — only the daily cap and the throttles do. Remaining (action:
      Ricardo, Anthropic Console): dedicated workspace with monthly spend
      limit, auto-reload off, one key per service; check usage-by-model.
      Future: Batch API for desks (50% cheaper, audits don't need realtime).
- [ ] **Cloudflare Access on review APIs** — reviewer login via Access,
      identity from `cf-access-authenticated-user-email`; then open
      `/api/review/*` at the edge for remote reviewers
- [x] **Backups** — nightly systemd timer on the VPS (03:30 UTC, `pg_dump` +
      Neo4j export, 14-day local retention) **plus off-site to R2** via a
      bucket-scoped token (rclone remote `r2` → gpai-backups; verified
      2026-11-02, dump present in R2). Note: the actor graph is empty until
      the SIPRI portal CSV is loaded (P1) — 0-byte neo4j exports are accurate.
- [x] **Monitoring** — GitHub Actions uptime probe hourly at :30 (was every
      15 min; the staleness threshold it guards is 36h, so four probes an hour
      detected nothing a single one would miss)
      (.github/workflows/uptime.yml): edge health, origin through tunnel
      (catches tunnel drop), public feed end-to-end, security boundary (origin
      must 403 without secret). Workflow failure emails the repo owner.
- [x] Workers gateway + Tunnel live; origin secret-gated; public allowlist at edge

## P1 — Intelligence depth

- [~] **Privacy page corrections — DPO desvio D15** (P1, due 2026-11-07
      08:10; raised when globalpeace.ai entered the MBU DPO inventory as a
      confirmed MBU project). The privacy page claimed the site collects no
      personal data from visitors (frontend/src/Privacy.tsx), but the map sent
      every visitor's IP to `demotiles.maplibre.org` (undisclosed third party),
      the controller was not named, and processors were not declared.
      Fixed 2026-11-04, awaiting DPO check: `/map/*` edge proxy
      (edge/gateway) fetches glyphs+tiles without forwarding client headers
      and rewrites the TileJSON, so visitor IPs never reach the tile host;
      Privacy.tsx now names MBU iNtelligence, Lda (NIPC 506988198, Évora,
      contact@globalpeace.ai) as controller, declares Cloudflare (edge, USA),
      Anthropic (LLM auditing, USA) and Hetzner (backend, DE/EU) as
      processors, states the US-transfer basis (DPF / SCC), and records that
      public contributions are human-reviewed only (verified in code: nothing
      in pipelines/ reads the Contribution table, so no form-side AI notice
      is required). DPO to verify: transfer-basis wording and processor list;
      deploy to production (main) after the check.
- [x] **UCDP GED connector** — token granted 2026-11-08 (UCDP_API_TOKEN in
      infra/.env, 5,000 req/day); `ucdp-ged` source ingests release 26.1 since
      2025-12-01 with structured country/type/coordinates (settlement-precision
      only); immutable releases walked once (`.state/ucdp-*.done`), bump
      `ucdp_version` for the next release
- [ ] **ACLED connector** — register for API access; conflict-event ingestion +
      the cross-check target the audit matrix already names
- [ ] **UNHCR data portal connector** — refugee/displacement figures
      (the other named cross-check primary)
- [x] **Source expansion** — remaining pilot countries (SS, CD, HT feeds),
      local-language/independent outlets per region
- [x] **Global country registry** — full ISO-3166 alias table
      (`pipelines/ingest/countries.py`), word-boundary longest-first matching;
      all six continental desks cover every registered country. UN News global
      feed added as the first keyless worldwide source.
- [x] **RELIEFWEB_APPNAME registration** — ReliefWeb's site and RSS sit behind
      an AWS WAF browser challenge (HTTP 202 + `x-amzn-waf-action: challenge`),
      which silently starved ingestion from ~Oct 10. The sanctioned path is the
      REST API with an approved appname. Requested 2026-10-31, **approved
      2026-12-01** (`andorinho-globpeaceai…`, in infra/.env on both copies);
      `reliefweb-global` now returns its full 50-item slice with structured
      `primary_country.iso3` attribution. Worldwide reports come back as iso3
      `wld`, which is deliberately absent from the registry — those items are
      skipped rather than attributed to a guessed country.
- [x] **Silent agent-layer outage, 21 days** (2026-12-02 → 12-23) — the pipeline
      host's Anthropic key began being rejected on 2026-12-02 (146
      `AuthenticationError` in the last three days of logs alone). Every call
      failed, was caught, and the pipeline continued rules-only: ingest and the
      publisher stayed healthy, so the corpus froze at 170 events while
      `meta.json` kept refreshing and every uptime probe stayed green. Two
      compounding causes, both fixed: `throttle()` stamped on *attempt*, so each
      failed stage still burned its 24 h window and the desks retried only once
      a day (`release()` now re-opens a window no model was reached in —
      regression-tested); and no probe watched the thing that actually matters,
      publication (`uptime.yml` now alarms when no published event has changed
      in 72 h). `scripts/diagnose_agent_layer.sh` reports both halves — public
      symptoms without any access, host cause over SSH. Remaining: the kill
      switch and an exhausted cap are still externally indistinguishable from a
      quiet world; neither is currently alarmed.
- [x] **Promotion starvation fix** (2026-12-01) — the public corpus had been
      frozen at 78 events across 9 countries. `audit.run` selected only events
      with `ai_audit is None`, but promotion is fail-closed on a panel opinion
      and the desks run once daily, so an event ingested in any other cycle
      got a rules-only audit, left the selector forever and could never be
      promoted. `repromote.py` could not rescue it either — it reads a stored
      `llm_opinion` that was never written. At 48 runs/day against one desks
      window roughly 1 event in 48 was publishable. `awaiting_panel()` now
      re-opens unverified rules-only events when a panel is actually due,
      freshest first and capped per desk (GPAI_REAUDIT_BACKLOG_PER_DESK=25)
      so the backlog cannot truncate the digest. No promotion criterion
      changed — fail-closed and the exposure gates are untouched.
- [ ] **Geolocation extraction** — place names → coordinates with explicit
      precision flags (country/admin1/exact); map already renders the distinction
- [x] **Server-side dedupe** — unique `primary_source_url` on events (alembic
      `8f3d2c41b7e9`); POST /events answers 409 on a known source URL and the
      ingester counts it as a dup. Local sqlite ledger kept as a fast pre-check.
- [x] **Country pages + timeline** — `#/country/<ISO2>` for every country:
      mini-map, month-grouped timeline with lazy public verification trails,
      HRA vitals, solutions, SIPRI transfers; linked from home cards, map
      popups, HRA and solutions blocks. Full ISO2 centroid table (global
      events now render on the map).
- [ ] **Load real SIPRI export** — connector shipped; needs the portal CSV;
      UNROCA connector as second arms-data source
- [~] Actor graph — Neo4j live with SUPPLIED edges; next: conflict parties,
      mediators, humanitarian-access relationships from reviewed events

## P2 — Solutions Engine (the differentiator)

Everything here produces `recommendation`-type information (docs/DATA_MODEL.md):
drafted by machine, dispatched by an accountable human, auditable end to end.

- [x] **Situation clustering** — group reviewed events into situations
      (country + period + theme) as the unit solutions attach to
- [x] **Solution generator** (shipped beyond spec: political + economic lensed agents, falsification conditions, public rendering) — per situation, AI drafts preventive options from
      the playbook in docs/ARCHITECTURE.md (activate dialogue channels, mediator
      contacts, civilian protection, humanitarian assistance, disinformation
      correction, local-organisation support) — every option carries cited
      evidence, confidence, and what would make it wrong
- [ ] **Scenario modeller** — conditional scenarios with explicit uncertainty;
      never rendered as forecasts of fact
- [ ] **Briefing generator** — auditable, source-linked briefing documents for
      institutional contacts (informational / preventive / urgent levels)
- [ ] **Dispatch workflow** — reviewer approves a drafted solution → routed to a
      maintained registry of verified institutional contacts; append-only
      dispatch log (who approved, what, to whom, when)
- [ ] **Outcome tracking** — record which recommendations were acted on and
      what changed; the feedback loop that proves impact
- [ ] **Mediator/contact registry** — vetted organisations per region, with
      consent and channel preferences

- [~] **HRA follow-ups** — hard expiry granted (2027-01-11); open: provisional-vetted as corroborators, header-identity rejection at Access activation — decide whether provisional-vetted sources may count
      as corroborating publishers (they cannot promote); reject header-asserted
      reviewer identity in code at Access activation (policy-bound); review the
      HRA's standing exposure/bias observations each cycle
## P3 — Scale & community

- [ ] **Contribution moderation queue UI** — triage view across all public
      submissions (per-event view shipped)
- [ ] **Multilingual UI + validated translation** for critical content
- [ ] **Edge caching** — public feed in KV; rate limiting at the Worker
- [ ] **Actor-graph explorer UI** — relationships view per docs/DATA_MODEL.md
      (evidence + uncertainty, never rankings)
- [ ] **Institutional model** — publish methodology; scientific/peace council
      structure; annual external audit plan (docs/GOVERNANCE.md)

## Development environment (DevEx)

- [x] **GitHub remote + CI** — push the repo; Actions running `tsc --noEmit`,
      frontend build, backend import check, pipeline unit tests on PRs to dev/main
- [~] **Test suites** — pipeline units + governance invariants green in CI; API integration tests and vitest still open — pytest for API (review/evidence/audit invariants are the
      crown jewels: retraction gate, claim→fact only via verified, honeypot),
      parser tests (ingest, SIPRI fixture), vitest for frontend
- [ ] **Pre-commit hooks** — ruff + eslint/prettier
- [ ] **Task runner** — `justfile`/Makefile: `just up`, `just ingest`,
      `just audit`, `just deploy`
- [ ] **Staging environment** — second Worker env (`env.staging`) +
      `origin-staging` tunnel hostname
- [ ] **Secrets documentation** — what lives where (wrangler secrets,
      infra/.env, tunnel credentials), rotation steps
- [x] dev/main branch flow; secrets gitignored and verified out of history

## Shipped since this backlog was written (not originally listed)

- [x] Source-vetting subsystem (3-lens panel, trust registry, append-only audit log, ratification CLI; Radio Dabanga ratified)
- [x] Human Rights Agent: vitals immune system, development self-auditor, published positions (its 3 findings decided: parity fix, hard expiry, actor-graph bounds)
- [x] Continental audit desks (6 desks x 6 lensed agents) + fail-closed, exposure-gated machine corroboration (ai_corroborated tier)
- [x] Public verification trails + compliance layer (docs/COMPLIANCE.md, closed-context agents, sanitized public data)
- [x] Public frontend at globalpeace.ai (map, trust-ladder legend, HRA panel, peace approaches, contribution form)
- [x] IOM connector + migrant-casualty cross-check; verification-status color ladder (DESIGN.md)
