# 02. Feature inventory and gap analysis

Based on `main` at `db94072`. Evidence for each item is in [01](01-codebase-intelligence.md).

## 1. Feature inventory

Ratings are judgements from code review, not benchmarks: **3** strong, **2** adequate, **1** weak, **–** absent or not applicable.

| Feature | Complete | Reliable | UX | Visual | Performance | Scalable | Secure | Maintainable | Automation potential | AI potential |
|---|---|---|---|---|---|---|---|---|---|---|
| Multi-agent engine | 3 | 3 | 2 | 1 | 2 | 1 | 2 | 2 | High | High |
| Target handling (URL, repo, spec, IP) | 3 | 3 | 2 | – | 3 | 2 | 2 | 3 | High | Low |
| Scope enforcement | 2 | 2 | 1 | – | 3 | 2 | 2 | 3 | Medium | Low |
| Finding schema and CVSS | 3 | 3 | 2 | 1 | 3 | 2 | 3 | 2 | High | Medium |
| Duplicate detection (one run) | 2 | 2 | 2 | – | 2 | 1 | 2 | 3 | High | High |
| Coverage ledger | 3 | 2 | 1 | – | 3 | 2 | 3 | 3 | High | Medium |
| Evidence retention | 1 | 1 | 1 | – | – | – | 2 | 2 | High | Low |
| Terminal UI | 2 | 3 | 2 | 2 | 3 | 2 | 3 | 2 | Medium | Medium |
| Web viewer | 2 | 2 | 1 | 2 | 1 | 1 | 2 | 2 | High | High |
| Reports (Markdown, SARIF, CSV) | 2 | 3 | 2 | 1 | 3 | 2 | 3 | 2 | High | Medium |
| PDF report | 1 | 2 | 1 | 2 | 3 | 2 | 3 | 2 | High | Medium |
| Resume | 2 | 2 | 2 | – | 2 | 1 | 2 | 2 | Medium | Low |
| Run history | 1 | 2 | 1 | 1 | 2 | 1 | 2 | 2 | High | High |
| CI usage | 2 | 2 | 1 | – | 2 | 2 | 2 | 3 | High | Low |
| MCP client | 2 | 3 | 2 | 1 | 2 | 2 | 2 | 3 | High | High |
| Cost and usage | 2 | 3 | 1 | 1 | 3 | 1 | 3 | 2 | Medium | Medium |

## 2. Gaps by area

"Data" tells you how hard the gap is to close:

- **A** already recorded locally
- **B** available through a documented API or library already in use
- **C** needs a new integration
- **D** needs new infrastructure or licensing
- **E** not currently feasible

### Functional intelligence

| Gap | Today | Data |
|---|---|---|
| Search, filter and sort findings | None in the TUI or viewer. Severity order only in the viewer. | A |
| See coverage | Written to `coverage.json`, never displayed | A |
| Compare two runs | Absent, and the fingerprint is not reliable enough | A, after T-02 |
| Triage a finding (accept, false positive, fixed) | Status types exist, but the parser always returns "open" (`local-run-parser.ts:199`) | A, plus a small store |
| Drill from finding to the HTTP exchange that proves it | IDs stored, traffic deleted with the container | B, through the Caido client |
| Correlate findings into an attack path | Agents must consider chains before finishing (`strix/tools/finish/tool.py:186`), but the links are prose only | B, needs a new field |
| Download a PDF | Generator exists, only an email relay calls it | A |
| Bulk actions | None | A, plus a small store |
| Collaboration | None | D |

### Operational intelligence

| Gap | Today | Data |
|---|---|---|
| Timeline of what the agents did | Transcripts hold it, no timeline view | A |
| What changed since the last scan | Absent | A, after T-02 |
| Unusual agent behaviour (stuck, repeating, expensive) | Recovery and idle counts are kept, never displayed | A |
| Root cause across findings | Absent | A, for white-box runs |
| Cost forecast before a scan | Absent | A, once several runs exist |
| Alerts on new critical findings | Absent | C |

### User productivity

| Friction | Detail |
|---|---|
| First scan | Build an image, find a checksum, set three variables |
| Runs are tied to a folder | Start in a different directory and history is empty |
| No run management command | Only `--resume` lists runs |
| Exit code 2 is ambiguous | It means "findings" and also "bad resume" or "bad arguments" (`strix/interface/main.py:386`, `:395`, `:552`) |
| Scan mode not selectable in the TUI | Must restart with a flag |
| Lost place in the viewer | The current view and finding are not in the URL, so refresh and Back lose them |
| Dead ends | "Auto-fix", "Sync to Jira", "Integrations", "Members" and "PR Security Reviews" open sales prompts for a hosted product. "Export report" fails by default. |

### Integration intelligence

| Integration | Not used yet | Class |
|---|---|---|
| Caido | Raw exchanges for evidence. The client already fetches them on demand. | B |
| Caido | Match and replace, automated fuzzing, findings, workflows | B. **Availability inferred.** Check the installed SDK before planning. |
| OpenAI Agents SDK | Tool approval with saved, resumable state ([docs](https://openai.github.io/openai-agents-python/human_in_the_loop)) | B |
| LiteLLM events | Latency, tokens and cost per call | A |
| GitHub code scanning | SARIF upload. The file is already produced. | B |
| DefectDojo | Findings import with deduplication, deadlines and Jira sync | C |
| Jira | Two-way status sync | C |
| Company sign-in (OIDC) | Users and roles | D |

## 3. Limits caused by architecture, not by the UI

| Limit | Cause |
|---|---|
| One scan per process | Per-scan state in module globals |
| No portfolio view | No store across runs |
| No team access | A single capability token, no identity |
| Evidence disappears | Container deleted at the end of each run |
| Resume loses logins and traffic | Same |
| Viewer slows down on long scans | Full transcript resent every refresh |

These can be fixed without architecture work: filters, coverage tab, confidence display, PDF download, deep links, clear exit codes, accessibility.

## 4. The ten gaps that matter most

1. A default installation cannot run a scan.
2. Proof is not kept: findings refer to traffic that no longer exists.
3. Findings cannot be matched reliably from one run to the next.
4. Nobody can approve or refuse a risky action.
5. Scope is only partly enforced outside the model.
6. Coverage is recorded but hidden, so "no findings" cannot be interpreted.
7. No triage: a false positive returns on every run.
8. No retest workflow after a fix.
9. No API, users, roles or audit log.
10. No measurement of detection quality, so a prompt or model change is a guess.
