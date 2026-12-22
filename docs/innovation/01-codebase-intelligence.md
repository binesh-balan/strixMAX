# 01. Codebase intelligence

Snapshot: `main` at `db94072`, package version 1.7.0. All paths are relative to the repository root, and line numbers refer to that commit.

**How to read the labels**

- **Verified**: read in the code, or run and observed.
- **Inferred**: a reasoned conclusion that was not executed.
- **Speculative**: an idea, not a finding.

Unlabelled statements in this document are verified.

## 1. What the application is

strixMAX is an autonomous penetration-testing engine that runs on one machine. A person gives it a target (URL, repository, local folder, API spec, domain or IP). A team of LLM agents then attacks the target from inside a Docker sandbox, proves what it finds with a working exploit, and writes a report.

| Question | Answer |
|---|---|
| Problem solved | Manual pentests are slow and infrequent, and scanners report issues nobody has proven. |
| Intended users | Application security engineers, pentesters, and developers running it in CI. |
| Primary workflows | Start a scan from the CLI or TUI, watch and steer it, read findings in the web viewer, consume report files, gate a CI build. |
| Maturity | Strong engine, alpha product. The package calls itself "3 - Alpha" (`pyproject.toml`). |
| Biggest surprise | The engine records far more than any screen shows. See section 6. |

### Maturity by layer

| Layer | Assessment | Basis |
|---|---|---|
| Agent engine | Mature | Budgets, compaction, retries, resume and coordination are all implemented and tested. |
| Findings and reporting | Mature data, thin delivery | Rich finding schema, coverage ledger and SARIF. No local PDF button, no triage, no comparison. |
| Terminal UI | Good | Live, steerable, uses a delta protocol. No search, filter or sort. |
| Web viewer | Early | Read-only for findings, no filters, no deep links, dark only. |
| Enterprise platform | Absent | No server, database, users, roles, scheduler or audit log. |

## 2. Architecture

```mermaid
flowchart TB
  subgraph Host["Operator machine (one process per scan)"]
    CLI["CLI: strix/interface/main.py"]
    TUI["Go TUI + Python backend<br/>strix/interface/tui"]
    WEB["Web viewer<br/>strix/interface/viewer"]
    RUN["run_strix_scan()<br/>strix/core/runner.py"]
    COORD["AgentCoordinator<br/>strix/core/agents.py"]
    LOOP["Agent loops (asyncio tasks)<br/>strix/core/execution.py"]
    LLM["StrixProvider + request log<br/>strix/config/models.py, strix/llm"]
    HT["Host-side tools:<br/>web search, MCP, reporting"]
    FS[("strix_runs/&lt;run&gt;/<br/>JSON, SQLite, Markdown, SARIF")]
  end
  subgraph Box["Docker sandbox (one per scan, shared by all agents)"]
    SH["Shell and scanners"]
    BR["Browser"]
    CAI["Caido proxy"]
    FW["Egress firewall"]
  end
  CLI --> RUN
  TUI --> RUN
  RUN --> COORD --> LOOP
  LOOP --> LLM --> EXT["LLM provider"]
  LOOP --> HT
  LOOP --> SH
  SH --> CAI
  BR --> CAI
  CAI --> FW --> TGT["Targets"]
  SH --> FW
  RUN --> FS
  FS --> WEB
  TUI -. "Ctrl+O opens, steering" .-> WEB
```

### Component dependencies

| Component | Depends on | Notes |
|---|---|---|
| Runner | openai-agents SDK 0.19, LiteLLM 1.101, Docker | `run_strix_scan` is at `strix/core/runner.py:201`. |
| Coordinator | asyncio only | Single owner of agent status, parentage, mailboxes and budget flags (`strix/core/agents.py:56`). |
| Sandbox client | A copy of SDK internals | Header says pinned to SDK 0.14.6 while the project requires 0.19 (`strix/runtime/docker_client.py:24`). |
| Tool set | Caido SDK, Exa or Perplexity, MCP | Root and child agents receive the same base tools (`strix/agents/factory.py:579`). |
| Viewer | Standard-library HTTP server, React 19, Vite 6, Tailwind 4, React Flow 12 | No router, store or chart library. |

## 3. Data flow, from ingestion to presentation

```mermaid
flowchart LR
  T["Target + instruction"] --> P["Scope policy<br/>core/scope.py"]
  P --> A["Agents"]
  A -->|"tool calls"| S["Sandbox, proxy"]
  S -->|"responses"| A
  A --> TM["Threat model"]
  A --> CV["Coverage ledger"]
  A --> F["Finding<br/>report/state.py"]
  F --> D["Dedupe<br/>report/dedupe.py"]
  D --> O1["vulnerabilities.json, .csv, .md"]
  D --> O2["findings.sarif"]
  D --> O3["penetration_test_report.md"]
  CV --> O4["coverage.json"]
  A --> DB["agents.db transcripts"]
  O1 --> V["Viewer and TUI"]
  O3 --> V
  DB --> V
  O4 -. "never displayed" .-> X["No screen"]
  TM -. "never exported" .-> X
```

### Files written per run

| File | Content | Shown to the user? |
|---|---|---|
| `run.json` | Status, targets, configuration, tokens and cost per provider and per agent | Partly |
| `vulnerabilities.json`, `.csv`, `vulnerabilities/*.md` | Findings | Yes, with fields missing |
| `penetration_test_report.md` | Executive report | Yes |
| `findings.sarif` | SARIF 2.1.0 with fingerprints, fixes and coverage | File only |
| `coverage.json` | What was tested, ruled out, or left open | **No** |
| `.state/agents.json`, `.state/agents.db` | Agent tree and full transcripts | Yes, in Agents |
| `.state/threat_models.json`, `notes.json`, `todos.json` | Working memory of the agents | **Only as individual tool calls** |
| `strix.log` | Debug log, including LLM request events | **No** |

The run folder is created under the current working directory (`strix/core/paths.py:13`), so runs started from two folders cannot see each other.

## 4. Trust and authorization boundaries

```mermaid
flowchart LR
  U["Browser"] -->|"one-time token, then cookie"| VW["Viewer on 127.0.0.1"]
  VW -->|"read-only"| FS[("Run files")]
  VW -->|"steer, only if opened from the TUI"| AG["Agents"]
  AG -->|"checked"| PR["repeat_request tool<br/>web_get_contents"]
  AG -->|"firewall only"| SH["Shell, browser"]
  PR --> NET["Network"]
  SH --> NET
```

| Boundary | Current control | Gap |
|---|---|---|
| Browser to viewer | One-time link exchanged for an HttpOnly, SameSite=Strict cookie (`strix/interface/viewer/server.py:141`, `:606`). Host-header and same-origin checks. | One capability for everybody. No users, no roles. A second teammate cannot reuse the link. |
| Agent to network | Firewall in the sandbox. Default mode `restricted` blocks metadata and private ranges only (`strix/core/scope.py:30`, `containers/strix-init.sh:124`). | Other public hosts stay reachable unless `STRIX_SANDBOX_EGRESS=strict`. |
| Agent to scope | URL check in `repeat_request` (`strix/tools/proxy/tools.py:434`) and `web_get_contents` (`strix/tools/web_search/tool.py:496`). | Coverage of this check is not complete, so the firewall is the backstop. Use `strict` mode for engagements. |
| Agent to MCP servers | Read-only by default, with an allowlist (`strix/tools/mcp/config.py`). | Servers using stdio run on the host. |
| Human approval | None. No code handles SDK approval interruptions. | See document 05, W5. |

## 5. Runtime mechanisms

| Area | How it works | Evidence |
|---|---|---|
| Background work | Every agent is an asyncio task in one process, capped at 50 agents | `strix/core/execution.py:1206`, `strix/config/settings.py:170` |
| TUI live updates | Framed JSON with state revisions and collection deltas | `strix/interface/tui/backend/protocol.py:8` |
| Viewer live updates | Full refetch, rescheduled 500 ms after each response | `strix/interface/viewer/frontend/src/App.tsx:55`, `:98` |
| Resume | Restores agents, transcripts, notes, coverage. The container and its proxy history are gone. | `strix/core/runner.py:674`, `strix/runtime/session_manager.py:491` |
| Budget | Staged warnings, a reserve for the final report, hard stop | `strix/core/hooks.py:152` |
| Concurrency | One scan per process. Per-scan state sits in module globals. | `strix/runtime/session_manager.py:45`, `strix/tools/notes/tools.py:23`, `strix/tools/coverage/tools.py:34`, `strix/report/state.py:34` |

### AI touchpoints

| Touchpoint | Where |
|---|---|
| Root and child agents, driven by one prompt template plus skills | `strix/agents/prompts/system_prompt.jinja`, `strix/skills/` (about 75 skill files) |
| Duplicate-finding judge, optionally on a cheaper model | `strix/report/dedupe.py` |
| Context compaction | `strix/llm/compaction.py` |
| Skills for disproving findings, calibrating severity, and verifying fixes | `strix/skills/analysis/` |

### External integrations

| Integration | State |
|---|---|
| LLM providers through LiteLLM, native OpenAI, ChatGPT sign-in | Working |
| Caido proxy | Working. Requests, replay, sitemap and scope presets are used. |
| MCP client | Working. Bearer authentication only, no OAuth. |
| Exa, Perplexity, Postman, private OAST server | Working, optional |
| Strix Cloud (upstream's hosted product) | Working client, about 1,100 lines of command definitions. It is a third-party service, not part of a self-hosted deployment. |
| Jira, Linear, Slack, pull requests | **Not available locally.** Buttons in the viewer link to the hosted product. |

## 6. Hidden capabilities: recorded but not shown

This is the cheapest source of product value in the repository.

| Data already recorded | Where it is written | Where it is missing |
|---|---|---|
| Coverage: surfaces tested, ruled out, not applicable, needing follow-up, plus completeness caveats | `strix/report/coverage.py` | Every screen. The viewer has no coverage endpoint. |
| Confidence, counterevidence, "what would change this severity", fix verification | `strix/report/state.py:69` | Finding detail and PDF. They appear only in the tool-call card. |
| Revision history of a finding, including old severity | `strix/report/state.py` | Viewer and TUI detail |
| Proxy request IDs behind a finding | `strix/report/state.py:414` | Everywhere. Nothing reads them. |
| Threat model per target | `strix/tools/threat_model/tools.py` | Report and viewer navigation |
| LLM request events: latency, tokens, cost, retries, per agent | `strix/llm/request_log.py:80` | No consumer. `register_sink` (`:216`) has no callers. |
| Cost and tokens per agent | `run.json` | Agent graph |
| "Copy as Markdown" and "AI fix prompt" builders | `strix/interface/viewer/frontend/src/lib/vulnerability-utils.ts:25`, `:133` | Written, never called |
| PDF report generator | `strix/interface/viewer/report_pdf.py:636` | Reachable only through an email relay that is off by default |

## 7. Classification

| Class | Functionality |
|---|---|
| **Implemented and functional** | Agent team, messaging, budgets, compaction, state resume, library of about 75 skills, finding schema with CVSS 3.1, in-run dedupe, SARIF, coverage ledger, TUI, viewer browsing, steering, MCP client, CI exit code |
| **Implemented but incomplete** | Scope enforcement, resume (sandbox lost), evidence retention, viewer finding detail, run history, info-severity handling |
| **Partially connected** | PDF export and feedback (relay off by default), LLM request sink, proxy exchange IDs, pause-on-budget policy |
| **Unused or inaccessible** | Extension hooks `register_backend`, `register_skill_dir`, `register_agent_tools`, `register_sink`; deferred sandbox; two viewer helper functions; finding status types |
| **Duplicated** | Tool renderers in Go and React; severity counting in Python and TypeScript; two stacked retry layers |
| **Legacy or obsolete** | SDK 0.14.6 pin note; benchmark figures from v0.4.0; documentation lines on email verification |
| **Missing** | Run comparison, triage, retest command, approvals, API server, database, users and roles, scheduling, notifications, ticketing, metrics export, model-quality evaluation |

## 8. Where documentation and code disagree

| Documentation says | Code does |
|---|---|
| Use `--host 0.0.0.0` to share the viewer (`docs/usage/viewer.mdx`) | Refuses unless `--insecure-bind` is also given (`strix/interface/viewer/cli.py`) |
| Share the printed link | The link works once (`strix/interface/viewer/server.py:176`) |
| Verify your email to unlock past runs | The local session cookie unlocks them (`strix/interface/viewer/server.py:365`) |
| Scans run with the default image | They cannot. See section 9. |

## 9. Broken today: scans do not start with default settings

The runtime runs `/usr/local/sbin/strix-init` in every container and stops if it fails (`strix/runtime/docker_client.py:171`). That script was added by this fork. The default image is still upstream's `strix-sandbox:1.3.0` (`strix/config/settings.py:154`), which does not contain it. The fork's own image cannot be built without supplying a checksum, because both `CAIDO_SHA256_*` arguments are empty (`containers/Dockerfile:315`), and the release workflow does not pass them.

**Consequence:** a new user must find a checksum, build an image and set `STRIX_IMAGE` before a first scan. The failure is safe by design, but it blocks every other improvement in this assessment. *The missing script in the published image was established in earlier project testing. The image could not be pulled again for this review.*

## 10. Measurements taken for this review

**Viewer refresh cost.** Synthetic runs, each tool call producing 4 KB of output. Time is server-side build plus JSON encoding, median of three.

| Agents | Tool calls per agent | Payload per refresh | Server time |
|---|---|---|---|
| 5 | 50 | 1.1 MB | 7 ms |
| 10 | 150 | 6.4 MB | 45 ms |
| 20 | 300 | 25.7 MB | 180 ms |

The whole payload is sent again on every refresh while a scan runs.

**Can findings be matched between runs?** The SARIF fingerprint function (`strix/report/sarif.py:957`) was called with variations of one finding.

| Change between two runs | Same fingerprint? |
|---|---|
| Title reworded | Yes |
| **Different host, same route** | **Yes. Two separate findings collide.** |
| Endpoint written as `/invoices/123` instead of `/invoices/{id}` | No |
| Endpoint written as a full URL | No |
| Different but related CWE (639 and 862) | No |
| Vulnerable line moved by three lines | No |

Run comparison is therefore not a matter of reusing the existing hash. See backlog task T-02.

**Contrast.** Small grey text on black measures 2.82:1 (`#555`) and 3.66:1 (`#666`). WCAG AA needs 4.5:1.

## 11. Tests and CI

One full local run collected 2,557 cases: 2,553 passed, 3 expected failures, 1 failed. The failure makes a real network call that this environment blocks. CI covers linting, strict typing, Bandit, Python 3.12 to 3.14, Go race tests, and viewer bundle drift.

Not covered: a real Docker scan, an image build check on pull requests, any frontend test, and any measure of whether the agents find vulnerabilities.

## 12. Coverage of this review

| Examined closely | Sampled | Not examined |
|---|---|---|
| `strix/core`, `strix/report`, `strix/runtime`, viewer server and main screens, proxy and reporting tools, containers, CI | Go TUI internals, cloud client, individual tool renderers, tests | The text of each skill, translations of prompts into model behaviour, upstream's hosted product, a live scan |

No live scan was run. Statements about agent behaviour come from code and prompts, not from observing a pentest.
