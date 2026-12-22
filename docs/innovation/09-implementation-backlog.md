# 09. Implementation backlog

36 tasks. Each can be delivered and reviewed separately once its dependencies are done. Scores and phases are in [07](07-prioritized-roadmap.md), evidence is in [01](01-codebase-intelligence.md).

**Applies to every task**

- `make check-all` and the affected tests pass.
- User-facing changes update the documentation. Viewer changes rebuild the static bundle, which CI checks.
- Existing run folders still open.
- No new dependency without checking license, maintenance and size.
- Nothing leaves the machine by default.
- Before starting, check whether upstream has already solved it.

## P0. Critical

### T-01. Working sandbox image by default

- **Why:** A default install cannot run a scan.
- **Where:** `containers/Dockerfile:315`, `strix/config/settings.py:154`, `.github/workflows/build-sandbox-image.yml`, `scripts/install.sh`
- **Depends on:** Trusted Caido checksum (a person must verify it)
- **Size:** S to M. **Risk:** 2 of 5.

Acceptance criteria:

- [ ] The image builds in CI with no manual argument, for x86_64 and arm64
- [ ] The default setting points to the fork's image by digest
- [ ] An incompatible image gives one clear message naming the fix
- [ ] The build still fails when the checksum is wrong

**Tests:** Build job on changes under `containers/`; unit test for the incompatible-image message.

### T-02. Stable finding identity between runs

- **Why:** Different hosts collide, and small wording changes break matching.
- **Where:** `strix/report/sarif.py:957`, new `strix/report/identity.py`
- **Depends on:** None
- **Size:** M. **Risk:** 3 of 5.

Acceptance criteria:

- [ ] Two hosts with the same route get different identities
- [ ] `/invoices/123`, `/invoices/{id}` and a full URL on that route match
- [ ] Moving a line in a file does not change identity by itself
- [ ] Uncertain matches are returned as 'possible', never merged
- [ ] The scheme has a version, and the release note explains the one-time change in code-scanning alerts

**Tests:** Table tests from the ten cases in document 01, plus a labelled set of repeated runs.

### T-03. Enforce scope outside the model

- **Why:** Scope depends on configuration and on the agent using the right tool.
- **Where:** `strix/core/scope.py`, `strix/tools/proxy/`, `containers/strix-init.sh`
- **Depends on:** T-01
- **Size:** M. **Risk:** 3 of 5.

Acceptance criteria:

- [ ] Every way of sending a request from the sandbox to an out-of-scope host is refused
- [ ] Strict mode is the default when an engagement profile is used
- [ ] Targets whose addresses change during a scan keep working, or fail with a clear message
- [ ] Refused attempts are logged with host and agent

**Tests:** Container test with one in-scope and one out-of-scope local host, covering shell, browser, proxy and replay.

### T-04. Keep the evidence behind each finding

- **Why:** HTTP exchanges are deleted with the container.
- **Where:** `strix/tools/reporting/tool.py:231`, `strix/report/state.py:414`, `strix/tools/proxy/caido_api.py`
- **Depends on:** T-01
- **Size:** M. **Risk:** 3 of 5.

Acceptance criteria:

- [ ] Each verified exchange is saved under `evidence/<finding id>/` when the finding is filed
- [ ] Cookies, authorization headers and configured patterns are redacted by default
- [ ] A manifest lists files and hashes
- [ ] Size and count limits apply, and the finding says when they were hit
- [ ] Failure to save never blocks the finding, and is visible

**Tests:** Unit tests with a fake proxy, redaction tests, resume test after the container is removed.

### T-05. Real scan smoke test

- **Why:** No automated test starts a real container.
- **Where:** `tests/`, new CI workflow
- **Depends on:** T-01, a model key in CI
- **Size:** M. **Risk:** 2 of 5.

Acceptance criteria:

- [ ] On demand and before a release, a container starts, the firewall applies and one finding is filed with evidence
- [ ] A model-free variant runs on pull requests that touch runtime code
- [ ] The existing network-dependent test runs offline
- [ ] The test suite leaves no files in the repository

**Tests:** This is the test. Prove it fails with an image that lacks the init script.

### T-36. Harden the viewer against hostile content

- **Why:** The viewer shows text that came from targets, so it needs defence in depth.
- **Where:** `strix/interface/viewer/server.py`, viewer Markdown components
- **Depends on:** None
- **Size:** S to M. **Risk:** 1 of 5.

Acceptance criteria:

- [ ] Responses carry strict browser protection headers
- [ ] The viewer works fully offline, confirmed by a browser test
- [ ] Links open only after a click and send no referrer
- [ ] The agent graph and code highlighting still work

**Tests:** Browser tests with untrusted content.

## P1. High-impact quick wins

### T-06. Download the report locally

- **Why:** The PDF generator exists, but only an email relay can reach it.
- **Where:** `strix/interface/viewer/report_pdf.py:636`, `server.py`
- **Depends on:** None
- **Size:** S. **Risk:** 1 of 5.

Acceptance criteria:

- [ ] PDF, Markdown and SARIF download with one click and no email
- [ ] Works with the relay off
- [ ] Downloads need the session cookie
- [ ] A partial scan is clearly marked on the cover

**Tests:** Endpoint tests with and without the cookie; open the PDF and check the text.

### T-07. Show the whole finding

- **Why:** Confidence, counterevidence and history are recorded but hidden. Info shows as Low.
- **Where:** `local-run-parser.ts:40`, `transcript.py:24`, `IssueSidebar.tsx`, `report_pdf.py`
- **Depends on:** None
- **Size:** S to M. **Risk:** 1 of 5.

Acceptance criteria:

- [ ] Finding detail shows confidence and its reason, counterevidence, what would change severity, fix verification, package data and history
- [ ] Info is its own level in the list, counts, PDF and TUI
- [ ] Missing fields are hidden, not shown empty

**Tests:** Parser tests and one screenshot test using a finding with every field.

### T-08. Search, filters and deep links

- **Why:** Nothing can be searched, and refresh loses your place.
- **Where:** `App.tsx`, new URL state helper
- **Depends on:** None
- **Size:** S to M. **Risk:** 1 of 5.

Acceptance criteria:

- [ ] Filter by text, severity, target, CWE and confidence
- [ ] View, finding and filters are in the URL; refresh, Back and copy-link work
- [ ] Works by keyboard
- [ ] 500 findings filter without visible delay

**Tests:** First frontend unit tests, and browser tests for Back and refresh.

### T-09. Coverage matrix

- **Why:** Coverage is recorded and never shown.
- **Where:** `strix/report/coverage.py`, `server.py`, new view
- **Depends on:** None
- **Size:** S to M. **Risk:** 1 of 5.

Acceptance criteria:

- [ ] Shows surface by risk area with outcome and evidence
- [ ] Incomplete scans show the reason at the top
- [ ] Empty cells read 'not recorded', not 'not tested'
- [ ] Agent claims and observed facts are labelled separately
- [ ] It is an HTML table with text outcomes

**Tests:** Fixtures for complete, stopped and empty ledgers.

### T-10. Copy as Markdown and as a fix prompt

- **Why:** Both helpers are written and never called.
- **Where:** `vulnerability-utils.ts:25`, `:133`
- **Depends on:** None
- **Size:** S. **Risk:** 1 of 5.

Acceptance criteria:

- [ ] Two menu items on a finding
- [ ] The fix prompt marks finding text as untrusted data

**Tests:** Snapshot tests of both outputs, including hostile text.

### T-11. Remove dead ends

- **Why:** Main buttons open a hosted product's sales page, or fail.
- **Where:** `Sidebar.tsx`, `VulnerabilityDetail.tsx:36`, `server.py` capabilities
- **Depends on:** None
- **Size:** S. **Risk:** 1 of 5.

Acceptance criteria:

- [ ] No button leads to an unavailable feature
- [ ] Relay actions appear only when the relay is on
- [ ] Hosted-product links are off by default behind one setting, which keeps upstream merges simple

**Tests:** Capability test for relay on and off.

### T-12. Clear exit codes and run commands

- **Why:** Exit code 2 means findings, bad arguments and failed resume.
- **Where:** `strix/interface/main.py`, `cli_args.py`, `docs/usage/cli.mdx`
- **Depends on:** None
- **Size:** S to M. **Risk:** 2 of 5.

Acceptance criteria:

- [ ] Findings and usage errors have different codes, documented
- [ ] One release keeps the old behaviour behind a setting
- [ ] `strix runs list` and `strix report <run> --format` work, with JSON output
- [ ] `--output-dir` sets where runs are stored

**Tests:** Process-level tests for each code.

### T-13. Optional tag on test traffic

- **Why:** Defenders cannot recognise test traffic. The prompt tells agents never to use identifiable markers (`system_prompt.jinja:25`).
- **Where:** Sandbox proxy configuration, `system_prompt.jinja`
- **Depends on:** None
- **Size:** S to M. **Risk:** 2 of 5.

Acceptance criteria:

- [ ] An operator can set a header that the proxy adds to every HTTP request to targets
- [ ] The prompt no longer contradicts the setting
- [ ] Off by default, and limits (non-HTTP traffic) are documented

**Tests:** Container test showing the header from shell, browser and replay.

### T-14. Accessibility baseline

- **Why:** Low contrast, colour-only status, no focus handling, and lost navigation on small screens.
- **Where:** `AgentNode.tsx`, `AgentDetailModal.tsx`, `App.tsx:381`, `index.css`
- **Depends on:** None
- **Size:** S to M. **Risk:** 1 of 5.

Acceptance criteria:

- [ ] All text meets 4.5:1
- [ ] Status has text or shape as well as colour
- [ ] Dialogs trap and restore focus; tabs have roles
- [ ] Motion stops under the reduced-motion setting
- [ ] Every view is reachable at 390 px

**Tests:** Automated accessibility check on each view, plus a manual keyboard pass.

### T-15. Send only what changed to the viewer

- **Why:** Each refresh resends the whole transcript.
- **Where:** `transcript.py:42`, `server.py`, `App.tsx:98`
- **Depends on:** None
- **Size:** M. **Risk:** 2 of 5.

Acceptance criteria:

- [ ] An idle 20-agent scan sends almost nothing
- [ ] New events appear within about a second
- [ ] Reconnects continue without gaps or duplicates
- [ ] Polling remains as a fallback

**Tests:** Repeat the benchmark in document 01; reconnect test.

### T-16. Cost and model health

- **Why:** Detailed model events have no consumer.
- **Where:** `strix/llm/request_log.py:216`, new event file, viewer panel
- **Depends on:** None
- **Size:** S to M. **Risk:** 1 of 5.

Acceptance criteria:

- [ ] Each model call is saved per run without prompt text or secrets
- [ ] Viewer shows cost over time and per agent
- [ ] Slow, failing or retrying providers are visible
- [ ] Retries have one total time limit

**Tests:** Sink test, redaction test, totals match `run.json`.

### T-32. `strix doctor` and a sample run

- **Why:** First use needs an image, a checksum and several settings.
- **Where:** New command, `strix/interface/environment.py`
- **Depends on:** T-01
- **Size:** S to M. **Risk:** 1 of 5.

Acceptance criteria:

- [ ] Checks Docker, image, model key and target, with an exact fix for each failure
- [ ] `strix view --sample` opens a complete synthetic run, clearly labelled

**Tests:** Tests for each failure; sample run validates against the schema.

## P2. Strategic enhancements

### T-17. Run index

- **Why:** Runs are isolated folders. Nothing can be compared.
- **Where:** New `strix/report/index.py`, `strix/report/runs.py`
- **Depends on:** T-02
- **Size:** M. **Risk:** 2 of 5.

Acceptance criteria:

- [ ] A SQLite index can be rebuilt from run folders at any time
- [ ] It covers runs in more than one folder
- [ ] Damaged or older runs are skipped with a message
- [ ] The schema has a version and migrations

**Tests:** Rebuild, corruption and concurrent-read tests.

### T-18. Triage that survives the next run

- **Why:** Status is always Open, and false positives return.
- **Where:** `local-run-parser.ts:199`, index, viewer
- **Depends on:** T-02, T-17
- **Size:** M. **Risk:** 2 of 5.

Acceptance criteria:

- [ ] Set open, accepted risk, false positive or fixed, with a note and optional expiry
- [ ] A certain match keeps its status in the next run; a possible match asks
- [ ] Bulk change works
- [ ] Nothing is hidden without a visible count

**Tests:** Two-run fixtures, expiry test, bulk test.

### T-19. Compare two runs

- **Why:** No way to see progress.
- **Where:** New comparison module and view
- **Depends on:** T-02, T-17
- **Size:** M. **Risk:** 3 of 5.

Acceptance criteria:

- [ ] Lists new, still present and not seen
- [ ] 'Not seen' shows whether the surface was covered this time
- [ ] Warns when targets, mode or budget differ
- [ ] Also available as JSON for CI

**Tests:** Fixtures for each group, including reduced coverage.

### T-20. Retest a finding

- **Why:** No way to prove a fix.
- **Where:** New command and `strix/core` entry, `strix/skills/analysis/fix_verification.md`
- **Depends on:** T-03, T-04
- **Size:** L. **Risk:** 3 of 5.

Acceptance criteria:

- [ ] Result is still present, fixed or could not test
- [ ] An unreachable host or failed login is never 'fixed'
- [ ] Replay first; the bypass attempt is optional and has its own budget
- [ ] The result and new evidence attach to the finding

**Tests:** Practice app with fixed, badly fixed and unfixed versions.

### T-21. Approval gate and emergency stop

- **Why:** Nobody can approve or refuse a risky action.
- **Where:** `strix/agents/factory.py`, `strix/core/execution.py`, TUI, viewer
- **Depends on:** T-03, T-22
- **Size:** L. **Risk:** 4 of 5.

Acceptance criteria:

- [ ] Rules outside the model decide allow, ask or refuse
- [ ] The person sees the exact action and can edit it
- [ ] No answer means refused
- [ ] One control stops every agent and the container
- [ ] Every decision is recorded
- [ ] Low-risk scans ask rarely; the rate is measured

**Tests:** Rules replayed on past commands; pause, resume and crash tests.

### T-22. Engagement profile as a file

- **Why:** Scope and rules live in flags and free text.
- **Where:** New schema, `cli_args.py`, `strix/core/scope.py`
- **Depends on:** T-03
- **Size:** M. **Risk:** 2 of 5.

Acceptance criteria:

- [ ] One YAML file holds targets, exclusions, impact level, hours, rate limit, tag and budget
- [ ] Unknown keys are errors
- [ ] Each rule states whether it is enforced or advisory
- [ ] Secrets are references, never values
- [ ] The profile is copied into the run

**Tests:** Schema tests; container tests for exclusions, hours and rate.

### T-23. Send findings to existing tools

- **Why:** Tickets are only available in the hosted product.
- **Where:** New exporters
- **Depends on:** T-02, T-18
- **Size:** M. **Risk:** 2 of 5.

Acceptance criteria:

- [ ] Export to DefectDojo, with GitHub code scanning documented
- [ ] Repeated export updates and does not duplicate
- [ ] A person chooses what to send, with a preview
- [ ] Jira directly only if DefectDojo is not used

**Tests:** Contract tests against a local DefectDojo.

### T-24. Team service: API, sign-in, roles, queue

- **Why:** One user, one scan, one machine.
- **Where:** New package that calls `run_strix_scan`
- **Depends on:** T-03, T-04, T-17, T-26
- **Size:** XL. **Risk:** 4 of 5.

Acceptance criteria:

- [ ] Company sign-in, with viewer, operator, approver and admin roles
- [ ] Every object request checks access
- [ ] One process per scan, with limits per team
- [ ] Workers with Docker access are separate from the web service
- [ ] The single-user CLI keeps working without the service

**Tests:** Access tests for every endpoint and role; two scans at once; worker crash.

### T-25. Standard tags and report versions

- **Why:** No OWASP or ATT&CK mapping and one report style.
- **Where:** `strix/report/`
- **Depends on:** T-07
- **Size:** S to M. **Risk:** 2 of 5.

Acceptance criteria:

- [ ] Tags come from a maintained mapping, not from the model
- [ ] Management, engineering, retest and auditor versions
- [ ] Text says 'evidence relevant to', never 'compliant with'

**Tests:** Mapping tests; golden files per version.

### T-26. Action log and metrics export

- **Why:** No tamper-evident record of what was done and why.
- **Where:** New log module, hooks in tool execution
- **Depends on:** T-16
- **Size:** M. **Risk:** 2 of 5.

Acceptance criteria:

- [ ] Every tool call, refusal, approval and steering message is recorded with time and actor
- [ ] Entries are hash-linked and `strix audit verify` finds a changed line
- [ ] Can be sent to a write-once store
- [ ] OpenTelemetry export is optional and off by default

**Tests:** Tamper, truncation and crash tests.

### T-27. Measure detection quality

- **Why:** No way to know if a change helps or harms.
- **Where:** New `evals/`
- **Depends on:** T-05
- **Size:** L. **Risk:** 2 of 5.

Acceptance criteria:

- [ ] Practice targets with known bugs and clean decoys
- [ ] Reports found, missed, false, cost and time over repeated runs
- [ ] Compares two versions and shows variation
- [ ] Runs on request, with a budget

**Tests:** Scoring tests with recorded results.

### T-35. Design tokens, light theme, command palette

- **Why:** Colours are hard-coded, and moving around needs many clicks.
- **Where:** Viewer styles and layout
- **Depends on:** T-08, T-14
- **Size:** M. **Risk:** 1 of 5.

Acceptance criteria:

- [ ] No hard-coded colours in components
- [ ] Dark and light both meet contrast
- [ ] The palette reaches runs, findings, agents and actions
- [ ] Finding detail opens beside the list

**Tests:** Visual comparison at 390, 1366 and 1920 px.

## P3. Signature innovation

### T-28. Attack-path map and what-if

- **Why:** Chained risk is only described in prose.
- **Where:** Finding schema and tool, new view
- **Depends on:** T-04, T-07
- **Size:** L. **Risk:** 3 of 5.

Acceptance criteria:

- [ ] Links store order, reason and evidence
- [ ] Demonstrated and suggested links look different
- [ ] What-if is computed by code and labelled as a simulation
- [ ] The same content is available as a list

**Tests:** Graph logic tests; five known chains reviewed by a pentester.

### T-29. Scan replay

- **Why:** Reviewing hours of work is impractical.
- **Where:** New view on the action log
- **Depends on:** T-15, T-26
- **Size:** L. **Risk:** 2 of 5.

Acceptance criteria:

- [ ] Lanes per agent, jump to findings, play and scrub
- [ ] Smooth with 10,000 events
- [ ] An event table shows the same content

**Tests:** Performance test with synthetic events.

### T-30. Proof Capsule

- **Why:** Trust depends on believing the agent.
- **Where:** Export and verify commands, viewer panel
- **Depends on:** T-04, T-20
- **Size:** L. **Risk:** 3 of 5.

Acceptance criteria:

- [ ] One file holds evidence, exploit, check, doubts and history
- [ ] `strix proof verify` works offline and reports changes
- [ ] It opens without strixMAX
- [ ] Signing is optional and uses a key the organisation controls

**Tests:** Tamper tests; a second engineer reproduces ten findings.

### T-31. Ask the run

- **Why:** Answers are buried in transcripts.
- **Where:** New read-only assistant
- **Depends on:** T-17, T-27
- **Size:** M. **Risk:** 3 of 5.

Acceptance criteria:

- [ ] Each statement links to a step
- [ ] It says when there is no evidence
- [ ] It has no tools and no network beyond the model
- [ ] Hostile transcript text does not change its behaviour in tests

**Tests:** Fifty labelled questions, plus injected transcripts.

### T-33. Access matrix

- **Why:** Access rules need several identities, compared in order.
- **Where:** New identity model, tool and view
- **Depends on:** T-04, T-22
- **Size:** XL. **Risk:** 3 of 5.

Acceptance criteria:

- [ ] Several test identities from secret references
- [ ] Each cell links to a request pair
- [ ] Expected access is declared or confirmed by a person
- [ ] Credentials never reach reports

**Tests:** Practice app with known rules.

### T-34. Independent proof checks

- **Why:** The agent that finds a bug also judges it.
- **Where:** New checks, second-opinion agent
- **Depends on:** T-04, T-27
- **Size:** L. **Risk:** 3 of 5.

Acceptance criteria:

- [ ] Fixed checks for at least cross-site scripting, callback-based bugs and access control
- [ ] Each finding says how it was confirmed
- [ ] A second agent with fresh context tries to disprove it
- [ ] Rejected findings stay visible with the reason

**Tests:** False-positive and missed-finding rate against T-27, before and after.

## Documentation fixes

Small enough to do together with T-12:

- [ ] `docs/usage/viewer.mdx`: `--host 0.0.0.0` also needs `--insecure-bind`; prefer an SSH tunnel.
- [ ] `docs/usage/viewer.mdx`: the link works once; past runs do not need an email address.
- [ ] `docs/usage/cli.mdx`: add `--resume`, `--writable-source` and `--insecure-bind`.
- [ ] `strix/runtime/docker_client.py:24`: update the SDK version note after checking the copied code.
- [ ] `benchmarks/README.md`: state that results are for v0.4.0.
