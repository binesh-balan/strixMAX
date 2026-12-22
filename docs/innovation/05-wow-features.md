# 05. High-impact features

Eighteen ideas, all **speculative** until prototyped. Statements about existing data are verified in [01](01-codebase-intelligence.md). Task numbers refer to [09](09-implementation-backlog.md). Complexity: S, M, L, XL (relative size, not a time estimate).

## Signature capability: the Proof Capsule

If the product is known for one thing, it should be this: **every finding is a sealed package that anyone can check and re-run.** It answers the hardest question about AI pentesting, "why should I believe it?", and it feeds retest, comparison, audit and developer handoff.

```mermaid
flowchart LR
  F["Finding"] --> C["Proof Capsule"]
  E["Real HTTP exchanges"] --> C
  P["Exploit script"] --> C
  O["Fixed pass/fail check"] --> C
  D["Doubts and counterevidence"] --> C
  C --> R["Retest after a fix"]
  C --> T["Ticket for the developer"]
  C --> A["Evidence for the auditor"]
  C --> G["Regression test"]
```

## Top five in detail

### W1. Proof Capsule

| | |
|---|---|
| User problem | A finding is a story. The traffic behind it is deleted with the container. |
| Experience | Open a finding, see the real requests with the decisive part highlighted, press "Run again", get a dated result |
| Why innovative | Packages proof, doubt and a repeatable check together, in an open format on your own disk |
| Required data | Request IDs, exploit script, counterevidence (exist). Raw exchanges and a machine-checkable result (new). |
| Technical approach | When a finding is filed, fetch its exchanges from Caido while the container is alive, redact secrets, write `evidence/<id>/` with a hash manifest |
| Dependencies | T-04 |
| Security | Evidence contains credentials and personal data. Redact by default, restrict file access, set retention. A hash shows changes. It does not prove who created the file, so signing needs a protected key. |
| Complexity | L |
| Business value | Trust, audit, cheaper retests |
| Validation | Ten findings on a practice app. Can another engineer confirm each from the capsule alone? |

### W2. Attack-path map with "fix this first"

| | |
|---|---|
| User problem | Ten medium findings may be one critical path |
| Experience | See the path, mark a step as fixed, watch which paths remain |
| Why innovative | The engine already requires agents to try chaining findings. The reasoning is thrown away as prose. |
| Required data | Findings exist. Ordered links with evidence are new. |
| Technical approach | Add a `chain` field to the finding tool. Compute remaining paths with ordinary graph code, not a model. |
| Dependencies | T-07, T-28 |
| Security | Demonstrated and suggested links must look different. The simulation is a **what-if**, never a claim of safety. |
| Complexity | L |
| Business value | Better fix order, clear story for leadership |
| Validation | Draw five known chains by hand first. If the picture does not change a decision, stop. |

### W3. Honest coverage

| | |
|---|---|
| User problem | "No findings" may mean safe, skipped, or ran out of budget |
| Experience | A matrix of surface by risk, with gaps in plain sight and a "test this gap" button |
| Why innovative | Most tools show what they found. This shows what they did not look at. Escape also has a coverage tab, so the difference is separating agent claims from runtime facts. |
| Required data | `coverage.json`, which already separates the two |
| Technical approach | New endpoint and table. The button starts a scan with a focused instruction. |
| Dependencies | T-09 |
| Security | Ledger entries are the agent's own claims. Label them so. |
| Complexity | S for the view, M for the button |
| Business value | Lets people act on a clean result |
| Validation | Ask users what was not tested, before and after |

### W4. Retest that proves the fix

| | |
|---|---|
| User problem | A closed ticket is not a fixed bug |
| Experience | `strix retest <finding>`, or automatically when code merges. The result is still present, fixed, or could not test. |
| Why innovative | Replays the exact proof first, then has an agent try to get around the fix |
| Required data | Capsule (W1) |
| Technical approach | Deterministic replay, then an optional small-budget bypass attempt |
| Dependencies | T-04, T-20 |
| Security | Replays can change data. Respect the engagement profile. "Host down" must never count as fixed. |
| Complexity | L |
| Business value | Shorter time to verified fix |
| Validation | Seed bugs, fix half properly and a quarter badly, measure wrong verdicts |

### W5. Approval cockpit

| | |
|---|---|
| User problem | Teams will not point an autonomous attacker at important systems |
| Experience | The agent pauses with the exact action, reason and expected effect. Approve, edit, refuse, or stop everything. |
| Why innovative | Others offer approvals. The addition here is showing the literal command and the expected effect, on your own machine. |
| Required data | Tool arguments and scope policy (exist) |
| Technical approach | SDK `needs_approval` with rules outside the model. The run loop must learn to handle pauses, which it does not today. |
| Dependencies | T-21, T-22 |
| Security | Shell commands are hard to classify. Treat rules as a safety net on top of the firewall. Refuse when unsure. Record who decided. |
| Complexity | L |
| Business value | Opens production-like targets |
| Validation | Replay past commands through the rules. Count prompts per scan and missed risky ones. |

## Thirteen more ideas

| # | Feature | User problem | Experience | Why it is different | Data needed | Approach | Depends on | Security | Size | Value | Validate by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W6 | **Skeptic with fixed checks** | False positives cost trust | Badge says "confirmed by browser", "by callback" or "by agent only" | Names *how* it was proven | Exploit, browser, private callback server (exist) | One coded check per bug class, then a second agent that tries to disprove | T-34 | Checks run inside scope | L | High | False-positive rate on a labelled set |
| W7 | **Posture diff** | "Are we better than last month?" | New, still present, not seen, with coverage beside it | Will not call "not seen" fixed | Two runs | Reliable identity plus run index | T-02, T-17, T-19 | Run access rights | M | High | Same target twice, count wrong matches |
| W8 | **Regression pack** | Fixed bugs return | Each confirmed finding becomes a Nuclei template in your repository | Agent finds once, cheap checks run for ever | Capsule | Generate, then accept only if it fails before the fix and passes after | T-04, T-20 | Review templates as code, no secrets | M | High | Share of findings that convert cleanly |
| W9 | **Replay last year's report** | Old reports sit in PDFs | Import SARIF or a PDF, get a verdict per item | Value on day one. Escape offers this too. | User's file | Parse, person confirms, then retest | T-20 | An uploaded file is untrusted input for an agent | M | High | Three real reports |
| W10 | **Access matrix** | Access bugs need several users | Role by endpoint, expected against actual | Turns the commonest API bug into a picture | Test accounts, new result records | Structured identities, recorded request pairs | T-22, T-33 | Store credentials safely, test accounts only | XL | High | Practice app with known access rules |
| W11 | **Ask the run** | Long transcripts | "Why did you skip /admin?" answered with links to the steps | Every sentence must cite a step or say it does not know | Transcripts, coverage, findings (exist) | Search first, then a read-only model call | T-31 | Transcripts contain hostile text. No tools, no network. | M | Medium | Fifty questions with known answers |
| W12 | **Defender view** | Alerts during a test waste analysts' time, and nobody checks whether detection worked | Tagged traffic, and a timeline to compare with alerts | One test measures both prevention and detection | Exchanges, new tag | Header plus time-stamped export. People do the comparison first. | T-04, T-13 | The tag lets a target treat tests differently. Optional. | M | High | One exercise with a monitoring team |
| W13 | **Fix once** | Twenty findings, one cause | Groups by shared cause: "one change closes 7" | Counts work, not bugs | Code locations, CWE (exist for source scans) | Group by file and function, model only names the group | T-07 | Always show members | M | High | Compare with groups made by an engineer |
| W14 | **Scan forecast** | Cost is a surprise | Expected cost range and coverage before start | Learns from your own runs | Cost and size per run (exist) | Simple range from similar runs. Say "not enough data" when true. | T-16, T-17 | None notable | M | Medium | Predicted against actual |
| W15 | **Scan replay** | Nobody reads hours of logs | Scrub through the test, jump between findings | Turns the audit trail into something people watch | Transcripts, better timing | Lanes per agent | T-29 | Redact before sharing | L | Medium | Can a reviewer explain a finding faster? |
| W16 | **Engagement memory** | Every scan relearns the app | Next scan starts from the approved threat model and old gaps | Memory a person can read and edit | Threat model, coverage (exist) | Copy forward after review | T-17 | **Poisoned memory.** Never carry unreviewed text forward. | M | High | Coverage per dollar with and without |
| W17 | **Hostile-content alarm** | Targets can try to steer the agent | "This page tried to give the agent instructions", as a warning or a finding | The attack on the tester becomes visible | Tool output (exists) | Pattern rules first, flag only | T-26 | Detection is incomplete. Never a replacement for enforcement. | M | Medium | Planted pages, count misses and false alarms |
| W18 | **Agent coach** | Agents repeat work or stall | "Agent 7 has repeated this for 15 minutes. Stop it?" | Saves money in real time | Idle counts, events (exist) | Plain rules, suggestion only | T-16 | None notable | S | Medium | Rules on past transcripts |

## Rules for every AI feature

| Concern | Rule |
|---|---|
| Permission | The assistant sees only what the person asking may see |
| Hallucination | Cite the source step, or say there is no evidence. Numbers come from code. |
| Evaluation | No release without a labelled test set (T-27) |
| Audit | Record model, prompt version, inputs used, result |
| Cost | Show it, cap it, use a small model for small jobs |
| Approval | A person approves anything that changes a target, a ticket or code |

## Simulated, observed and real

| Kind | Examples | How it must appear |
|---|---|---|
| Observed | Exchange, exploit result | Solid, with a time |
| Claimed by an agent | Coverage entry, confidence | Labelled "agent reported" |
| Inferred | Suggested link, cause group | Dashed, "suggested" |
| Simulated | Paths left after a pretend fix | Separate "what-if" mode |

## Predictions we should not make yet

Predicting breaches, scoring overall security with one number, or fixing and merging code without review. There is no data to support the first two, and the third removes a control that matters.
