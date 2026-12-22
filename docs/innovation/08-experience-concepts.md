# 08. Experience concepts

Three directions for the web viewer. **These are wireframes only.** No prototype code was written, because the brief requires separate approval. All names and numbers are invented sample data.

## At a glance

| | A. Evolutionary | B. Workstation | C. Intelligent workspace |
|---|---|---|---|
| Best for | Everyone, soon | Expert pentesters | Leads, developers, mixed teams |
| Core idea | Same screens, nothing hidden | Everything in one dense window | Start from the decision, drill to proof |
| Needs | Existing data | T-08, T-15, T-35 | T-17, T-28, T-30, T-31 |
| Risk | Low | Medium | High |
| Main limit | Still one run at a time | Steep learning curve | Relies on data and quality measures that do not exist yet |

## A. Evolutionary modernization

**Philosophy:** keep what works and show what is hidden. Fewer dead ends, more proof.

**Navigation:** Overview, Findings, Coverage (new), Agents, Runs. Report download is a button, not a page.

```text
+------------+----------------------------------------------------------------+
| strixMAX   | app.example.test      Completed, 1h 12m, $6.40    [Download v] |
|            |----------------------------------------------------------------|
| Overview   |  C 1    H 3    M 4    L 2    Info 5   |  Coverage: 3 gaps  >   |
| Findings 15|----------------------------------------------------------------|
| Coverage  3| [/ search      ] [Severity v] [Target v] [Confidence v]        |
| Agents   9 |  C  Order total can be negative    POST /orders      High      |
| Runs     4 |  H  Invoice readable by others     GET /invoices/{id} High     |
|            |  H  Stored script in profile name  POST /profile     Medium    |
|            |----------------------------------------------------------------|
|            |  > 1 warning: scan stopped at 95% of budget                    |
+------------+----------------------------------------------------------------+
```

| Item | Design |
|---|---|
| Key screens | Findings with filters, finding detail with doubts and history, coverage matrix |
| Dashboard | Severity counts and coverage gaps side by side, then the list |
| Components | App shell > run header > filter bar > findings list > detail |
| Visualization | V1 coverage, V5 improved agent graph, V8 cost |
| Interaction | Deep links, `/` search, `j` and `k` |
| Distinctive | Coverage given equal weight to findings |
| Advantages | Uses existing data, small steps, easy to merge upstream |
| Limits | No memory between runs, no team features |

## B. Advanced professional workstation

**Philosophy:** an expert's desk. Dense, keyboard first, nothing hidden behind pages.

**Navigation:** no page changes. Resizable panels and a command palette. Layouts can be saved.

```text
+--------------+------------------------------------+-------------------------+
| AGENTS       | REQUEST / RESPONSE                 | FINDING H-02            |
| v root   $2.1| GET /invoices/1042  HTTP/1.1       | Invoice readable by     |
|   recon  done| Authorization: Bearer [redacted]   | others                  |
|   authz  RUN | ---------------------------------- | Confidence: High        |
|   xss    idle| HTTP/1.1 200                       | Against: none found     |
| FINDINGS     | {"owner":"user-b", ...}  <- proof  | Would drop if: route    |
| C 1 H 3 M 4  | [Run again] [Edit] [Copy as curl]  | needs a shared secret   |
| > H-02 authz |------------------------------------|-------------------------|
|   H-03 xss   | TIMELINE  recon ===---             | APPROVALS 1             |
|              |           authz   ====*==          | DELETE /cart/7          |
|              |           xss       ==   ==        | [Allow] [Edit] [Refuse] |
+--------------+------------------------------------+-------------------------+
| > steer authz: also try the export endpoint            Ctrl+K  $4.10 / $10  |
+-----------------------------------------------------------------------------+
```

| Item | Design |
|---|---|
| Key screens | One workspace with layouts for hunting, review and approval |
| Dashboard | None. Status lives in the bottom bar. |
| Components | Panel grid > agent tree, exchange viewer, detail, timeline, approvals |
| Visualization | V4 timeline, V6 surface tree, V7 access matrix |
| Interaction | Linked panels: select an agent and every panel follows. Take over from an agent. |
| Distinctive | Person and agents share the same request view |
| Advantages | Fastest for experts, natural home for approvals |
| Limits | Poor on small screens, needs stored exchanges and live updates, overlaps with Caido's own interface |

## C. Next-generation intelligent experience

**Philosophy:** answer first, proof one click away. The page says what matters, how it knows, and what it does not know.

**Navigation:** Today, Paths, Proof, Coverage, Ask.

```text
+----------------------------------------------------------------------------+
| app.example.test                        since 12 Nov: 2 new, 1 fix proven  |
|                                                                            |
|  One path leads to customer data.                    Demonstrated, 14:02   |
|                                                                            |
|  (1) Open signup --> (2) Read any invoice --> (3) Reset by email --> DATA  |
|      proven              proven                  suggested - - -           |
|                                                                            |
|  Fix step 2 and this path closes.   [What if fixed?]  [Open proof]         |
|----------------------------------------------------------------------------|
|  Not tested: file upload, admin API (no admin account)   [Test these]      |
|----------------------------------------------------------------------------|
|  Ask: "why was admin skipped?"                                             |
|  No admin login was provided. See agent recon, step 41.            [step]  |
+----------------------------------------------------------------------------+
```

| Item | Design |
|---|---|
| Key screens | Today (the decision), Paths, Proof Capsule, Coverage, Ask |
| Dashboard | One main message, the change since last time, the gaps. The message is built by rules from data, not written freely by a model. |
| Components | Story shell > path map > proof panel > ask panel |
| Visualization | V2 attack path, V3 comparison, V4 replay |
| Interaction | What-if on a path, ask about anything selected, test a gap |
| Distinctive | States its own limits as prominently as its findings |
| Advantages | Understood by non-specialists, clearest difference from competitors |
| Limits | A wrong headline is costly. Needs T-27 to be trusted, and new data for paths. |

**Motion:** the path draws itself once, new findings slide in, and flow moves along demonstrated links only. Everything is still under reduced-motion settings.

## Recommendation

**Build A now, using C's order of information, and add B's panels only where experts ask for them.**

1. A needs only existing data and fixes the worst problems.
2. C is the destination, but it would be misleading before evidence, matching and quality measures exist.
3. B's approval and request panels are valuable by themselves once T-04 and T-21 are done.

All three can share one set of design tokens and components, so A is not wasted work.

## Next step, needs approval

Clickable mock screens of A, B and C with sample data, kept outside the shipped application.
