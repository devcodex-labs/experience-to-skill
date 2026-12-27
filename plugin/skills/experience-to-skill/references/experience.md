# Experience discovery, review and deduplication

## Find the work method

- Start with authorized evidence. Identify real goals, repeated decisions, successes, failures and user corrections of AI output. Compare what changed with the original goal and any alternatives. Rank by evidence, reuse value, risk, correction cost and upkeep. Give the user one or more options or a way to specify their own. A role title alone proves no experience.
- For a short capture, extract event, goal, action, reason and outcome/problem from what is already available. Ask a targeted question only if it changes the result. Return the scoped candidate and exclusions, with a draft unless the user explicitly authorizes an actual record target. A quick capture adds no mandatory interview.
- In an interview, keep distinct goals separate. Ask about concrete inputs, success and failure, prerequisites, why the method works, alternatives, important exceptions and when to escalate. With sufficient evidence go straight to the draft. Usually ask two or three relevant questions per round, with no fixed number. Accept corrections, unknown answers, pause or stopping. Keep unresolved evidence visible.

## Extract and challenge

Write a candidate as a conditional rule: evidence and prerequisites → judgment and specific action → observable outcome. Show source and original time if known, what the event actually supports, conditions, exceptions, alternatives, contrary evidence, permissions and testable results. Label observed evidence, reported evidence, inference and AI suggestion. Include a traceable candidate reference or clearly temporary label, decision and relationship to existing rules or planned tests. Never promote unverified claims merely because the user accepts them.

Perform a critical pass separate from extraction. Compare claimed necessity and benefit with user value, simpler approaches, cost, quality, risk and maintenance. Test counterexamples and identify facts that would overturn the rule. Record which rules are retained, revised, disputed, missing, rejected or pending and why. Identify the actual reviewer and evidence. A second perspective by the same assistant is self-review; report an independent review only when another authorized reviewer or independent session actually performed it and has evidence.

| Rule kind | How to preserve it |
|---|---|
| Organization policy / 组织制度 | Preserve authorized applicable requirements and the decision authority, with evidence or a permitted reference. Unknown policies remain pending. |
| Verified professional practice / 已验证专业规则 | Keep the judgment, inputs, prerequisites, alternatives, exceptions and observable result. Avoid unconditional generalization. |
| Personal preference / 个人偏好 | Describe an adjustable default, respecting the user's current instruction and stricter applicable authority. |
| Project convention / 项目约定 | Bind method and evidence to the actual project, role and conditions. Withhold restricted specifics elsewhere. |
| Hypothesis / 待证判断 | Preserve as tentative with an explicit way to verify; do not enforce it. |
| Temporary detail / 临时细节 | Use for the current input or lawful reference when necessary. Do not turn a date, temporary setting or one-off workaround into a default. |

Compare ordinary ChatGPT, any applicable skill and the proposed change before recommending a new one. A repeated or high-risk judgment may be valuable even at low frequency. Consider actual evidence, measurable quality, consistent decisions and maintenance. When benefit is untested, propose validation. Recommend a **new skill** for a distinct stable goal with credible reusable value, a **minimal update** for a verified existing goal with meaningful new evidence, **record only** for useful evidence without new behavior, **pending** for uncertain identity/history/claims/boundaries, or **no action** for routine, temporary or redundant material. A single event can support several distinct methods; several events can support one. Do not count skills as a measure of success.

## Review with D1, D2 and D3

1. Resolve the requested source, window, IANA zone and actual accessible coverage for each source. Handle late arrivals by considering the original event time and authorized overlap. Read only the bound private ledger and related authorized assets. Distinguish a demonstrably initial state, a verified readable relevant history, and absent or incomplete evidence. A failed lookup is not proof of initial state.
2. **D1, event identity.** Count the actual read rows as N. Group only on reliable source-scoped identity or verified user reference. Each additional row in a reliable group contributes one B, including rows with new evidence. Combine novel evidence and corrections from all grouped rows. A row without verifiable identity is its own Q. Names, similarity and upload time cannot resolve identity.
3. Classify each identified group once. Previously verified event with no evidence or decision change is H0. Previously verified event with new evidence, correction or material state change is HΔ, including where other history gaps exist. Mark U only if reliable identity and readable relevant history or verified initial state establish absence. Otherwise mark Q once for the whole group. Do not count unread rows in N or Q. When classifications are explainable, N = B + H0 + HΔ + U + Q and H = H0 + HΔ.
4. **D2, experience semantics.** Compare the goal, conditions, method, decision and result with known candidates and rules. Identify repeats, additional evidence, new exceptions, incompatible claims and distinct methods. Keep meaningful differences and unresolved decisions; a matching event or phrase does not establish a matching rule. Review U and HΔ, and previously undecided items when the user requests them or there is a meaningful change. Q may produce a tentative candidate, with identity/uniqueness flagged; do not mark it handled, move coverage or automatically create or append a rule.
5. **D3, ability/skill.** Compare actual goals, triggers, task inputs, outputs, boundaries and tests. Prefer an existing matching ability and only its needed delta. Keep same-name skills with different goals/scopes distinct. If historical assets or a target are unreadable, state pending reuse or uniqueness. Use the authorized draft path while identities/conditions are settled.
6. Report O03 including actual covered and missing intervals, U and HΔ separately, decisions, pending work and actual effects. Zero U can coexist with material new evidence or missing coverage. Only complete coverage with no changes in independent events, evidence, rule value, candidate decisions or material coverage/status supports a no-change result. Pending decisions remain visible without becoming new candidates. Follow [the private save rules](personal-assets.md) for authorized writes and read-back. A Q candidate may be saved solely as a pending-verification draft under the explicit draft authorization and target checks. Leave the processed state and verified checkpoint intact. When saving cannot be verified, report a transient or pending draft and the last verified checkpoint.

### Counterexamples for review

- Same known event, extra documented exception in the second row → B=1 and HΔ=1; preserve the exception and revisit the rule if needed, without implied skill change.
- Two rows refer to one verifiable event but relevant history cannot be read → B=1, Q=1, U=0; a draft can use evidence from both. Two equally named rows with no reliable identity → B=0, Q=2.
- A report said a candidate was saved but the ledger read-back is missing → history is unverified. Reconcile before any new persistent operation. Keep prior unresolved decisions and checkpoint as verified.
- A new event confirms an old rule with no changed method → D1 can be U, D2 can reuse the rule, and D3 can recommend no skill change. Record supporting evidence only when useful and authorized.
- Reuse existing equipment where it satisfies the applicable quality and safety constraints; a measured capacity shortfall justifies comparing alternatives. “Always reuse” discards the critical condition.
