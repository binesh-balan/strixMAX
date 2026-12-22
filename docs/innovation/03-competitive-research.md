# 03. Competitive research

Research date: 2026-12-22. Task numbers (T-xx) refer to [09](09-implementation-backlog.md).

**Evidence labels**

- **[V]** The vendor's or project's own page states this as a concrete feature. Not tested by us.
- **[M]** Marketing or performance claim.
- **[3P]** Third-party source, such as press or a directory.
- **[U]** Not verified.

A vendor stating a feature is evidence that it is offered, not that it works well. No product was trialled. GitHub star counts were read from cached pages and are approximate.

## 1. Product category

strixMAX is an **autonomous, agentic penetration-testing tool**. Analysts place this inside Adversarial Exposure Validation. It overlaps with dynamic scanning (DAST) and hands off to pentest management. Its own niche is narrower: **open source, self-hosted, bring your own model, with exploit-backed findings.**

## 2. Commercial products

| Product | Concrete features | Relevance | Suggested adaptation | Feasible here? |
|---|---|---|---|---|
| **[Escape](https://escape.tech/docs/ai-pentesting/)** | [V] Orchestrator with worker agents. A reporter agent re-runs each finding before filing. Coverage tab. Several signed-in users for access testing. Replays an uploaded old pentest report. | Closest architectural peer | Coverage tab (T-09), replay of old findings (T-20), access matrix (T-33) | Yes. Coverage data already exists. |
| **[XBOW](https://xbow.com/platform)** | [V] Validators reproduce exploits. Log of every decision. Impact level off, moderate or deep. Testing windows, rate limits, traffic-tag header, retest. | Sets the bar for controls | Engagement profile (T-22), request tagging (T-13) | Yes |
| **[Horizon3 NodeZero](https://www.horizon3.ai/nodezero)** | [V] Diagrammed attack paths, Quick Verify, "systemic" fixes that close many issues. Internal tests from a Docker host. | Best at explaining what to fix first | Attack-path map (T-28), retest (T-20) | Needs structured links between findings |
| **[Aikido](https://www.aikido.dev/autonomous-pentests)** | [V] Pre-flight checks, panic button, pause before escalation, five report types, on-premises airgapped machine. Public price from about $4,000 per typical assessment. | Direct competitor on self-hosting | Approval gate (T-21), report variants (T-25) | Yes |
| **[Pentera](https://pentera.io/ai-powered-exposure-validation/)** | [V] Plain-language assistant that can list actions waiting for approval and approve or stop them | Best approval experience described | Approval queue (T-21), Ask the run (T-31) | Yes |
| **[Ethiack](https://ethiack.com/news/product/introducing-verifier)** | [V] Fixed proof per bug class, for example a browser confirms XSS and a callback confirms RCE. A verifier agent re-reads the evidence. [M] Under 1% false positives on its own benchmark. | Strongest idea on trust | Deterministic proof checks (T-34) | Yes. Browser and private callback server are already supported. |
| **[Terra Security](https://www.helpnetsecurity.com/2026/03/10/terra-security-terra-portal-pentesting-app/)** | [3P] Background agents plus copilot agents, and a person can take over in the same workflow | Expert workstation model | Direction B in [08](08-experience-concepts.md) | Partly |
| **[Burp Suite DAST](https://portswigger.net/burp/dast/features)** | [V] Self-hosted or Kubernetes, trends, automatic tickets above a severity threshold | Incumbent in security teams | Ticket thresholds (T-23) | Yes |
| **[StackHawk](https://www.stackhawk.com/product/dast/)** | [V] Scan configuration versioned with the app, rerun failed tests only, pull-request comments | Developer workflow | Engagement profile in the repository (T-22) | Yes |
| **[Cobalt](https://cobalt.io/blog/bi-directional-integration-with-jira)** | [V] A Jira ticket marked fixed requests a retest | Closes the loop | Ticket-triggered retest (T-20 with T-23) | After T-24 |

Also reviewed: RunSybil [3P], Hadrian Nova [3P], Invicti, Detectify and PlexTrac [V], AttackForge and Dradis (the latter's own comparison page only), and Mindgard, which red-teams AI systems and is adjacent rather than competing.

## 3. Open-source projects

| Project | License | Concept worth adapting | License implication for this Apache-2.0 repository |
|---|---|---|---|
| [PentAGI](https://github.com/vxcontrol/pentagi) | MIT, plus a separate EULA [not read] | Reflector agent for stuck agents, tracing with OpenTelemetry, knowledge graph | Read the EULA before reusing any code |
| [Shannon](https://github.com/KeygraphHQ/shannon) | AGPL-3.0 | "No exploit, no report" | **Ideas only.** Do not copy code. |
| [PentestGPT](https://github.com/GreyDGL/PentestGPT) | MIT | Task tree as the visible plan | Reusable with attribution |
| [CAI](https://github.com/aliasrobotics/CAI) | Mixed, partly research-only; archived | Layered prompt-injection guardrails | Ideas only |
| [HexStrike AI](https://github.com/0x4m4/hexstrike-ai) | MIT | List and stop running tools | Reusable with attribution |
| [Nuclei](https://github.com/projectdiscovery/nuclei) | MIT | Templates as regression tests | Already in the sandbox image |
| [ZAP](https://github.com/zaproxy/zaproxy) | Apache-2.0 | [Automation plans](https://zaproxy.org/docs/automate/automation-framework) in YAML | Compatible |
| [DefectDojo](https://github.com/DefectDojo/django-DefectDojo) | BSD-3-Clause | Deduplication, deadlines, [two-way Jira sync](https://docs.defectdojo.com/connectors/os_jira/os__jira_guide/) | Integrate over its API |
| [Faraday](https://github.com/infobyte/faraday) | GPL-3.0 | Shared workspaces | Arm's length only |
| [BloodHound CE](https://github.com/SpecterOps/BloodHound) | Apache-2.0 | Exploring paths in a graph drawn with Sigma.js | Compatible. UI details [U]. |

License notes are an engineering reading, not legal advice.

## 4. What buyers now expect, and where we stand

| Expectation | Source | strixMAX today |
|---|---|---|
| Reproducible proof | [XBOW buyer guide](https://xbow.com/blog/ai-pentest-vendors-red-flags) (vendor-written) | **Partial.** Exploit code required, traffic not kept. |
| Retest after a fix | Every AI vendor above | **Missing** as a workflow |
| Attack-path view | NodeZero, XBOW, Escape | **Missing** |
| Human approval and emergency stop | [Synack article published by CSA](https://cloudsecurityalliance.org/articles/best-practices-to-achieve-the-benefits-of-agentic-ai-in-pentesting) | **Partial.** Stop exists, approval does not. |
| Scope enforced by the system | Same | **Partial** |
| Audit log with reasons | Same, plus XBOW | **Partial.** Transcripts exist, not tamper-evident. |
| Runs on merge and through an API | XBOW, Escape | **Partial.** CI yes, API no. |
| Tickets and fix proposals | XBOW, Aikido, Cobalt | **Missing** locally |
| Report per audience, compliance mapping | Aikido, Cobalt | **Missing** |
| Coverage transparency | Escape | **Recorded but hidden** |
| Self-hosted and private | Aikido's on-premises machine | **Strong** |

## 5. Positioning

**Real strengths:** self-hosted, any model, open code that can be audited, source and live testing in one run, SARIF, an unusually honest finding schema (counterevidence, confidence, and what would change the severity).

**Weaknesses against the field:** no approvals, retest, attack-path view, shared access or published quality numbers for this version.

**Suggested position:** *the pentest agent that shows its proof, and shows what it did not test.* The data for this already exists in the engine. No vendor page reviewed here advertises recording counterevidence for its own findings. That is absence from the pages read, not proof that nobody does it.

## 6. Technology options

Versions, licenses and React ranges were read from the npm registry on 2026-12-22. The viewer uses React 19.2, React Flow 12.11 and dagre 2.0.

| Library | Version | License | React 19 | Verdict |
|---|---|---|---|---|
| `@xyflow/react` | 13.1.0 | MIT | Yes | **Keep v12 for now.** v13 has [breaking changes](https://reactflow.dev/whats-new). |
| `@tanstack/react-table` | 9.3.7 | MIT | Yes | Adopt when findings gain bulk actions |
| `@tanstack/react-virtual` | 3.15.4 | MIT | Yes | Adopt for transcripts and long lists |
| `cmdk` | 1.1.1 | MIT | Yes | Adopt for the command palette. Releases are infrequent. |
| `react-resizable-panels` | 4.28.0 | MIT | Yes | Adopt for direction B |
| `elkjs` | 0.12.2 | EPL-2.0 or GPL-3.0 | n/a | Only if dagre layouts become unreadable. About 479 KB compressed. Choose EPL. |
| `sigma` | 4.1.4 | MIT | n/a | Later, only for graphs of thousands of nodes |
| `echarts` | 6.1.0 | Apache-2.0 | n/a | Not needed at first. Plain SVG covers the proposed charts. |
| `@react-three/fiber` | 9.8.2 | MIT | `<19.4` only | **Reject.** No spatial problem to solve, and it pins React. |

## 7. Agent-safety guidance

The target is hostile input: a page can contain text aimed at the agent. OWASP covers this in the [Top 10 for Agentic Applications](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), including goal hijacking and tool misuse. Practical consequences for this product:

- Enforce scope, budget and approval outside the model.
- Keep approvals rare enough to be read. Too many prompts train people to click yes.
- The OpenAI Agents SDK already in use offers [approvals that can be saved and resumed](https://openai.github.io/openai-agents-python/human_in_the_loop), covers shell and patch tools, and requires a person when it cannot parse the arguments. The page describes the current release. Confirm behaviour against the pinned 0.19.

## 8. What could not be verified

- How any commercial product performs in practice.
- RunSybil's and AttackForge's own sites, and Pentera's deployment model.
- Gartner's market guide, which is gated.
- Live GitHub activity for the open-source projects.
- Whether upstream Strix has since shipped any feature proposed here. **Check this before building**, to avoid duplicating or diverging from upstream.
