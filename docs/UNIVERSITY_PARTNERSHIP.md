# University Partnership — System Audit & Research Brief

**globalpeace.ai · MBU iNtelligence, Lda** (NIPC 506988198, Évora, Portugal)
**Audit date:** 2026-12-01 · **Licence:** AGPL-3.0 · **Repository:** public

> **This document is part of the platform documentation.** It is written to
> stay true as the system changes: every factual claim below names the file
> that owns it, and that file — not this page — is the source of truth. When
> the documentation or the code changes, this document is updated in the same
> commit. See [Keeping this document true](#keeping-this-document-true).

---

## 1. Why you are reading this

We are an open, auditable peace-intelligence platform. We are asking a
university partner for two specific things that we cannot produce well on our
own, and that we believe are genuinely interesting research objects:

1. **Optimised internal use cases, from the human perspective.** We have built
   the machine side. What we lack is disciplined knowledge of how analysts,
   humanitarian staff, local peace actors and diplomats would actually *use*
   this — where a machine-corroborated claim helps a human decision, and where
   it quietly makes that decision worse.
2. **Research criteria for the open stack.** We make irreversible design
   choices (what may be auto-published, how corroboration is counted, how
   agent doubt is aggregated) against our own reasoning. We want those
   criteria contested, formalised and, where possible, measured.

We are not asking for endorsement. We are asking to be audited, and to be
given better criteria than the ones we invented.

This document is the honest state of the system — including what is broken.

---

## 2. Mission and the line we do not cross

globalpeace.ai transforms verified information into understanding, dialogue
and preventive action, while protecting communities and keeping critical
decisions under human responsibility. It detects risks of violence early,
improves understanding between communities, amplifies local solutions and
supports evidence-based diplomatic decisions. The approach is locally led,
inclusive, and focused on prevention, trust, justice and institutional
strengthening. *(Source: `README.md`)*

It is **not** an autonomous agent that makes diplomatic decisions. It supports
existing UN structures for prevention, mediation, peacebuilding and
peacekeeping — it does not replace them. Final decisions remain human,
institutional and legally accountable.

Every prioritising agent in the system is bound to four published anchors,
injected into its prompt from a single source of truth
(`pipelines/norms.py`, doctrine in `docs/PRIORITIZATION.md`):

| Anchor | Source | Operational meaning |
|---|---|---|
| **Prevention first** | A New Agenda for Peace (UNSG, 2023) | Earlier, closer to the affected community, de-escalating outranks later, remote, reactive |
| **Information integrity** | Global Digital Compact (A/RES/79/1) | Blackouts and unverifiable periods are risk signals, never absence of risk |
| **Civilian impact first** | DPG Standard, indicator 9 | Population impact and health-system strain outweigh strategic, economic or reputational considerations |
| **Machines propose, humans dispose** | APDSI UN Charter-reform letter (Art. 86-C spirit) | Agent output is advisory input to a human decision, never a final ranking of countries or peoples |

Any agent that orders or emphasises anything must be able to say which anchor
drove the choice. Deterministic sorters implement the same anchors in code and
must cite them in comments when weights change.

---

## 3. Partnership goals

### 3.1 What we are asking for

**Goal A — Human-perspective use cases.** Structured descriptions of real
decisions that a real role has to make, which this data could inform. We want
the *decision*, not the feature request. See the intake template in §10.1.

**Goal B — Research criteria for the open stack.** Formal, testable criteria
for the open questions in §9. Where a criterion can be measured, we will
implement it and publish the measurement. Where it cannot, we want to know
that too.

### 3.2 What we offer in return

- **A live, instrumented system** under AGPL-3.0, with a public repository,
  CI-gated releases and append-only decision logs that an external party can
  inspect.
- **Co-authorship and attribution** on any criteria adopted; adopted criteria
  are published with their provenance, the same way our normative anchors are.
- **A real research object**: an agentic verification pipeline in production,
  with its failures documented rather than hidden (§8).
- **No funding strings.** Our funding policy forbids any funder influencing
  verification, criteria or the Human Rights Agent's published positions
  (`docs/FUNDING.md`). That protection extends to research partners: we want
  your criteria, and you do not acquire editorial power by giving them.

### 3.3 What we will not accept

Work that requires closing the source, restricting the data commons, or
producing country rankings. The platform publishes per-country absolute
conditions, never a league table.

---

## 4. The agents

Four distinct agent systems run inside the platform. **None of them can verify
anything** — verification is exclusively a human decision recorded through the
review router (`backend/app/routers/events.py`).

### 4.1 Continental audit desks — six desks × six lenses

*Source: `pipelines/audit/desks.py`, lenses in `pipelines/audit/continents.py`*

Six desks (africa, asia, europe, north_america, south_america, oceania); every
registered country maps to exactly one desk, enforced by test. A desk deploys
six independent agents over the *same* reporting digest, each with a distinct
analytical lens:

| Lens | What it scrutinises |
|---|---|
| `source_criticism` | Originating vs citing source; institutional distance; editorial constraints. A credible publisher citing another dataset verifies nothing. |
| `methodology` | How figures were produced — ACLED "affected people", IPC phases, UNHCR registration vs estimates; unit confusion; double counting |
| `regional_context` | Regional plausibility against geography, actors, access constraints, seasonal patterns; what only local sources could confirm |
| `corroboration` | Independence of corroboration — do supporting reports trace to a single upstream source? Names which primary dataset a human must check |
| `temporal_consistency` | Coverage periods vs publication dates; stale figures re-reported as current; trends built on incomparable windows |
| `humanitarian_impact` | Impact claims against the methodology of their source; distinguishes "affected" from "displaced" from "targeted" |

**The output of a panel is doubt, never confidence.** Concerns raised
independently by two or more panelists count as panel consensus. Any concern
downgrades a `credible_recent` verdict to `needs_additional_verification`.
A panel can never upgrade a verdict. Agents are instructed not to manufacture
doubt where none exists, never to speculate about actors' intent, and never to
rank countries.

### 4.2 The Human Rights Agent — three organs

*Source: `pipelines/hra/`, doctrine in `docs/HUMAN_RIGHTS_AGENT.md`*

An independent agent that audits the platform itself.

**Organ 1 — the immune system** (`vitals.py`). Deterministic and fully
auditable, **not an LLM**. Tracks five vital systems per country: civilian
safety, population stability, food security, health system, humanitarian
access. Every tracked event contributes signal weighted by the verification
ladder (verified 1.0 → ai_corroborated 0.6 → unverified 0.25), decayed on a
14-day half-life, amplified by reported civilian impact. Response levels
escalate watch → concern → alarm. A breach triggers a prioritised list of
diplomatic actions from a preventive playbook, each citing its evidence
events.

**Constitutional line:** alarm-level actions are *flagged for human dispatch*.
The agent prioritises immediately; it never contacts any external party
itself.

**Organ 2 — the development auditor** (`dev_audit.py`). A Claude agent that
audits our own criteria files, security policy, governance docs and recent
commits for exposure risks to individuals, country-treatment bias,
human-accountability drift and manipulation surface. Advisory and published;
it cannot change platform behaviour.

**Organ 3 — the published position** (`run.py`). Recomputes vitals, re-audits
development, drafts a grounded position statement and publishes it without
operator pre-approval, within publication rules (no personal data, no
exact-location inference, no rankings). Its history is append-only and public:
the agent's position over time is itself a public record, and **its critiques
of the platform are published verbatim alongside its position.**

This is the control we would most like a university to attack. An
in-house agent that audits its own operator is a structurally suspicious
arrangement, however sincerely built.

### 4.3 Source vetting panel — three lenses, unanimity required

*Source: `pipelines/vetting/analyzer.py`, registry in `pipelines/vetting/registry.yaml`*

New internet sources are examined by three independent lenses — `provenance`
(who publishes: ownership, funding transparency, corrections practice),
`integrity` (fabrication markers, sensationalism vs sourcing, internal
contradictions), and `manipulation` (templated or synthetic text, impossible
sourcing chains, engagement-optimised framing, coordinated narrative pushing).

Promotion doctrine: a source becomes `vetted` **only on a unanimous panel with
low manipulation risk**. Provisional vetted sources are never
promotion-eligible for events; human-ratified ones are, under a stricter
corroboration requirement.

### 4.4 Solutions engine — two lenses

*Source: `pipelines/solutions/engine.py`*

For each situation, a `political` and an `economic` agent each draft 2–3
concrete approaches — dialogue formats, mediation tracks, regional-organisation
engagement, humanitarian financing, market stabilisation, livelihood
protection. Hard rules: use only the digest and cite evidence event IDs;
enabling actors are **institutions only, never a named individual**; include
real risks and what would make the approach wrong; never reward aggression;
never propose anything that endangers civilians or identifiable communities.

---

## 5. The runs

*Source: `scripts/run_pipelines.sh`, timers in `scripts/migrate_origin.sh`*

Production is a single Hetzner VPS in the EU. It runs **four times a day at
fixed UTC times — 05:00, 12:00, 17:00, 23:00** — on `systemd` `OnCalendar`
timers rather than an interval, so runs never drift into each other or into
the backup window.

| Job | Cadence | Notes |
|---|---|---|
| Pipelines + publish | 05:00 / 12:00 / 17:00 / 23:00 UTC | `Persistent=true` catches up one missed run after downtime |
| Backup to object storage | 03:30 UTC daily | `pg_dump` + graph export, 14-day local retention, off-site copy |
| Uptime / freshness / security probe | Hourly at :30 | Never on the hour, so it cannot race a run mid-publish |
| Dependency + security audit | Mondays 06:00 UTC | `pip-audit` and `npm audit` |

Each run executes six stages in order: drain public contributions → ingest →
audit (desks) → human rights agent → solutions engine → publish snapshots.
A single-flight lock prevents overlap and is treated as stale after 60
minutes.

**This cadence was set empirically, on 2026-12-01.** It was previously every
30 minutes. We measured that our principal source publishes ~69 reports/day in
working-hours blocks, while the corroboration window that gates publication is
±7 days — so 48 runs a day bought no freshness that anything downstream could
use. Coverage now rests on page size rather than run frequency: a 100-item
fetch spans ~35 hours against a widest gap of 7. The two are coupled, and that
coupling is documented at both sites.

---

## 6. The pipelines

*Source: `pipelines/`, architecture in `docs/ARCHITECTURE.md`, data model in `docs/DATA_MODEL.md`*

```
sources → ingest → classify → audit (rules) → audit (desks) → promotion gate
                                                                    ↓
   public snapshots ← publish ← solutions ← human rights agent ← human review
```

**Ingest.** Connectors for REST APIs (ReliefWeb v2), curated academic datasets
(UCDP GED — immutable releases walked once), and RSS/Atom. Country attribution
is structural where the source provides it (`primary_country.iso3`), and
word-boundary longest-first alias matching otherwise. **Items naming no
country are skipped and logged, never guessed.** Worldwide reports arrive
tagged with a pseudo-country that is deliberately absent from the registry, so
they stay uncountried rather than being attributed to a guess.

**Classification.** Deterministic keyword classification into event types —
English and French today, because much of the reporting on our pilot countries
is French; the roadmap targets 5–10 languages and every one is added as
visible rules, never as a model. An ML classifier may later *propose* labels,
but transparent rules remain the explainable baseline. Unmatched items are
skipped, never guessed.

**Everything ingested is a claim.** Confidence is a property of the source,
not a verdict. Nothing is an observed fact until the verification layer says
so.

**Dedupe** is server-side on a unique `primary_source_url`, with a local
ledger as a fast pre-check.

**Publish.** The origin has **zero inbound paths** (`docs/DARK_ORIGIN.md`): no
tunnel, SSH only. It pushes static snapshots outbound to object storage, and
an edge worker serves every public read. Visitors never reach the origin, and
an exploitable bug in the API framework is unreachable from the internet.
Non-production copies carry an environment guard that makes publishing
impossible — added after a 2026-11-08 incident in which a development copy
published its data over production snapshots.

---

## 7. Internal processes: how a claim becomes publishable

*Source: `docs/AUDIT_CRITERIA.md`, `pipelines/audit/promotion.py`*

| Signal | Rule |
|---|---|
| Source tier | institutional / vetted_ratified / vetted_provisional / unknown |
| Recency | fresh < 3 days · recent ≤ 14 days · stale thereafter |
| Corroboration | other events, same country, ±7 days, from a **different originating publisher** — title-derived, not domain-derived, so three agencies on one clearing-house count as three |
| Specificity | has title, source URL, location, actors |
| Cross-check matrix | displacement → UNHCR · conflict events → ACLED · prices → FEWS NET · "affected N people" → per ACLED methodology |

Under an interim regime (`docs/REVIEW_SECURITY_POLICY.md`), events meeting
strict criteria may be published as `ai_corroborated` — **explicitly labelled
machine corroboration, never human verification, never overriding a human
decision.** Two controls bound it, both originating from the Human Rights
Agent's audit of the platform:

- **Fail-closed**: promotion is withheld unless an analyst panel actually ran
  with zero consensus objections. No panel, no promotion.
- **Exposure-gated**: events naming actors, or carrying coordinates more
  precise than city level, are never auto-published. They require a human.

Machine promotion is recorded in the same append-only decision trail as human
reviews, attributed to the pipeline, and the trail is publicly readable
per event. Machines may only ever move an event *from* `unverified`; any human
decision — verified, disputed, retracted — is untouchable by code.

**Public participation never trains anything.** Contributions enter a
moderation queue behind a honeypot, rate limit, size cap and PII screen;
nothing is auto-incorporated, and no pipeline stage reads the contributions
table (`docs/GOVERNANCE.md`).

---

## 8. The kill switch and cost governance

*Source: `pipelines/llm_budget.py`*

This section exists because we got it wrong first. Between 1 and 3 November
2026 the platform spent roughly **$187 in two days** — six desks of six
frontier-model panelists every 30 minutes, around the clock, plus full
solutions redrafts each cycle. The key was revoked and every agent call now
passes through one guardrail module.

**Three independent brakes:**

| Control | Mechanism | Duration |
|---|---|---|
| **Manual kill switch** | `GPAI_LLM_DISABLED=1` | Indefinite — stays off until unset. Takes effect at the next run, so ≤ 7 hours |
| **Daily call cap** | 120 agent calls per UTC day, persisted across runs | Degrades for the remainder of the UTC day; **self-rearms at 00:00 UTC**, so ≤ 24 hours |
| **Per-stage throttles** | Desks, HRA audit, HRA statement and solutions each run at most once per 24 h; a stage that reaches no model re-opens its window | Rolling 24 h per stage |

Plus two forms of redundant-work suppression: a fingerprint check so solutions
are redrafted only when a situation's event set actually changed, and a
recorded-on-success rule so a *failed* attempt is retried next cycle rather
than skipped forever.

That last rule did not originally hold for the throttles themselves, and the
gap is instructive. `throttle()` stamped its timestamp on *attempt*, so a stage
that failed still consumed its 24 h window. When the pipeline host's API key
began being rejected on 2026-12-02, the desks retried once a day, failed, and
re-armed the throttle — and because promotion is fail-closed on a panel
opinion, publication stopped entirely. Every uptime probe stayed green: the
publisher kept refreshing snapshots of a corpus that never changed. It ran that
way for 21 days. Two fixes followed: `release()`, which re-opens a window no
model was reached in, and a probe that alarms when the published corpus stops
advancing rather than when the publisher stops running.

**The general lesson we would like challenged:** a brake that cannot tell "I
chose not to run" from "I could not run" converts an outage into a silence. Our
other two brakes still share that shape — a kill switch and an exhausted cap
look identical, from the outside, to a platform with nothing to say.

**Three properties we consider non-negotiable, and would like challenged:**

1. **Degradation, not shutdown.** When a brake engages, ingestion, the
   transparent rules engine and publishing all continue. Only the agent layer
   falls back. The platform never goes dark because it ran out of budget.
2. **Loud, never silent.** Every brake prints the reason and the counter to
   stderr. A system that quietly stops thinking is more dangerous than one
   that stops visibly.
3. **Fail-closed on publication.** Because promotion requires a panel, a
   disabled agent layer means *nothing new is published* — it does not mean
   things are published unexamined.

Model tiering is also a cost control: a mid-tier model drafts public-facing
text, a small fast model runs the high-volume internal doubt-generation.
Because every agent stage is throttled to 24 hours, **run frequency does not
move agent spend at all** — only the cap and the throttles do.

---

## 9. What is weak — open problems for research

We would rather hand you the failures than the brochure. All of the following
are current as of 2026-12-01.

### 9.1 Coverage is narrow, and the narrowness is structural

The published corpus is **78 events across 9 countries**. Measured against the
900 most recent reports from our principal source, every country we publish is
genuinely among the most-reported crisis countries — there are no false
positives. But **16 of the top 25 are missing**, including Afghanistan, Syria,
Myanmar, Nigeria, Lebanon and Somalia. Coverage concentrates on five pilot
countries with dedicated feeds.

*Research question:* corroboration requires a second independent publisher in
the same country within ±7 days. In thinly-reported crises that threshold may
be structurally unreachable — the places with least reporting are the places
most in need of early warning. **Is our corroboration rule systematically
biased against under-reported conflicts, and what is the defensible
alternative?** Our current mitigation (a parity fallback to national
statistical services and regional-organisation monitoring) is asserted, not
validated.

### 9.2 A promotion deadlock we found while preparing this document

Promotion is fail-closed on a panel opinion, but the work selector only picked
up events never audited before, while the panels run once per 24 hours. An
event ingested in any other cycle received a rules-only audit, left the
selector permanently, and could never be promoted. The system eventually
reached a state with *zero* unaudited events, which also short-circuited the
panels — so the pipeline woke up 48 times a day and did nothing that could
reach the public. **79 events sat fully audited and permanently unpublishable.**

Fixed on 2026-12-01 by re-opening rules-only events when a panel is actually
due, bounded per desk so a backlog cannot truncate the panel digest. No
promotion criterion was changed.

*Why we are telling you:* this is the characteristic failure mode of
staged agentic systems — not a wrong answer, but a **silent liveness failure**
in which every component reports healthy while the product is frozen. Our
monitoring did not catch it, because the freshness probe watches publish
completion, which refreshed on every empty run. **How should an agentic
pipeline be instrumented so that "running" is distinguishable from
"producing"?** We consider this the single most valuable research question in
this document.

### 9.3 Controls asserted but not measured

- Does six-lens doubt aggregation actually outperform one careful reviewer, or
  are we buying correlated opinions from one model family at six times the
  cost? We have no measurement.
- Is "different originating publisher, title-derived" a sound independence
  proxy, when UN agencies co-publish and re-report each other?
- The exposure gate (no actors, no sub-city coordinates) is a blunt rule. What
  is the right criterion for when a location is safe to publish?
- The Human Rights Agent audits its own operator. What governance structure
  would make that credible to an outside party?

---

## 10. How to engage

### 10.1 Use-case intake (Goal A)

One page per use case. We are after the decision, not the feature:

1. **Role and institution** — who decides (not who uses a dashboard)
2. **The decision** — what they must choose between, and by when
3. **Current information** — what they use today, and how it fails them
4. **What this platform would have to be true for** — the specific claim at
   the specific confidence level that would change the decision
5. **Harm if wrong** — what a false positive and a false negative each cost,
   to whom
6. **Why a machine-corroborated claim is or is not acceptable here**

Point 5 matters most to us. Our entire design rests on the asymmetry between
those two errors, and we have reasoned about it mostly from first principles.

### 10.2 Criteria contributions (Goal B)

A criterion we can adopt states: what is being decided, the threshold, the
evidence required to meet it, the published framework it derives from, and how
it could be measured or falsified. Adopted criteria are implemented, published
with provenance, and cited in code comments at the point they set a weight.

### 10.3 Practical

The repository is public and AGPL-3.0. Everything described here is readable,
runnable and testable without our involvement. Pipelines run without services
for unit testing; the test suite is CI-gated on every commit.

Research access to non-public review surfaces is governed by
`docs/REVIEW_SECURITY_POLICY.md`, currently a **draft**: until its controls are
deployed, review access stays limited to the platform operator. An open review
surface is the platform's single largest manipulation vector, and we will not
widen it ahead of the policy — including for a partner. Defining the
reviewer-identity, quorum and revocation model in that draft is itself an
open research question we would welcome help on.

---

## 11. Compliance and standing

| Area | Position | Owner |
|---|---|---|
| Licence | AGPL-3.0, public repository | `LICENSE` |
| AI-Act orientation | Logging, closed-context agents, human oversight, transparency obligations | `docs/COMPLIANCE.md` |
| Data protection | Named controller, declared processors, documented transfer basis; visitor IPs never stored; basemap traffic proxied so the tile host never sees visitors | `docs/SECURITY.md` |
| Governance | Core safety rule: information that could endanger a person is never auto-published, even when accurate | `docs/GOVERNANCE.md` |
| Digital Public Good | Nomination GID0094392 submitted 2026-11-02 against the 9-indicator DPG Standard — **under review**, not yet approved | `docs/applications/dpg-registration.md` |
| Fiscal hosting | Open Collective Europe, approved 2026-11-12 | `docs/FUNDING.md` |
| Funding independence | No funder above 30% past seed; funding never buys influence over verification, criteria or HRA positions | `docs/FUNDING.md` |

---

## Keeping this document true

This document is maintained under the same rule as the rest of
`docs/`: **it is part of the documentation, not a snapshot of it.**

1. Every factual claim names the file that owns it. That file is
   authoritative; where the two disagree, this document is the bug.
2. A change to any owning file — the agent lenses, the schedule, the
   promotion criteria, the kill switch, the normative anchors, the funding
   policy — updates this document **in the same commit**.
3. Figures that drift (coverage counts, corpus size, measured source volume)
   carry the date they were measured. Treat an undated figure here as an
   error.
4. It is listed in the documentation index in `README.md`, and changes to it
   go through the same CI-gated `dev` → `main` flow as code.

*Audited and written 2026-12-01. Point of contact: contact@globalpeace.ai*
