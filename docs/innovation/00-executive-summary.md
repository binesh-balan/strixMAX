# 00. Executive summary

Innovation assessment of strixMAX, based on `main` at `db94072` (version 1.7.0), 2026-12-22. Reading code, running the tests, opening the viewer with synthetic data, and two measurements. **No live scan was run**, and no application code was changed.

## The short version

strixMAX has a strong engine behind a thin product. It already records proof, doubt, coverage and cost, then shows only part of it. The fastest gains come from displaying existing data. The lasting advantage is being **the pentest agent that shows its proof and admits what it did not test.**

One thing comes first: **with default settings, a scan cannot start** (T-01).

## 1. What it does today

A team of AI agents attacks an application inside a Docker sandbox, proves what it finds and writes reports. It runs from a command line, a terminal interface or CI, with a local web viewer. Any major model provider works.

## 2. Maturity

| Area | Level |
|---|---|
| Agent engine | Mature |
| Finding data | Mature |
| Terminal interface | Good |
| Web viewer | Early |
| Evidence, history, retest | Missing or partial |
| Team and enterprise features | Absent |

## 3. Top 10 limitations

1. Default installation cannot run a scan.
2. HTTP evidence is deleted when the scan ends.
3. The same bug may not be recognised in the next run, and two hosts can be confused.
4. Scope is only partly enforced outside the AI model.
5. No human approval for risky actions.
6. Coverage is recorded but never shown.
7. Finding status is always "Open".
8. No way to retest a fix.
9. One user, one scan, one machine.
10. No measure of detection quality for this version.

## 4. Top 10 immediate improvements

T-01 working image · T-36 viewer hardening · T-09 coverage matrix · T-06 report download · T-07 whole finding · T-08 search and links · T-11 remove dead ends · T-32 doctor and sample run · T-12 clear exit codes · T-14 accessibility

## 5. Top 10 missing features

T-04 stored evidence · T-20 retest · T-19 run comparison · T-18 triage · T-21 approvals · T-22 engagement profile · T-23 exports to existing tools · T-26 action log · T-24 team service · T-25 report versions

## 6. Top 10 visual improvements

1. Coverage matrix
2. Attack-path map
3. Run comparison
4. Scan timeline
5. Agent graph with cost and findings
6. Attack-surface tree
7. Access matrix
8. Cost and model health
9. Finding detail beside the list
10. Consistent colours, readable contrast and a light theme

3D was considered and rejected. It answers no question better than 2D here.

## 7. Top 10 differentiators

Proof Capsule · Fix-this-first path · Honest coverage · Retest that tries to beat the fix · Approval cockpit · Fixed checks plus a skeptic · Regression pack · Fix once, close many · Defender view · Engagement memory

Details in [05](05-wow-features.md).

## 8. Architecture

Keep the engine and the run folders. Add stored evidence, a SQLite run index and incremental updates. If teams need it, add a service with sign-in and a queue that starts one process per scan. No rewrite, microservices, graph database or Kubernetes for now.

## 9. Competitive position

| Ahead | Level | Behind |
|---|---|---|
| Self-hosted, any model, open code, detailed doubt in each finding | Agent team, exploit-backed findings, CI use | Approvals, retest, attack paths, coverage view, team access, published quality results |

Closest peer: Escape. Closest on self-hosting: Aikido. Vendor features come from their own pages and were not tested. See [03](03-competitive-research.md).

## 10. Roadmap

| Phase | Outcome |
|---|---|
| A | It works and can be trusted |
| B | We see what we already know |
| C | Easy to operate |
| D | It remembers |
| E | Safe for important systems |
| F | Team platform, only if needed |
| G | Signature features |

Order, scores and completion criteria are in [07](07-prioritized-roadmap.md).

## Recommended first implementation

**T-01, the working sandbox image.** It is contained, reversible and unblocks every scan. It needs one human step: confirming the Caido checksum from a trusted source.

While that waits, **T-36 and T-09** can start, because neither needs a sandbox.

## Confidence and limits

| Statement | Basis |
|---|---|
| What the code does | Read or run. High confidence. |
| Default scans fail | Code read, plus earlier project testing of the published image |
| How agents behave in a real scan | **Not observed** |
| What users want | **Assumed.** No interviews. |
| Competitor features | Vendor statements |
| Scores | Judgement |

## Documents

| | |
|---|---|
| [01](01-codebase-intelligence.md) | Codebase intelligence and architecture map |
| [02](02-feature-gap-analysis.md) | Feature inventory and gaps |
| [03](03-competitive-research.md) | Competitive research |
| [04](04-ux-visualization-strategy.md) | UX and visualization |
| [05](05-wow-features.md) | High-impact features |
| [06](06-architecture-improvements.md) | Architecture and security |
| [07](07-prioritized-roadmap.md) | Scored roadmap |
| [08](08-experience-concepts.md) | Three design directions |
| [09](09-implementation-backlog.md) | 36 engineering tasks |
