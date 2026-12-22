# 06. Architecture, security and engineering

Task numbers refer to [09](09-implementation-backlog.md). Earlier security work on this fork (scope policy, firewall, unprivileged sandbox user, telemetry off, relay off, signed releases) was not audited again. This document covers what remains and what the proposed features need.

## 1. What to keep

- The engine as a plain Python function, `run_strix_scan`. A service can call it without a rewrite.
- One disposable container per scan.
- Files on disk as the record of a run. They work offline and are easy to inspect.
- The extension hooks already present. Several proposals plug into them.
- The TUI's delta protocol. The viewer can reuse the idea.

**No rewrite and no microservices are recommended.**

## 2. Findings

| # | Area | Finding | Consequence | Recommendation | Task |
|---|---|---|---|---|---|
| 1 | Reliability | Default image does not match the runtime | Scans do not start | Build and publish the fork's own image, pin it by digest | T-01 |
| 2 | Data integrity | Fingerprint ignores the host | Two findings on different hosts merge into one alert | Include host and normalized route, version the scheme | T-02 |
| 3 | Data integrity | Evidence deleted with the container | Findings refer to traffic that is gone | Save exchanges when the finding is filed | T-04 |
| 4 | Security | Scope is only partly enforced outside the model | Relies on configuration and firewall mode | Enforce at the network layer, strict by default for engagements | T-03 |
| 5 | Security | Viewer lacks browser-side hardening headers | Missing defence in depth | Strict response headers | T-36 |
| 6 | Security | No approval step | The model alone decides on risky actions | Rule-based gate | T-21 |
| 7 | Audit | Transcripts can be edited, with no actor or decision record | Weak evidence for audits | Append-only, hash-linked action log | T-26 |
| 8 | Performance | Viewer resends the full transcript each refresh | 25.7 MB per refresh in a large synthetic run | Send only new events | T-15 |
| 9 | Coupling | Per-scan state in module globals | One scan per process | **Run one process per scan.** Do not refactor the globals first. | T-24 |
| 10 | Coupling | Sandbox client copies SDK internals, noted for 0.14.6 while 0.19 is required | Upgrades can break silently | Contract test against a real container, then reduce the copy | T-05 |
| 11 | Observability | Rich model events with no consumer | Slow or costly scans cannot be explained | Save them to a file per run, optional OpenTelemetry later | T-16 |
| 12 | Quality | No measure of detection quality. Published result is for v0.4.0. | A prompt or model change is a guess | Small labelled set, run on demand | T-27 |
| 13 | Testing | No frontend tests, no real sandbox test, one test needs the network | Regressions reach users | Add both, make the test offline | T-05, T-08 |
| 14 | Contract | Exit code 2 has several meanings | CI cannot tell a finding from a typing mistake | Separate codes, with a compatibility switch | T-12 |
| 15 | Duplication | Two retry layers, up to about 36 attempts per turn (inferred) | Slow failure during provider outages | One owner for retries, with a total time limit | T-16 |
| 16 | Duplication | Severity logic in Python and TypeScript, both turn Info into Low | Wrong numbers in two places | One severity list from the server | T-07 |

## 3. Security review by topic

| Topic | Today | When a shared service is added |
|---|---|---|
| Object-level authorization | One cookie covers every run in the folder | Check run ownership on every request |
| Tenant isolation | Not applicable, single user | Separate storage, credentials and containers per team |
| Sensitive data | Transcripts and logs may hold credentials. Files are private to the user account. | Redaction, encryption, retention, deletion |
| Injection | Code highlighting in the viewer is escaped. CSV formulas are neutralized. | Parameterized queries only |
| Unsafe deserialization | JSON only in the areas read | Accept saved approval state only from trusted storage |
| Secrets | Saved only when asked | Use a secret store, never the database |
| Supply chain | Python locked, releases signed, image tools pinned. The Caido checksum is missing. | Mirror the image internally |
| Prompt injection | Scope text, URL check, firewall, MCP read-only default. No content screening. | Add the alarm (W17), keep enforcement outside the model |
| Excessive permission | All agents get the same tools. "The root agent does not test" is only an instruction. | Tool sets per role |
| Docker access | The scanning account effectively controls the host | Dedicated scan hosts, never shared with the web service |

## 4. Target architecture

Grow in place. Each step works without the next.

```mermaid
flowchart LR
  subgraph S1["Step 1: better single user"]
    E["Engine"] --> R[("Run folder<br/>+ evidence + events")]
    R --> V["Viewer"]
    R --> X[("Run index<br/>SQLite")]
    X --> V
  end
  subgraph S2["Step 2: team"]
    API["API service<br/>company sign-in, roles"] --> Q["Job queue"]
    Q --> W["Scan worker<br/>one process per scan"]
    API --> PG[("PostgreSQL")]
    W --> OBJ[("Evidence store")]
    API --> LOG[("Action log")]
  end
  X -. "same schema, migrated" .-> PG
  R -. "same files" .-> OBJ
  E -. "called by" .-> W
```

| Decision | Recommendation | Reason |
|---|---|---|
| First store | SQLite, rebuildable from run folders | No new service. Files stay the source of truth. |
| Team store | PostgreSQL | Only when several people write at once |
| Live updates | Server-sent events | One-way, works through proxies, enough for this |
| API | A Python web framework with a published schema, decided at T-24 | Same language as the engine |
| Parallel scans | Separate processes, later separate hosts | Avoids a risky refactor and isolates failures |
| Kubernetes | Not now | Needs a new sandbox backend, and no demand is shown |
| Graph database | Not now | Attack paths have tens of nodes |
| Vulnerability management | Export to an existing tool | DefectDojo already does deduplication, deadlines and Jira |

## 5. Service targets to measure first

No baselines exist. Record these before promising any number: scan success rate, time to first finding, viewer data per minute, cost per confirmed finding, false-positive rate, share of findings with stored evidence.

## 6. What not to do

- Refactor all global state before there is a second scan to run.
- Move to React Flow 13 only to be current.
- Build a full ticketing system, or a workflow builder.
- Copy AGPL or GPL code.
- Drift far from upstream. Prefer additive modules and existing hooks, so security fixes can still be merged.
