# 04. UX and visualization strategy

Findings come from reading the viewer and TUI source. No users were interviewed, so statements about user needs are hypotheses to test. Task numbers refer to [09](09-implementation-backlog.md).

## 1. Current experience

| Issue | Evidence | Fix |
|---|---|---|
| Users cannot tell "safe" from "not tested" | Coverage never displayed | T-09 |
| Doubt is hidden | Confidence and counterevidence missing from finding detail | T-07 |
| Info findings look like Low | `local-run-parser.ts:40`, `transcript.py:24` | T-07 |
| Every finding says "Open" for ever | `local-run-parser.ts:199` | T-18 |
| No way to find anything | No search, filter or sort control | T-08 |
| Refresh loses your place | View state is not in the URL | T-08 |
| Buttons that lead to a sales page or an error | Sidebar and finding header | T-11 |
| Hard-to-read text | 2.82:1 and 3.66:1 contrast | T-14 |
| Agent status shown by colour only | `AgentNode.tsx` | T-14 |
| Export and Feedback vanish on narrow screens | `App.tsx:381` | T-14 |
| Long scans make the page heavy | Up to 25.7 MB per refresh in our test | T-15 |

What already works and should stay: the calm dark look, clear finding pages, tool-specific transcript cards, good empty states, and steering an agent from the graph.

## 2. Design principles

1. **Lead with the decision.** What is exploitable, how sure are we, what should be fixed first.
2. **Show the limits.** Every count sits next to what was not tested.
3. **Proof is one click away.** Never a claim without its evidence.
4. **One accent colour, used for action and focus.** Severity colours are only for severity.
5. **Motion explains change.** A new finding, a moving agent. It stops under reduced-motion settings.
6. **Diagnostics start folded.** Warnings are one line until opened.

### Visual system

| Token | Proposal |
|---|---|
| Surfaces | `#0d0d0d` page, `#161616` and `#1c1c1c` panels, hairline borders |
| Text | `#f2f2f2`, and muted `#9a9a9a`, which measures 6.9:1 on the page colour |
| Accent | Orange `#ff6a1a` for focus, primary actions and highlighted paths. No glow on ordinary cards. |
| Severity | Critical, High, Medium, Low, Info. Each has a colour **and** a letter or shape. |
| Type | Inter for text, a monospace face for requests and code. Bundle fonts locally so nothing is fetched. |
| Light theme | After tokens exist. The hard-coded hex values must go first. |

Layout: sidebar, content, and a side panel for detail so the list stays in view. Tables scroll inside their card. Nothing scrolls sideways at 390 px.

## 3. Visualizations

Each one must answer a question better than a table does.

### V1. Coverage matrix (build first)

| | |
|---|---|
| 1. Problem | "No findings" is meaningless without knowing what was tested |
| 2. Data | `coverage.json`: surface, risk area, outcome, evidence. **Exists.** |
| 3. Why this form | Two dimensions and a small set of outcomes. Empty cells are the message. |
| 4. Interaction | Hover for evidence, click to open |
| 5. Drill-down | Cell to ledger entry to the agent and finding |
| 6. Filtering | By outcome, risk area, agent. "Only gaps" toggle. |
| 7. Performance | Trivial at expected sizes. Virtualize rows above about 200. |
| 8. Accessibility | A real HTML table with text outcomes, plus icons |
| 9. Complexity | Low |
| 10. Value | Very high |

Surface names are free text written by agents, so rows may need grouping. Show "not recorded", never "not tested", for empty cells.

### V2. Attack-path map

| | |
|---|---|
| 1. Problem | Teams cannot see which small issues combine into a serious one |
| 2. Data | Findings exist. **Links do not.** Needs a structured `chain` field (T-28). |
| 3. Why this form | Order and dependency are the content |
| 4. Interaction | Select a path, step through it, mark a step as fixed |
| 5. Drill-down | Step to finding to stored evidence |
| 6. Filtering | By outcome, target, severity |
| 7. Performance | Tens of nodes. React Flow and dagre are enough. |
| 8. Accessibility | Same path as a numbered list, always available |
| 9. Complexity | Medium. The data is harder than the drawing. |
| 10. Value | Very high |

Solid edge: demonstrated. Dashed edge: suggested by the model. Never draw both the same way.

### V3. Run comparison

| | |
|---|---|
| 1. Problem | "Are we better than last time?" |
| 2. Data | Two runs plus reliable identity (T-02) and a run index (T-17) |
| 3. Why this form | Three columns (new, still present, not seen) match the decision. A trend line needs three or more runs. |
| 4. Interaction | Choose a baseline, expand a finding to see field changes |
| 5. Drill-down | Side-by-side finding |
| 6. Filtering | By target, severity |
| 7. Performance | Hundreds of findings, no concern |
| 8. Accessibility | Lists with headings |
| 9. Complexity | Medium |
| 10. Value | Very high |

**"Not seen" is not "fixed".** Say "fixed" only after a retest, or show whether that surface was covered this time.

### V4. Scan timeline and replay

| | |
|---|---|
| 1. Problem | Reviewing hours of agent work, or explaining it to an auditor |
| 2. Data | Transcripts and agent state exist. Each saved item has a time, but to the second and marking when it was saved, not when it started. **Durations need extra recording.** |
| 3. Why this form | Parallel work over time suits lanes |
| 4. Interaction | Scrub, play, jump to next finding |
| 5. Drill-down | Bar to transcript entry |
| 6. Filtering | By agent, tool, findings only |
| 7. Performance | Thousands of bars. Aggregate when zoomed out, use canvas if needed. |
| 8. Accessibility | Event table with the same filters, no autoplay |
| 9. Complexity | Medium to high |
| 10. Value | High for audit and trust |

### V5. Agent graph, improved

| | |
|---|---|
| 1. Problem | The graph shows names and a dot, not who is useful, stuck or expensive |
| 2. Data | Cost per agent, findings, idle and recovery counts. **Exists.** |
| 3. Why this form | Agents really are a tree |
| 4. Interaction | Colour by status, cost or findings |
| 5. Drill-down | Existing transcript panel |
| 6. Filtering | Hide finished agents, collapse branches |
| 7. Performance | Capped at 50 agents |
| 8. Accessibility | Tree list with text status |
| 9. Complexity | Low |
| 10. Value | Medium |

### V6. Attack-surface map

| | |
|---|---|
| 1. Problem | Understanding a large application's hosts and routes |
| 2. Data | Caido sitemap can be read during a run, but it is **not saved** (needs T-04) |
| 3. Why this form | Hosts and paths are hierarchical, so use an indented tree with counts. A force graph would be harder to read. |
| 4. Interaction | Expand, colour by coverage or worst finding |
| 5. Drill-down | Route to requests to findings |
| 6. Filtering | By method, status, tested or not |
| 7. Performance | Can reach thousands. Virtualize. |
| 8. Accessibility | Standard tree pattern |
| 9. Complexity | Medium |
| 10. Value | High |

### V7. Access matrix

| | |
|---|---|
| 1. Problem | Access-control bugs are about who can do what |
| 2. Data | **New.** Needs several identities and recorded results (T-33) |
| 3. Why this form | Role by endpoint is naturally a grid |
| 4. Interaction | Expected against actual, mismatches highlighted |
| 5. Drill-down | Cell to the request pair |
| 6. Filtering | Mismatches only |
| 7. Performance | Virtualize rows |
| 8. Accessibility | HTML table with text |
| 9. Complexity | High |
| 10. Value | High |

### V8. Cost and model health

| | |
|---|---|
| 1. Problem | Nobody can see why a scan is slow or expensive |
| 2. Data | Request events exist, need saving (T-16) |
| 3. Why this form | Cost over time is one line. Cost per agent is bars. |
| 4. Interaction | Hover, select an agent |
| 5. Drill-down | Agent to its calls |
| 6. Filtering | By agent, model |
| 7. Performance | Aggregate on the server |
| 8. Accessibility | Table with the same numbers |
| 9. Complexity | Low |
| 10. Value | Medium |

### Considered and rejected

| Idea | Reason |
|---|---|
| 3D twin or exploded view | Web applications have no meaningful spatial layout. It would cost accessibility and pin React. |
| Geographic map | Location does not change any decision here |
| Sankey diagram | Would only restate severity counts |
| Force-directed graph as the main view | Attractive, hard to read, unstable between refreshes. Reconsider for networks with thousands of nodes. |
| Risk score gauge | One number would hide exactly the uncertainty this product can show |

## 4. Interaction

| Capability | Priority | Notes |
|---|---|---|
| Deep links to view, finding and filter | Now | Enables sharing and Back |
| Search and filters | Now | Filters also apply to the severity tiles |
| Shortcuts: `/` search, `j` `k` move, `Enter` open, `?` help | Now | Must not fire while typing |
| Side panel detail | Next | Keeps the list visible |
| Command palette | Next | Jump to finding, agent, run, action |
| Multi-select with bulk triage | Next | After T-18 |
| Saved views | Later | After T-17 |
| Browser notification on a critical finding | Later | Opt-in, no finding title in the notification |
| Drag-and-drop workflow builder | Not recommended | The agents plan the work. A profile file (T-22) is simpler and can be reviewed. |
| Personalized dashboards | Not recommended yet | No evidence of need |

## 5. First-run experience

One command, `strix doctor`, checks Docker, image, model key and target reachability, and gives the exact fix for each failure. A bundled sample run lets a new user open a complete viewer before spending any money.

## 6. How to know it worked

| Question | Measure |
|---|---|
| Is it understood? | A new user can state what was not tested, without help |
| Is it faster? | Time and clicks to reach proof of the worst finding |
| Is it accessible? | No serious automated issues, and every task possible by keyboard |
| Is it light? | Data per minute while watching a 20-agent scan |

Record the current values first. None exist today.
