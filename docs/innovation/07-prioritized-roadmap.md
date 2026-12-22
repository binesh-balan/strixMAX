# 07. Prioritized roadmap

Task numbers match the [implementation backlog](09-implementation-backlog.md). Scores are reviewer judgements from reading code. They are inputs to a discussion, not measurements.

## 1. Priority formula

```
Value    = 0.45 x User value + 0.35 x Business impact + 0.15 x Innovation + 0.05 x Visual impact
Cost     = 0.60 x Effort + 0.40 x Risk
Priority = Value x (6 - Cost) / 5 x Confidence      (High 1.0, Medium 0.85, Low 0.7)
```

- Each input runs from 1 to 5. For effort and risk, 5 is worst.
- Visual impact counts for 5% only, so a pretty feature cannot win on looks.
- **P0 overrides the score.** Safety and broken basics are not traded against features.
- The score ranks work **inside** a class. Dependencies decide the final order.
- Low scores on foundations are expected. They are justified by what they unlock.

## 2. Scored backlog

UV user value, BI business impact, VI visual impact, IN innovation, EF effort, RK technical risk. "Foundation" marks work that others depend on.

### P0. Critical

Broken functionality, data integrity and security. These come first whatever their score.

| Task | Initiative | UV | BI | VI | IN | EF | RK | Confidence | Score | Depends on | Type |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T-01 | Working sandbox image by default | 5 | 5 | 1 | 1 | 2 | 2 | High | **3.36** | Trusted Caido checksum (a person must verify it) | Foundation |
| T-04 | Keep the evidence behind each finding | 5 | 5 | 2 | 4 | 3 | 3 | High | **2.82** | T-01 | Foundation |
| T-36 | Harden the viewer against hostile content | 3 | 4 | 1 | 1 | 2 | 1 | High | **2.60** | None | Standalone |
| T-05 | Real scan smoke test | 4 | 5 | 1 | 1 | 3 | 2 | High | **2.55** | T-01, a model key in CI | Foundation |
| T-03 | Enforce scope outside the model | 4 | 5 | 1 | 2 | 3 | 3 | High | **2.34** | T-01 | Foundation |
| T-02 | Stable finding identity between runs | 4 | 4 | 1 | 3 | 3 | 3 | High | **2.22** | None | Foundation |

### P1. High-impact quick wins

Clear improvement for limited effort. Most use data that already exists.

| Task | Initiative | UV | BI | VI | IN | EF | RK | Confidence | Score | Depends on | Type |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T-09 | Coverage matrix | 5 | 5 | 4 | 4 | 2 | 1 | High | **4.22** | None | Standalone |
| T-06 | Download the report locally | 4 | 4 | 2 | 1 | 1 | 1 | High | **3.45** | None | Standalone |
| T-07 | Show the whole finding | 4 | 4 | 3 | 3 | 2 | 1 | High | **3.34** | None | Standalone |
| T-08 | Search, filters and deep links | 5 | 3 | 3 | 1 | 2 | 1 | High | **3.17** | None | Standalone |
| T-11 | Remove dead ends | 4 | 3 | 3 | 1 | 1 | 1 | High | **3.15** | None | Standalone |
| T-32 | `strix doctor` and a sample run | 4 | 4 | 2 | 2 | 2 | 1 | Medium | **2.69** | T-01 | Standalone |
| T-16 | Cost and model health | 3 | 3 | 3 | 2 | 2 | 1 | High | **2.51** | None | Foundation |
| T-13 | Optional tag on test traffic | 3 | 4 | 1 | 2 | 2 | 2 | High | **2.48** | None | Standalone |
| T-12 | Clear exit codes and run commands | 4 | 3 | 1 | 1 | 2 | 2 | High | **2.44** | None | Standalone |
| T-14 | Accessibility baseline | 3 | 3 | 2 | 1 | 2 | 1 | High | **2.33** | None | Standalone |
| T-10 | Copy as Markdown and as a fix prompt | 3 | 2 | 1 | 1 | 1 | 1 | High | **2.25** | None | Standalone |
| T-15 | Send only what changed to the viewer | 3 | 3 | 2 | 1 | 3 | 2 | High | **1.80** | None | Foundation |

### P2. Strategic enhancements

Workflows across runs and people.

| Task | Initiative | UV | BI | VI | IN | EF | RK | Confidence | Score | Depends on | Type |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T-19 | Compare two runs | 5 | 5 | 4 | 3 | 3 | 3 | High | **2.79** | T-02, T-17 | Standalone |
| T-18 | Triage that survives the next run | 5 | 4 | 2 | 2 | 3 | 2 | High | **2.75** | T-02, T-17 | Standalone |
| T-22 | Engagement profile as a file | 4 | 5 | 1 | 2 | 3 | 2 | High | **2.65** | T-03 | Foundation |
| T-25 | Standard tags and report versions | 3 | 4 | 1 | 2 | 2 | 2 | High | **2.48** | T-07 | Standalone |
| T-17 | Run index | 4 | 4 | 1 | 2 | 3 | 2 | High | **2.41** | T-02 | Foundation |
| T-26 | Action log and metrics export | 3 | 5 | 1 | 2 | 3 | 2 | High | **2.35** | T-16 | Foundation |
| T-23 | Send findings to existing tools | 4 | 5 | 1 | 1 | 3 | 2 | Medium | **2.17** | T-02, T-18 | Standalone |
| T-20 | Retest a finding | 5 | 5 | 2 | 4 | 4 | 3 | Medium | **1.92** | T-03, T-04 | Standalone |
| T-27 | Measure detection quality | 4 | 5 | 1 | 2 | 4 | 2 | Medium | **1.86** | T-05 | Foundation |
| T-35 | Design tokens, light theme, command palette | 3 | 2 | 4 | 1 | 3 | 1 | High | **1.82** | T-08, T-14 | Standalone |
| T-21 | Approval gate and emergency stop | 5 | 5 | 3 | 3 | 4 | 4 | Medium | **1.56** | T-03, T-22 | Standalone |
| T-24 | Team service: API, sign-in, roles, queue | 4 | 5 | 2 | 1 | 5 | 4 | Medium | **0.90** | T-03, T-04, T-17, T-26 | Foundation |

### P3. Signature innovation

What sets the product apart. Prototype before committing.

| Task | Initiative | UV | BI | VI | IN | EF | RK | Confidence | Score | Depends on | Type |
|---|---|---|---|---|---|---|---|---|---|---|---|
| T-30 | Proof Capsule | 5 | 5 | 4 | 5 | 4 | 3 | Medium | **2.02** | T-04, T-20 | Standalone |
| T-28 | Attack-path map and what-if | 5 | 5 | 5 | 4 | 4 | 3 | Medium | **1.98** | T-04, T-07 | Standalone |
| T-34 | Independent proof checks | 5 | 5 | 2 | 4 | 4 | 3 | Medium | **1.92** | T-04, T-27 | Standalone |
| T-31 | Ask the run | 4 | 3 | 3 | 3 | 3 | 3 | Medium | **1.76** | T-17, T-27 | Standalone |
| T-29 | Scan replay | 3 | 3 | 5 | 3 | 4 | 2 | Medium | **1.48** | T-15, T-26 | Standalone |
| T-33 | Access matrix | 4 | 5 | 4 | 3 | 5 | 3 | Low | **1.06** | T-04, T-22 | Standalone |

## 3. Dependencies

```mermaid
flowchart LR
  T01["T-01 Working image"] --> T03["T-03 Scope"]
  T01 --> T04["T-04 Evidence"]
  T01 --> T05["T-05 Smoke test"]
  T01 --> T32["T-32 Doctor, sample"]
  T02["T-02 Identity"] --> T17["T-17 Run index"]
  T17 --> T18["T-18 Triage"]
  T17 --> T19["T-19 Compare"]
  T18 --> T23["T-23 Exports"]
  T03 --> T22["T-22 Profile"]
  T22 --> T21["T-21 Approvals"]
  T03 --> T20["T-20 Retest"]
  T04 --> T20
  T20 --> T30["T-30 Proof Capsule"]
  T04 --> T28["T-28 Attack path"]
  T07["T-07 Whole finding"] --> T28
  T07 --> T25["T-25 Tags, reports"]
  T05 --> T27["T-27 Quality measure"]
  T27 --> T34["T-34 Proof checks"]
  T04 --> T34
  T27 --> T31["T-31 Ask the run"]
  T17 --> T31
  T16["T-16 Model health"] --> T26["T-26 Action log"]
  T26 --> T24["T-24 Team service"]
  T17 --> T24
  T04 --> T24
  T03 --> T24
  T15["T-15 Live updates"] --> T29["T-29 Replay"]
  T26 --> T29
  T22 --> T33["T-33 Access matrix"]
  T04 --> T33
```

No dependencies, can start now: T-02, T-06 to T-16, and T-36.

## 4. Phases

Phases are an order, not dates. No timeline is given because there is no team size or delivery history to base one on.

| Phase | Goal | Tasks | Done when | Success indicator |
|---|---|---|---|---|
| **A. Works and can be trusted** | A new user can run a safe scan | T-01, T-36, T-03, T-04, T-05, T-02 | A clean machine completes a scan of a practice app using only the documentation, out-of-scope requests are refused, and findings keep their evidence | First-scan success rate; share of findings with evidence |
| **B. See what we already know** | Show the hidden data | T-09, T-07, T-06, T-08, T-11, T-32, T-10, T-14 | A user finds, understands, shares and downloads any finding, and can say what was not tested | Time to proof of the worst finding; correct answers on coverage |
| **C. Easy to operate** | Fits CI and daily work | T-12, T-16, T-13, T-15, T-25, T-35 | CI separates findings from errors, and cost is explained | Failed CI jobs from ambiguous codes; viewer data per minute |
| **D. Remembers** | Value grows with each scan | T-17, T-18, T-19, T-20, T-23 | A fixed bug is proven fixed, and a false positive stays dismissed | Repeat false positives; time from fix to verified fix |
| **E. Safe for important systems** | Control and proof of control | T-22, T-21, T-26, T-27 | A risky action waits for a person and the record can be verified | Prompts per scan; missed risky actions; detection quality |
| **F. Team platform** | Several people and scans | T-24 | Two teams run at once without seeing each other's data | Access tests passed; scans per host |
| **G. Signature** | A reason to choose this product | T-30, T-28, T-34, T-31, T-29, T-33 | Each prototype passes its test in document 05 | Findings accepted without re-checking |

A and B can overlap, because B needs no sandbox. T-27 can move earlier if prompts or models are about to change.

### Decision points

| Before | Ask |
|---|---|
| Phase C | Has upstream shipped any of this already? |
| Phase F | Do several teams really need shared access? If not, stop at E. |
| Phase G | Did the paper prototype of attack paths change a real decision? |

## 5. Effort in relative terms

| Effort | Size | Meaning |
|---|---|---|
| 1 | S | One contained change |
| 2 | S to M | A few files, one area |
| 3 | M | Several areas or a new store |
| 4 | L | New subsystem, or changes to the run loop |
| 5 | XL | New service or model |

## 6. How sensitive is the ranking?

Top five outside P0 under different weights:

| Weights | Top five |
|---|---|
| Base | T-09, T-06, T-07, T-08, T-11 |
| Equal weights | T-09, T-07, T-06, T-11, T-08 |
| User value only | T-08, T-09, T-06, T-11, T-07 |
| Business first | T-09, T-06, T-07, T-11, T-22 |

In the top five every time: T-06, T-07, T-09, T-11. That is a sturdier signal than any single score.
