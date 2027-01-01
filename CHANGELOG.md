# Changelog

## v1.2.6

- Give new skills task-specific names. Check natural wording, a paraphrase, a neighboring task and an opt-out before revealing descriptions.
- Put the main use case first. Preserve existing identifiers and distinguish host loading, response mentions and answer quality.
- [Examples](docs/release-v1.2.6.md) · [Verification status](tests/release-v1.2.6.md)

## v1.2.5

- Keep earlier constraints when a user changes just one part of a decision. Preserve the scope of one-time exceptions.
- Check the description, rule and example against the same evidence. Correct only the affected part and check the actual saved content when available.
- [Review the example](docs/release-v1.2.5.md) and [check the evidence](tests/release-v1.2.5.md).

## v1.2.4

- Fix the daily review starter in both languages. After the first selection, the full request explicitly authorizes private saves, new skills and minimal updates in the confirmed library.
- Check the actual task instructions for missing or conflicting permissions. Keep existing read-only tasks and narrower grants unchanged unless explicitly revised.
- Separate notifications from decisions. See [usage and limits](docs/release-v1.2.4.md) and [verification](tests/release-v1.2.4.md).

## v1.2.3

- Check standalone and plugin skills separately. Keep covered, grouped, removed, inactive and unverified entries outside all selection options. Show counts and IDs for eligible actions. Restoring a specific removed skill requires its own decision.
- Replace the v1.2.2 candidate before public release. List every distinct candidate found, including lower-priority choices. Show what is already covered and where evidence is missing.
- Wait for a selection before saving, changing personal skills or setting up the requested schedule. A request for details or a deferral keeps everything unchanged.
- Handle batching, verified continuation and duplicates within the skill. Show how to find each delivered skill and what daily reviews can do.
- Offer a concrete before-and-after example when an edit needs approval. Opening automatic improvement settings grants no permission to write.
- Start a real review with a [starter prompt](README.en.md#quick-start). Ask about outstanding choices together and continue independent work if one step is unavailable.
- Include all accessible, authorized work chats in the first review without a date cutoff. [Resume a partial review](docs/guide.en.md#resume-history) from verified progress and check new work, corrections and gaps.
- Request a daily local-time review with no imposed trial period. Respect earlier permission expiry and keep future edits separately scoped. Reuse matching skills and tasks.
- Keep explicit read-only, preview, pause and save-only requests narrow. See [what changed](docs/release-v1.2.3.md) and [release evidence](tests/release-v1.2.3.md).

## v1.1.2

- Use trusted native execution and account context for a scoped review. Preserve checks for expiry, revocation, limits and conflicts.
- Check private personal edits against their actual audience. Keep unrelated files intact and verify only the intended change and necessary version bumps.
- Document a real one-time background append in an isolated skill, with three checked outcomes. Add bilingual weekly review, permission and withdrawal examples. See the [release notes](docs/release-v1.1.2.md) for the limits of continuing access and delivery.

## v1.1.1

- Keep descriptions and operating instructions in English, with 34 paired Chinese and English intent examples. Reply in the user's language.
- Use one review method across early and late starts. Keep incomplete intervals open and distinguish reusable methods from verified event history.
- Allow an authorized fictional preview without an exposed run ID. Keep all checks on protected access, revocation, approvals and writes.
- Add first-use examples, a capability table and copyable scheduling prompts in both languages. See the [release notes](docs/release-v1.1.1.md).

## v1.1.0

- Offer five starting points and short drafts. A separate opt-in can append one new de-identified counterexample under an existing rule in a designated private section.
- Review a named source and distinguish accessible evidence from gaps. Compare an existing method with a correction before suggesting a new skill.
- Separate permission to read, save a lesson and apply a specific edit. Recheck scope, expiry and revocation before each affected action. Keep protected material out of results after revocation.
- Allow a choice among specifically approved edits only when the host can enforce the limits, expiry and revocation.
- Add bilingual examples and regression checks for explicit mute and the limits of stored instructions. See the [release scope](docs/release-v1.1.0.md) for the boundaries of unattended operation, quiet results and notification delivery. These remain limited experiments. Authorization, revocation, conflict handling and safe recovery still apply.

## v1.0.0

- Added one public experience-management skill with five references for interaction, experience, personal assets, review and verification.
- GitHub distribution includes the source, a ZIP package, its SHA-256 checksum and the MIT license. ChatGPT access and import depend on the available host entry point.
- Unattended review and background saving, automatic silence and related notification delivery are limited experiments. Preview and manual review are available alternatives. See the [release scope](docs/release-v1.0.0.md) for the conditions and remaining verification.
