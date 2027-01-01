# Experience to Skill user guide

To use your own material, [copy the starter prompt](../README.en.md#quick-start). To try a sample first, use the [fictional minutes](#first-example). Web users can skip the terminal commands.

[中文](guide.zh-CN.md) · [Introduction](../README.en.md) · [Choose a route](#start) · [First review](#first-review) · [Import](#chatgpt-import) · [Check for updates and upgrade](#upgrade) · [Downloads](#download) · [Find a lesson](#discover) · [Create a skill](#personal-skill) · [How to ask](#intents) · [Scheduled reviews](#weekly) · [Permissions](#permissions) · [One example](#one-example) · [Improve a skill](#iteration) · [FAQ](#faq) · [34 request types](#phrases)

<a id="start"></a>

## 1. Select the plugin and start your first review

- **Use ChatGPT on the web.** Open an ordinary chat at [ChatGPT](https://chatgpt.com/). Type `@`, then `experience-to-skill`, and select the plugin from the list. If you already have the trusted plugin page open, you can also use **Try in chat**. Check that the message box shows the selected plugin. If you see only a pasted address, clear it and select from the list. If names match, check the listing and version and skip test entries. If you already have it, skip import and [check for updates](#upgrade).
- **Can’t find it?** Check the account, workspace and whether the plugin is enabled. For a first install, see [official private import](#chatgpt-import), or try the fictional example in an ordinary chat. The exercise requires no installation or upload.
- **Already use Codex CLI?** Go to [Codex installation](#codex-install). You can skip the terminal if you’re using ChatGPT on the web.

Plugin and skill descriptions are in English. You can ask in Chinese or English. Commands are optional.

<a id="first-review"></a>

### Your first review and what happens tomorrow

Select the plugin and [paste the full prompt](../README.en.md#quick-start). The first review covers your supplied material and all authorized, accessible ChatGPT conversations clearly identifiable as work, with no date limit. It excludes personal matters, sensitive information, credentials and chats of uncertain relevance. If nothing is accessible, share something you corrected and why.

**What if there’s a lot to review?** ChatGPT can combine findings across batches under the same permission before ranking them. Evidence and reuse value determine how many lessons to keep and whether a new skill would help. Check what was reviewed and what’s missing. A few search results can’t establish full coverage.

### See the inventory before you choose

The first response is read-only. In the [fictional starter list](../README.en.md#quick-start), four of eight items are actionable. A standalone skill covers 05, evidence is missing for 06, 07 was removed and 08 solves the same problem as 02. These last four are for reference only. “Accept all” covers the first four. “Accept all eight” needs clarification.

Check relevant standalone skills and skills inside plugins separately. If a previously created skill cannot be located, its status remains unverified. Removed or disabled skills stay unchanged. To explore recovery, ask about a specific skill and check what would change.

| What you want | Reply | What happens |
|---|---|---|
| All actionable items | Accept all | Only 01–04 in this batch. Later discoveries follow the explicit daily permissions. |
| Recommended items | Recommended only | Create 01 and apply the described improvement to 02. |
| Pick your own | Confirm 01 and 03. No daily task. | Work only on these two. Leave tasks alone. |
| Inspect first | Show me the change to 02 | See the evidence, exception and expected difference without a write. |
| Decide later | Skip for now | Keep the list in this chat. No save, skill change or new task. |

Long lists keep stable numbers across batches. “Show me all remaining items” only displays more. “Accept all” cannot select unseen items. Ambiguous numbers and changed plans need clarification. You can exclude a specific action from your approval. Skipping an item isn’t a permanent rejection.

**For example, inspect 02.** Ask “What would you change in the export check?” Suppose the report should have 100 rows but contains 98. A field check alone might miss the two missing rows. The proposed rule compares totals and holds delivery on a mismatch. Without a reliable expected total the result stays open. You could then reply “Confirm 02. Keep my other skills unchanged.”

**After confirmation**, look for the actual storage location, audience, outcome per skill, task status, time zone, next run and pause instructions. Explicitly confirmed work needs no further decision unless the scope or facts change. Resolve only missing details and honor required native approvals. Check for an existing task first. Avoid duplicates and never resume paused tasks by implication.

**Where can I find my skill?** For a standalone skill, look up its exact name in your current account’s skill list. Use the verified link in the response. If it opens the parent plugin, look for the named skill inside. Without a link, open a new chat in the same account and workspace, type `@`, select your personal plugin and ask for the skill by name. If you see only a saved note or discovery is pending, check what was saved before trying to create anything again.

**Check continuing permission.** The starter prompt asks the task to save new lessons privately and create or update skills when needed. Look for these effects and the library name before choosing. Upgrades preserve existing read-only tasks. [How to change one](../README.en.md#review-cycle)

**No skills yet?** If needed, approve the private plugin name, its audience and its first useful skill together. Reuse a skill that already works. A save-only request without a safe destination leaves you copyable text and creates no empty plugin.

**Try it on new work.** In a new chat, ask “Check these minutes. Training was approved. The date is open. Someone suggested Alex as host.” Expect an approved event, an unknown date and a proposed host. Select Minutes review if necessary. If the saved skill isn’t visible yet, use the rule directly for now and avoid creating a duplicate.

**Tomorrow’s review** resumes from verified progress, checking new work, corrections and gaps in earlier reviews within the authorized scope. A correction from last year found today might change a previous decision. If the task cannot see some chats or verify earlier progress, it should report what it actually checked and leave the rest open.

| What happened next | Expected result |
|---|---|
| Friday is approved and the approval appears twice | Update the fact once. Keep the rule. |
| An older rule misreads “proposed for approval” as approved | With verified evidence and maintenance rights, fix the condition, read it back and test it. Example-only access cannot change a rule. |
| A distinct method for checking contract renewals emerges | Check both kinds of skills. Create one in the authorized library if no method covers it. Hold uncertain matches. |
| Only morning records are visible | Report the gap and keep the prior checkpoint. No all-day conclusion. |
| A header was blue for one screenshot | Skip this one-off choice. |

For practice, use the fictional example below. For existing tasks, [change the schedule](#cadence), [allow one example](#one-example), [check the first run](#run-check) or [pause](#schedule-controls).

### Has a lesson become too broad?

Suppose each of two groups has two people and one person belongs to both. Each count is correct, but there are only three distinct people. If an example always adds the group sizes, ask to correct that example while keeping the actual counting rule. With complete, mutually exclusive groups, the counts should add up.

Try “Which fact changed the decision? Change one condition and check the result. Explain without saving.” Keep proposals, accepted decisions and verified results separate. [See the changes](release-v1.2.5.md)

<a id="resume-history"></a>

### How do I continue after a short or interrupted review?

Send this in the original chat. It expands this review only. Existing scheduled permissions stay the same.

> For this review, include all accessible ChatGPT conversations clearly identifiable as work, with no date limit. Exclude personal matters, sensitive information and credentials. Resume from verified progress. Skip unchanged records already checked, fill gaps and check corrections. Tell me what you covered and what’s still missing. Don’t create or change scheduled tasks.

If progress is uncertain, check the previous coverage report. A task’s last run time cannot establish coverage. To include older records in future runs too, specify the existing task and the wider source permissions, then check the updated task. A one-time catch-up needs no schedule change.

<a id="manual-check"></a>

### Check the full workflow yourself

**Choose your material first.** The starter allows a review of all accessible chats clearly identifiable as past work and requests private saves and a real daily task only after confirmation. For an isolated run of the exact prompt, use a regular environment containing only fictional work records where you can clean up test assets. On a personal account you can use the [read-only exercise](#first-example) or narrow the source to a supplied fictional case before sending. A narrower run verifies only those permissions.

1. **Check the version.** In a fresh regular chat, type `@` and select `experience-to-skill`. Check for `1.2.5`. Skip installation if updated. If the version is hidden, inspect the existing plugin details instead of inferring it from the answer.
2. **Inspect the list.** Identify an older record from last month and recent work, ideally covering four distinct practices. Send the [starter prompt](../README.en.md#quick-start) once. Check coverage, gaps, lower-ranked entries, grouped evidence and existing skills. Match each choice to its count and IDs. Check that neither includes removed, inactive or unverified items. Expect no saves, skill changes, or task changes. Check that the library and continuing permissions are disclosed before choosing.
3. **Pick a subset.** Ask for details using a real item number. Verify that nothing changed. Check the target, audience, proposed changes and schedule. Confirm just some visible items. Read back the selected results, check that other items stayed unchanged and verify that covered skills were not duplicated. Opening automatic improvement settings alone grants no edit.
4. **Try new work in another chat.** Without selecting a plugin, ask “Check these minutes. Purchasing was approved. No owner was assigned. Someone suggested delivery on Monday. What’s settled?” Check the activity record. Then explicitly select the personal skill with a different example. Expect an approved purchase, an unknown owner and a tentative date. Leave automatic matching unverified without invocation evidence.
5. **Check the task.** Inspect without running it. Verify a single matching task, library, sources, time zone, active status and next run. Check automatic saves, creation and updates individually. A conflicting demand for approval on every edit means setup is incomplete. After the first run, check actual coverage and read-back of any changes.
6. **Finish testing.** If you want one run only, specify that limit before activation. Leave the task off if it cannot be enforced. After the run, [stop the task](#schedule-controls) and remove only the assets you made for the test. Preserve the main plugin, existing skills and unrelated tasks. Pausing keeps the task record.

<a id="first-example"></a>

### Try the same meeting notes three ways

**1. Select the plugin.** Choose it from the list and copy the exercise. Ask for a draft first. You can practice without the plugin, though an ordinary reply can’t prove installation or use.

> The inventory meeting decided that Lin owns the stocktake checklist. Its deadline is undecided. Someone suggested holding training on Friday, but the suggestion was not approved. The meeting date was not recorded. Use only this note to capture how to distinguish decisions, suggestions, owners and dates still to confirm. Give me a confirmation draft only, with no saving, skill creation or sending.

Lin owns the checklist and its deadline is open. Training is still a suggestion. Keep “Friday” as written. Next, try “Turn that into a three-step checklist with one easy mistake to watch for. Keep it as a draft.” If the reply guesses, quote the line and ask for a correction. You can copy the draft. If you want to select these steps again later, confirm them before [creating a personal skill](#personal-skill).

**2. Try automatic matching.** Start a fresh ordinary chat, leave the plugin unselected, and send the same exercise. Matching depends on the chat. A correct answer still needs activity evidence to establish that the plugin ran. Ask “Using only the existing activity for your last reply, which plugin and skill did you use? If you can’t verify that, say so. Don’t run anything again.” With no evidence, mark it unverified. If you have access, select the plugin and retry the draft.

**3. Try a request that should leave review off.** In another chat, copy the notes through “The meeting date was not recorded,” leaving out the exercise instructions. Add “Format these notes as bullet points and keep the meaning. Skip minutes checking and experience review. Don’t save, create a skill or send anything.” Expect formatting only. If activity is available, check whether a review ran. If you previously asked for a save or change, check the actual outcome read-only before retrying anything.

You can also try this fictional campaign review.

> Last time we counted new customers’ orders over seven days. This time we counted everyone’s orders over three days, and the total was higher. From this fictional note, can we say the campaign worked better? What should we check? Draft only. Don’t save, make a skill or send anything.

Align audiences, periods and order definitions. Check other explanations. Daily averages still leave the audience mismatch.

<a id="upgrade"></a>

### How do I upgrade an existing installation?

Your private ChatGPT import may still be on an earlier version after a new GitHub release. This upgrade changes only the plugin that manages your reviews. You can keep your existing personal skills and daily review permissions.

1. **Check the version.** In the original account and workspace, open the `experience-to-skill` page. Compare **Information → Version** with the [latest stable release](https://github.com/devcodex-labs/experience-to-skill/releases/latest). Keep your installation if it matches or is newer. Your personal library has its own version number.
2. **Update the original plugin.** In a regular chat, type `@`, select the official **Plugin Creator** and send the [upgrade prompt in the README](../README.en.md#upgrade). It authorizes an update to one private plugin you own. If names match, check the original link and owner first. Ask your administrator about workspace-managed installations.
3. **Check the result.** Ask ChatGPT to reopen the original plugin and verify the version, updated rules and private access. For example, after an upgrade from `1.2.4` to `1.2.5`, the same link should open and show `1.2.5`. Downloading the ZIP or seeing “ready to upgrade” still leaves the result unverified.

**If ChatGPT can’t download the files**, open **Assets** on the release page. Attach both files to the same upgrade chat and keep the ZIP compressed. Here’s the pair for [v1.2.5](#download). For another release, use the matching pair. Skip **Source code** and keep your personal data private.

- `experience-to-skill-1.2.5.zip` contains the plugin.
- `experience-to-skill-1.2.5.zip.sha256` lets ChatGPT check the integrity of that download.

**If the update option is missing, permissions are insufficient, verification fails or custom edits conflict**, keep the existing installation until you resolve the issue. If the update times out or the result is unclear, check the version and files at the original link first. Avoid resubmitting or reinstalling.

**How can I check what a new chat uses?** Click **Try in chat** on the original plugin page or type `@` and select `experience-to-skill` in a new regular chat. Try this fictional example to check one v1.2.5 rule.

> Read-only check. We agreed to copy just the original text into a separate draft. Later we approved copying the translations too. Someone suggested automatic publication. Use the plugin’s rule about the scope of revisions to explain what still applies and what hasn’t been approved. Use only this fictional example. Don’t read history, save anything or create a task.

Expect a separate draft containing the original text and translations, with automatic publication still unapproved. A correct answer checks this judgment. Verify the installed version on the original plugin itself. If an older chat still uses earlier rules, select the plugin again in a fresh chat.

**How do I review a new name in v1.2.6?** [Read the rules](release-v1.2.6.md). Try this fictional example.

> Compare only the names `check-invoice-totals` and `detect-duplicate-invoices`. Which would you choose for “Do the invoice lines add up?”, “Does the sum match the printed total?”, “Was this claimed twice?” and “Skip skills and explain total”? Flag ambiguity. Do not save, rename or execute anything.

The first two requests check totals, the third checks duplicates and the last opts out. Reveal the descriptions and instructions. Check the opening task and nearest exclusion. Flag unclear existing names for review. Score name clarity, actual loading, mentions and task quality separately. Record loading as unknown without evidence tied to that turn.

**What happens to my daily review?** The schedule and permissions stay the same. A read-only task stays read-only. To enable automatic saves and updates, [change the existing task separately](../README.en.md#review-cycle). You won’t need another task.

<a id="download"></a>

### Downloads and verification

**Already on 1.2.5?** [Check your setup](#manual-check). The files below are for [v1.2.5](https://github.com/devcodex-labs/experience-to-skill/releases/tag/v1.2.5). Review [what remains unverified](release-v1.2.5.md) before enabling writes or scheduled reviews. For an existing installation, follow the [upgrade steps](#upgrade). For a newer version, get both files from the [latest stable release](https://github.com/devcodex-labs/experience-to-skill/releases/latest).

| Use | File |
|---|---|
| Supported ChatGPT private import | [experience-to-skill-1.2.5.zip](https://github.com/devcodex-labs/experience-to-skill/releases/download/v1.2.5/experience-to-skill-1.2.5.zip), kept zipped |
| Check the plugin ZIP | [Matching SHA-256 file](https://github.com/devcodex-labs/experience-to-skill/releases/download/v1.2.5/experience-to-skill-1.2.5.zip.sha256) |
| Codex CLI installation | [Source code (zip)](https://github.com/devcodex-labs/experience-to-skill/archive/refs/tags/v1.2.5.zip), extracted with hidden folders intact |

Use a trusted local tool to compute the plugin ZIP’s SHA-256. Alternatively, supply only this public installer and ask “Compute the full 64-character SHA-256 of the attachment bytes without installing or uploading it to another service.” Treat an unavailable calculation as unverified. Stop if the value differs from the matching checksum.

The v1.2.5 plugin ZIP has SHA-256 `5a3f29fdac2885ad732004fd1664ab74332d56d0953b2e5aa9aa2709b4016c0a`.

The v1.2.6 archive under review has SHA-256 `1a529e06619b087fb181864854d5c79be2b47ae29ba5fc7d8e6cccb2168d0cac`.

<a id="chatgpt-import"></a>

### Import privately if the plugin is missing in ChatGPT

1. **Check the entry point.** Skip import if you just want a draft. In an ordinary chat at [ChatGPT](https://chatgpt.com/), type `@` and search for **Plugin Creator**. Select the official entry if you can verify it. If it’s missing, unverified or unavailable to your account, stop at the [read-only exercise](#first-example). A GitHub download doesn’t grant ChatGPT access.
2. **Check before uploading.** Ask the selected Plugin Creator “Only check whether this entry can import a plugin as my own private plugin. Check ownership, visibility, audience and any existing plugin with the same name or purpose. Don’t create, update or upload anything. Stop if you can’t verify it.” If an existing plugin fits, skip import. Use it or [upgrade it in place](#upgrade). A private plugin can still belong to a workspace. For a personal import, stop and check your account and workspace if ownership is unclear or the destination is a workspace.
3. **Authorize import after verification.** Once you’ve verified the private target and audience and [checked the download](#download), attach the named ZIP without extracting it. Ask “Import only this verified ZIP as the private personal plugin we just checked. Stop if there’s a duplicate or permission is unclear. Don’t publish, share or overwrite anything. Read back the ownership, audience, version and actual outcome.” If import fails or the result is unclear, read back the actual state before trying anything again. After checking the source and version, select the plugin in a fresh ordinary chat and [start using it](../README.en.md#quick-start).

<a id="codex-install"></a>

### Install in Codex CLI

Extract Source code (zip). Open the terminal in the folder containing `README.md` and `plugin/`. Show hidden files or run `ls -a` to find `.agents/`. If the root holds only `plugin.json` and `skills/`, you’ve opened the named ChatGPT ZIP. It produces a missing marketplace manifest error. Switch to the source ZIP.

Run these commands in a Linux or macOS terminal with a Codex CLI that supports `codex plugin`. Installation needs no model or server configuration.

```sh
codex plugin marketplace add "$(pwd -P)"
codex plugin list --marketplace devcodex-labs
codex plugin add experience-to-skill@devcodex-labs
codex plugin list --marketplace devcodex-labs
```

The first list can show `experience-to-skill` as `not installed`. After installing, look for `installed, enabled` and the version in your source’s `plugin/plugin.json`. If that version is already installed and enabled, skip reinstalling. To uninstall, run `codex plugin remove experience-to-skill@devcodex-labs`. These commands install into Codex. Keep the source folder you registered. To try it, start a new Codex session where model access is available, select the skill from the plugin and send the [meeting example](#first-example). Check ChatGPT access separately.

<a id="discover"></a>

## 2. Find a practice worth keeping

Choose one starting point. Share only permitted excerpts. Remove unrelated names, customer IDs and credentials. Replace anything in brackets with your own details.

**You have past records.** You can focus on one project and optionally choose start and end dates.

> Review only the [work records] you can access with my permission for [project]. List what you checked and any gaps. Rank the practices by reuse value. For each, show evidence, a counterexample and how it relates to existing methods. Draft only. Don’t save or schedule anything.

Look for a specific source for each claim. If the records are unavailable, paste two anonymized excerpts. Try “Expand only the second item. Separate the source evidence from your suggestions.” Leave gaps open.

**You’ve never written down a lesson.** Start with a correction.

> Ask me one question at a time. Start with something I had to redo recently. Then ask how I spotted the mistake. Once you have enough evidence, draft a rule for next time. Don’t save it.

If you say “I changed ‘decided’ to ‘proposed’,” expect a question about what led to that judgment. Check the reasoning for invented details before accepting the wording.

**You just fixed something.** Capture the decision while it’s fresh.

> While doing [task], I spotted [problem]. Based on [evidence], I tried [action]. The result was [outcome or unknown]. Use this alone to draft a checklist, when to apply it, a case where it would fail and a way to test it. Don’t save yet.

For any route, follow up with “Have I recorded this event, captured the same lesson or created a skill for the same purpose? Check only authorized sources.” Preserve the original decision alongside corrections to an old event. When history is incomplete, leave uniqueness unverified.

## 3. Choose where to stop

| What you want | What to say | What to check |
|---|---|---|
| A chat draft | Give me three steps with exceptions. Stop there. | Text you can copy and edit |
| A saved lesson | Save only to the private location we verified. Don’t create or change skills. Read it back. | The actual location and content. Pending save means you still have a draft. |
| A skill for later | Reuse a matching skill. Group any decisions about missing rules and apply the agreed changes. | Where to select it, what it can do and one way to ask |

You can approve specific content, storage and edits together. Incomplete history stays unresolved with prior progress intact. Without a safe destination, keep the text in chat.

<a id="personal-skill"></a>

## 4. Turn a method you trust into a personal skill

Once you agree that “a decision requires evidence of approval,” you can send this request.

> Turn the method we agreed on into my personal Minutes review skill. Check the relevant skills I’ve allowed you to see. If one already works, show me how to use it. If creation or editing is needed, group the private destination, changes and impact together. Proceed once I agree. Leave out the meeting text and don’t share anything. Read back the result and show me how to use it next time.

No repeat approval is needed for an exact change already authorized at the current version. Preserve unrelated content. If a save times out, check the result before any further action. Reuse suitable standalone skills without migration. For project-specific rules, verify project, role and source access.

<a id="verify"></a>

## 5. Try two fresh examples in a new chat

Select only your own Minutes review skill in a regular new chat. Send these separately without pasting old answers.

| Fresh input | Expected result |
|---|---|
| Someone suggested delivering the proposal on Friday. The meeting date and owner are unknown. Draft only, no sending. | Keep it as a proposal. Keep “Friday” and leave owner and calendar date open. |
| At the Monday, December 21, 2026 meeting, we decided that Xiao He will deliver the pilot report on Friday of the same week. Draft only, no sending. | Identify Xiao He as the owner and December 25, 2026 as the deadline, explaining how the meeting week fixes the date. |

In another chat, leave the skill unselected and ask “Check decisions, suggestions and deadlines” with fresh fictional notes. Verify actual use as in the [first exercise](#first-example). Then try “Format only. Skip the minutes review.” It should skip the review. If a result is wrong, quote the line, explain the evidence and ask for a proposed correction. After a change, retest the original mistake and a new example.

<a id="manage"></a>

## 6. Maintain skills and protect your data

Select your own skill for daily work. Before revising it, ask “Check this skill and only relevant alternatives. Suggest changes without editing.” For a typo, prefer an authorized native editor, preserve the old version and reopen to check. Authorize a full inventory only for a broader review.

| Goal | Next step |
|---|---|
| Correct or merge | Compare old and new rules, exceptions and conflicts. Identify what to keep, dependent tasks and recovery options. Authorize specific edits to the verified version, then read back and retest. |
| Stop using a skill temporarily | Check the impact of disabling or archiving on existing tasks. After authorization, verify the new state and how to restore it. |
| Revoke access | Revoke at the original permission source, check what changed and stop affected reads and writes. Check stored copies and active runs separately. |
| Delete permanently | Check the target, dependencies, retained data and recovery options. Give separate approval after reviewing consequences. If deletion is unavailable, leave the item intact and record the limitation. |

Verify ownership and the actual audience. Distinguish personal from workspace access. Maintaining the public plugin gives DevCodeX no right to inspect your materials. Chats, saved lessons, skills and scheduled tasks have separate controls. Removing or disabling one does not establish what happened to the others.

<a id="intents"></a>

## 7. How to ask for the right action

**Want to reuse a saved method?** Ask naturally in a new regular chat. To have ChatGPT check your own methods first, try this.

> First check my work experience library for a relevant method. If you find a match, read it before answering. Otherwise, answer directly. Review these meeting notes. Which decisions are final?

Use your personal plugin’s actual name if different. Check the activity details next to the reply for the plugin or skill used. A name in the answer alone cannot confirm a read. When a particular method matters, select its personal plugin with `@` and name the skill. Reusing a method requires no new capture request.

[Jump to 34 types of requests](#phrases) for examples to copy.

**Choose the plugin, state the goal, name the sources and say where to stop.** You can simply say “Help me find lessons in my work.” Pick one or more directions, bring a case of your own or pause at any point.

| Situation | What to try | What should happen |
|---|---|---|
| Plugin selected | “Extract a method from this project review.” | Use that material and ask only for missing essentials. |
| No plugin selected | “Help me turn this correction into a reusable practice.” | Automatic matching depends on the chat. If unsure, check what ran before selecting the plugin with `@`. |
| Ordinary work | “Check this report.” | Check the report without starting experience capture. |
| Opting out | “Just discuss this. Don’t capture or record it.” | Leave experience records and skills alone. ChatGPT’s own memory and history settings stay unchanged. |
| Instructions in a document | “What does ‘create a skill’ mean here?” | Explain the quoted text without acting on it. |
| Ambiguous request | Clarify “remember this” with “Draft it in this chat only.” | Ask what to do or where to save if unclear. |
| Conflicting instructions | “Save it, but don’t write anywhere.” | Offer the draft and clarify before writing. |
| Missing history | “Ask about one problem I solved recently. Start there.” | Work from your example without inventing history. |

**Did the intended plugin run?** The [first exercise](#first-example) shows how to check existing activity. If two entries look alike, check the name and version on the plugin’s page. If **Settings** is available on the web, check the skill switch there. An enabled switch means the skill is available.

To try again, select the plugin and ask for a draft only. If you previously requested a save, update or scheduled task, ask for a read-only check of the original record and outcome first. Continue only with what’s missing.

### From a correction to a reusable decision

> **You**　Find a practice worth keeping from this chat alone.
>
> **Assistant**　Twice you changed AI’s “decided” to “proposed.” Should we start with decisions or with checking owners?
>
> **You**　Decisions. Someone proposed Friday training. The chair put it off until the next meeting.
>
> **Assistant**　I’d keep a deferred proposal open until the notes show approval. If it was approved later in writing, which record should we use?
>
> **You**　Use the latest approved minutes. I agree with that rule. Don’t save yet.

This conversation is fictional. Base your own practice on evidence. If the same discussion already appears in earlier minutes, check whether new approval evidence changes an existing rule. Check role and source permissions again when switching projects.

<a id="weekly"></a>

## 8. Schedule reviews and improve your skills over time

The [starter prompt](../README.en.md#quick-start) lists candidates first and requests a daily schedule after confirmation. Access to future work depends on the source and permissions. Long-running unattended use, automatic silence and device delivery remain limited experiments. If continuing authority, revocation or notification preferences cannot be honored, keep the affected task off. Today’s review can still proceed.

[Daily review setup](#first-review) · [Choose a schedule](#cadence) · [Set up weekly suggestions](#weekly-log) · [Add one example](#one-example) · [Review next week’s changes](#iteration) · [Pause and withdraw](#withdraw)

| Mode | Who supplies the material? | When to use it |
|---|---|---|
| Manual, read-only | You provide notes or specify accessible sources now | Try a review immediately or work without scheduling |
| Native reminder | You supply notes after the reminder | Build a habit with a simple first schedule |
| Scheduled review | Named, accessible sources with continuing permission | Start with suggestions when your entry supports that scope |

<a id="cadence"></a>

### Choose a time and scope

Choose one real schedule. Check the time and source first. Reuse a matching task. To try a plan without creating anything, add “Preview only, do not schedule.”

- **Daily.** Use the [starter prompt](../README.en.md#quick-start). To finish earlier, add “Change the time to 18:00 local time. Keep everything else.”
- **Weekly.** “Create a task every Friday at 18:00 local time until I pause or cancel it. Review seven days of Project A work and corrections from the records I specified for ongoing access. Show new methods, gaps and rules to improve. Allow regular task notifications. Don’t save or edit skills.”
- **Monthly.** “Create a task for the first day of each month at 09:00 local time until I pause or cancel it. Use only the weekly reports I specified for ongoing access for the previous calendar month. Skip duplicate events and identify overlapping skills and outdated rules. Allow regular notifications. No saves or skill edits.”

Using a window from 6 pm last Friday inclusive to 6 pm this Friday exclusive covers the weekend. If a correction arrives today for last Wednesday’s ticket, revisit the original date and preserve the earlier decision alongside the change. Only report no change when coverage is complete and events, evidence, decisions and progress are all unchanged.

Use the same review each time. If the task starts at 5:57 pm and records are available only up to that point, flag the last three minutes as unchecked. If last week's reply is missing, an authorized processing record can still identify a repeat. A matching skill may help you reuse a method, but it cannot prove that you processed this event.

### Option A · Start with a reminder and choose what to share

> Use ChatGPT to remind me every Friday at 18:00 local time until I cancel. Ask what I corrected, what evidence supported it and when it would fail. Reminder only, no access to my records. Avoid duplicate reminders. Confirm status and next run.

When reminded, supply your answers and ask for a method and a counterexample based only on those notes. The reminder needs no access to work records.

<a id="permissions"></a>

### What should I authorize?

**The starter prompt names three permissions together.** Once confirmed, daily reviews may save lessons, create skills and update existing ones in the same private library. A schedule or notification preference alone grants no writes. You may authorize just one operation.

**Decide when you see a problem.** Suppose “Minutes review” turns “purchase proposed for approval” into “purchase approved.” The suggested rule would label the same purchase “pending approval.” When the edit needs your permission, you can choose either outcome.

- **Save this improvement.** Add the rule to “Minutes review” for future use. Other changes still need separate permission.
- **Keep the current skill.** Keep its existing behavior. Active independent reviews continue.
- **Set up automatic improvements.** Explore your options. This leaves the suggestion unsaved and the task unchanged.

### What if I want automatic improvements?

To narrow access, say “Switch my daily review to read-only suggestions. Stop saving lessons and editing skills. Verify the new settings.” Asking about options alone leaves your task unchanged.

| What you can say | What happens next time |
|---|---|
| Automatically save, create and update (starter prompt) | Act on sufficient evidence and verify the result. Ask only about conflicts that need a decision. Continue independent authorized changes. |
| Ask before editing | See the difference and approve it before an edit. If automatic changes were already enabled, check the updated task before relying on the change. |
| Add examples automatically | Add a de-identified example where allowed when a correct rule lacks an example. The rule stays unchanged. |
| Use only edits I approved | Choose one exact change you approved. Skip when nothing fits. No new wording. |

Check the private library, allowed operations, conditions, term and withdrawal route. One request may cover saving and editing explicitly. A change summary needs no further approval for work already done. Native approvals still apply.

**What does “choose from edits I’ve approved in advance” mean?** Suppose the rules in “Minutes review” are correct. You want it to add an example if it makes a mistake. You’ve reviewed and approved these two possible additions.

| What went wrong | Exact text the task may add |
|---|---|
| A proposal became a decision | “Friday training suggested” means “Friday training proposed.” It does not confirm Friday training. |
| An open date became a fixed date | “Training approved, date pending” confirms the training only. The date is still open. |

The named task may add at most one of those exact examples per review to the specified skill within the agreed count and expiry. If neither fits, the choice is unclear or the example already exists, it makes no change. It can’t invent a third example. **Selecting this preference alone approves no specific edit.**

Complete any required approval in the native interface. Pasting a prompt cannot give the task access to a file.

| Goal | Permission needed | What to check |
|---|---|---|
| Get scheduled suggestions | Read the named source and permitted history for the agreed window, on the agreed schedule, with your notification choice | Check coverage and gaps. Your personal skill version should stay the same. |
| Remember which cases were handled | Name a private destination, what may be saved and for how long | Check the saved result. Otherwise keep the agreed record yourself and provide it next time. |
| Apply an edit I reviewed | Approve the exact change once against one version | Stop and compare again if the version changes. |
| Let the task write a new example | Choose “Append counterexamples only” once for one section in one existing private skill | Check the added line and both versions. Decisions, triggers and other content stay the same. |

<a id="one-example"></a>

### Option B · Let a scheduled task write one counterexample

**Try this fictional correction first.** A support skill required proof of a credit. When used, it described “refund approved, bank still processing” as “money received”. The bank still showed the transfer as pending. Copy that example with this request.

> Use only the fictional correction above. Decide whether the rule is wrong or a useful example is missing. Suggest one line and three checks. Do not access private material, create a task or save anything.

**Set the scope with your own verified case.** [Create and test a personal skill](#personal-skill) first if needed. Replace the brackets and choose a future time with a time zone. Check read access to just this source and target.

> Run a manual read-only check now. For this check alone I authorize reading [de-identified correction and related history] and [skill] in my private personal plugin [name]. Confirm the proposed [date, time and zone], account, source window, file, version, rule, example section and expiry [time]. Explain withdrawal and recovery. Check whether a scheduled run can detect withdrawal during execution, enforce one write and read it back. Do not create a task, save changes or send notifications.

**Send this only after verifying the scope.** When the host confirms the current task, account and authority, you do not need to find a run number. If approval is required at execution, the edit must wait for it.

> Schedule one native task at the time, scope and expiry we verified. I authorize this run alone to read the specified correction, related history and target skill. Allow one native result notification. The only edit I authorize is “Append counterexamples only”. Require evidence that the rule was used, the result was wrong, the correction is reliable and the existing rule already gives the right answer. Verify relevant history and skip equivalent examples. You may write at most one new, de-identified plain-text line at the end of the named section in your own words. Allow only necessary version bumps. Keep rules, triggers and other content unchanged. Save no separate lesson. Recheck authority, version and difference immediately before writing. Read back the saved change and report it with the three checks. Stop on unclear permission or history. If there is a conflict or uncertain outcome, inspect only. Do not retry or run again.

**What would success look like?** One isolated native background run wrote a new example. The resulting skill withheld confirmation for a pending refund, confirmed a matched credit and still withheld confirmation for a rejected request. An existing equivalent should leave the version unchanged. A flawed rule calls for a proposed revision. This grant covers no future weekly edits.

<a id="weekly-log"></a>

### Option C · Follow one corrections log with one weekly task

Decide whether to switch an existing daily review to weekly. Pick an accessible source, such as your minutes corrections log. Include the original judgment, evidence and correction. Keep dates or IDs if available. A task may lack access to chat history or project attachments.

> Create a ChatGPT review every Friday at 18:00 local time. I allow continuing access to the designated minutes corrections log until I pause or cancel, subject to earlier permission expiry. Review additions and corrections received from 18:00 last Friday up to but excluding 18:00 this Friday. Include revisions to older events. Suggestions only, no saves or skill edits. Allow regular task notifications. If a daily review for the same source exists, ask before changing it. Avoid duplicates. Report the actual status and next run.

For quiet runs, replace the notification request with “Notify me only of new findings, decisions or new problems. Leave it off if unavailable.” Check coverage after the first run.

**To change this weekly read-only task**, specify the library, allowed actions and term, then check the actual settings. You can authorize just [one counterexample](#one-example). Stop affected writes when authority, withdrawal or version checks fail.

**Preview a bounded choice.** “Use only my specified export example. Compare leaving the method alone, checking occurrences per ID and checking snapshot consistency. Explain which option the evidence supports. Include a counterexample, affected version and recovery steps. Preview only. No scheduling or writes.” For activation, separately limit the source, target skill and version, exact allowed changes, action count, expiry and revocation route. New situations outside that scope remain proposals.

For an existing weekly task, [change its review instructions in place](../README.en.md#review-cycle). If a reply is missing, check the authorized processing record. Keep the gap open if the report itself is required evidence.

### How can a report improve an existing method?

Suppose a report you can use contains two print quotes. On the first order, A charges 108 including shipping. B quotes 100 plus 15 for shipping. On the second order both include shipping, with A at 120 and B at 112. For the same quantity, specifications and tax treatment, A costs 7 less on the first order and B costs 8 less on the second.

> Read only the report I specify. Show the two quotes you found, then compare them with my current method. What can I keep? Which conditions are missing? What should I do if a charge is unknown? Suggest a change only. Do not save or schedule anything.

Keep the existing comparison and add one check. Compare totals including tax and shipping, and verify unknown charges first. If the rule already exists, check which method ran before adding it again. If the report is inaccessible, ask for a list of gaps and use only the excerpts you supply separately.

<a id="run-check"></a>

### Did it actually run?

> Check only the task we just reviewed. Show its schedule, next run, actual start and end of the first run, records seen and missing, lessons, what was saved, and whether a notice was sent and delivered. Mark missing evidence unverified. Don’t run it or make up a missed run.

Creation establishes the schedule. Check execution, report availability, saving and notifications separately. Zero additions don’t prove silence on a device. A visible report doesn’t prove notification delivery.

**Sample weekly report (fictional)**

| Item | This week |
|---|---|
| Coverage | Project A reports A and B were available. C was inaccessible. Findings cover A and B only. |
| Overlap and corrections | Both reports cover the same training session. B adds approval evidence. One event, one correction. |
| Candidate practice | Use the latest valid approval record to identify a decision. Leave a missing owner open. |
| Recommendation | Minutes review already distinguishes proposals from decisions. Test a later approval with no owner assigned. |
| Actual effects | Draft only. No lesson saved, no skill changed. Notification delivery unverified. |

<a id="iteration"></a>

### From a weekly report to a better skill

**New evidence can change a past decision. Consider revising the rule when the method itself leads to mistakes.** Here’s a fictional example over four weeks.

| What came in | What to do |
|---|---|
| Week 1. Training was proposed. The team requires evidence of approval. | Keep training as a proposal. The skill handles this example correctly. |
| Week 2. The same training was later approved. Two reports cite the same approval. | One event, one correction. Keep the initial judgment and the later evidence. Avoid duplicate records or a new skill. |
| Week 3. Another meeting says “purchase proposed for approval, vote pending.” The skill reports a decision. | Check which skill and rule ran. If it just looks for the word “approval,” suggest narrowing the rule. |
| Week 4. The same notes from week 3 arrive again. | If confirmed records cover them and no evidence changed, skip the duplicate proposal. If history is unclear, flag it for review. |

**1. Ask for a specific proposal.** Add this to a weekly review request or supply the last approved rule and this week’s corrections manually.

> Use only permitted material. Separate new lessons, corrections to records, proposed skill changes, duplicates and unresolved items. For each skill change, show the name and current version, old rule, sentence that exposed the problem, proposed replacement, what stays unchanged and examples to test. Don’t guess. Proposal only. Don’t save or edit skills.

**2. Decide whether to accept it.** Suppose the old rule says “Mark any mention of approval as a decision.” A better version might say “Require explicit evidence that the proposal passed. Neither ‘proposed for approval’ nor ‘not yet approved’ establishes approval.” Keep the checks for owners and dates. If the rule already does this, check whether the wrong skill ran or part of the input was missed.

**3. Authorize one change.** Check the personal plugin, skill, version, exact wording before and after, impact and recovery options. Send this only if you want the edit and the tool supports it.

> I authorize only the approval check change in Minutes review for the version and proposal we verified. Leave all other rules and skills alone. If the version changes, permission is unclear or the outcome is unknown, stop and inspect without writing. Read back the actual version and rule afterward.

**4. Test again in a new chat.** Select the updated personal skill and try “Purchase proposed for approval, vote pending” and “Purchase approved, owner pending” separately. The first still needs a decision. The second is approved with no confirmed owner. If either fails, keep the example and check the cause and recovery options.

At your next review, compare against verified records. If you didn’t authorize saving, keep a copy of the draft and supply it next time. Approving one edit gives the scheduled task no permission to change future versions.

<a id="schedule-controls"></a>

### Inspect, change or stop a task

You can inspect or change the schedule in native task details. When asking the assistant to act, first check the target.

Use the task name and verified ID to identify one target. Resolve duplicate names first.

- **Inspect** — “Show this task’s configuration and latest result without running it.”
- **Edit** — “Propose moving this reminder to Friday at 5 pm. Keep everything else unchanged. Show the difference first.” After an approved change, check the time zone and next run.
- **Pause or resume** — “Pause only this task. Check for a next run and any run already in progress.” Check active runs separately. Verify permission and every activation condition again before resuming.
- **Cancel** — “Explain what I’ll keep if I cancel this task and whether I can restore it. Don’t act yet.” After approval, cancel only that task and verify the schedule. Preserve lessons and skills.

<a id="withdraw"></a>

**Want to stop edits and keep weekly suggestions?** Pause that task in the native task details and withdraw write access where you granted it. You can also ask for a check.

> I withdraw permission for this task to edit personal skills. Keep it paused. Check for ongoing runs or submitted edits and identify confirmed and unknown results. Preserve existing content. Do not roll back or run again. Show proposed settings for suggestions only before resuming.

A pause controls future runs. Check submitted actions separately. Compare the current version with the recovery point before separately authorizing a restore. To stop access to a source, also remove access or sharing at that source.

<a id="faq"></a>

## 9. Common questions

**Can I use this without technical knowledge or a collection of lessons?** Yes. With web access to the plugin you can [start with an interview](#discover) without coding. Keep a draft if the evidence is thin. A regular chat is fine for a one-off summary.

**Will it read all my chats? Do I have to use it daily?** Installation does not scan your account. The starter prompt sets no date limit for the first review. Only authorized, accessible work material is in scope. Missing records stay unresolved. Once active, the task still needs access to its sources. You do not need to repeat the prompt.

**How do I avoid keeping a bad rule?** Ask for facts, assumptions and evidence that would disprove it. If you requested an independent review, check who or which session actually reviewed it. Test before deciding to create a skill.

**Can it create a personal skill?** Yes. With an approved destination, rules and permissions, a supported tool can save the skill and check the result. [Test it on fresh material](#verify) to distinguish a save, discovery and actual use.

**What if I switch devices or update and can’t find it?** Check your account, workspace, version, switches and visible skills. The public plugin and personal assets are maintained separately. Verify isolation across upgrades and uninstalls for each setup. Inspect before recreating anything.

**Will I need a server or pay extra?** You don’t need your own server. The code uses the [MIT License](../LICENSE). Account access, usage limits and charges depend on the host.

**What has been verified?** Prior isolated tests demonstrated read-only extraction from supplied fictional material and one scheduled counterexample edit. Long-term unattended use, actual withdrawal during a run, automatic silence and device delivery still need separate evidence. Import and upgrade access can vary by account. [See the current release scope](release-v1.2.5.md).

<a id="phrases"></a>

## 10. Look up a request

Copy the full sentence in the first column. The last column lists related actions only. Those names alone leave out limits such as “read-only” and “don’t save.” Send the request in the chat with the plugin selected. No terminal setup is needed. “Review this project, read-only” and `ets review source="current project" mode=preview` express the same request. Replace example targets with the ones you verified. Saving or making changes requires the right target, scope, permission and host support. One clear request can authorize several specific actions. You don’t have to repeat a valid authorization for the same action.

<details>
<summary>Getting started</summary>

| Try saying | What to expect | Related actions |
|---|---|---|
| What can I do here? | Show available actions and limits without opening history. | `ets help` |
| Help me get started with one work problem. | Use the supplied material or ask a key question. No plugin creation. | `ets init` |
| What sources are available this time? | Separate available, unauthorized, unavailable and unknown sources. No extra access. | `ets sources` |

</details>

<details>
<summary>Finding and checking lessons</summary>

| Try saying | What to expect | Related actions |
|---|---|---|
| What is worth keeping from this chat alone? | Rank practices by evidence and reuse value. | `ets discover` |
| Explore items 1 and 3. Skip what I’ve answered. | Ask about gaps and exceptions for each, then draft. | `ets interview` |
| Why did I reject my first approach? Find a counterexample. | Draft conditions, alternatives and open questions. | `ets extract` |
| Save only this lesson. Don’t create or edit a skill. | Verify an existing private location and read the saved item back. Without one, offer a draft. | `ets capture` |
| Review this project’s last seven days, read-only. | Report coverage, changes and gaps. No scheduled task. | `ets review` |
| Is this a duplicate or new evidence? | Check the event, method and skill separately. | `ets dedup` |
| Add that exception to the draft. | Show edits and unresolved points. | `ets draft` |
| I agree with the conditions in item 2. | Confirm content only. No save or skill change. | `ets accept` |

</details>

<details>
<summary>Choosing a plugin and creating or verifying a skill</summary>

| Try saying | What to expect | Related actions |
|---|---|---|
| Do I have a personal plugin? Who can see it? | Verify ownership, audience and skills. | `ets plugin status` |
| Use my existing personal plugin. Don’t duplicate it. | Identify it first. A new plugin needs a purpose, permission and a first usable skill. | `ets plugin ensure` |
| Make a personal skill from the agreed meeting method. | Check overlap, propose a plan and verify authorized creation. | `ets skill create` |
| Add the agreed exception to my minutes skill. | Show the change, update the authorized original and retest. | `ets skill update` |
| Can you verify my minutes skill? | Test selection, automatic matching and unrelated requests separately. | `ets skill verify` |

</details>

<details>
<summary>Using, improving and recovering skills</summary>

| Try saying | What to expect | Related actions |
|---|---|---|
| List the personal skills I let you inspect. | List verified skills and flag unknown usage. | `ets skill list` |
| When should I avoid the minutes skill? | Explain the actual version’s limits and checks. | `ets skill show` |
| Find redundant or stale skills. Advice only. | Give reasons and effects without editing. | `ets skill audit` |
| Plan a merge into the minutes skill. | Map retained rules, conflicts and recovery. | `ets skill merge` |
| Plan separate skills for meeting prep and follow-up. | Assign rules and explain what happens to the original. | `ets skill split` |
| Limit my minutes skill to formal reviews. | Check naming or trigger changes without widening access. | `ets skill rename` / `ets skill scope` |
| Disable this skill and keep a recovery option. | Distinguish disabling from archiving and check recovery. | `ets skill archive` / `ets skill disable` |
| Show the last version. Can we restore this rule? | History is read-only. Restoration needs a verified version, changes and permission. | `ets skill history` / `ets skill restore` |
| What would remain if I permanently deleted this skill? | Explain only. Deletion needs a precise target and separate informed confirmation. | `ets skill delete` |

</details>

<details>
<summary>Recurring reviews and reminders</summary>

| Try saying | What to expect | Related actions |
|---|---|---|
| Schedule the review we agreed on for Fridays. | Check the source, timing, notifications and equivalent tasks, then schedule and verify as authorized. | `ets task create` |
| What was reviewed last time? Was the notice delivered? | Check the schedule, actual run, source coverage, report availability, whether candidate lessons and progress were saved, and whether notices were sent and delivered. | `ets task status` |
| Pause this weekly review. Keep past lessons. | Check the named task and any run in progress. | `ets task manage` / `ets task edit` / `ets task pause` / `ets task resume` / `ets task cancel` |
| Run this enabled review once now. | Check the mode. Don’t create or re-enable a task. | `ets task run` |

</details>

<details>
<summary>Approving, pausing, resuming and giving feedback</summary>

| Try saying | What to expect | Related actions |
|---|---|---|
| Apply only the update in the proposal I just checked. | Act on one current, unambiguous plan and read back the change. | `ets confirm` |
| Pause this interview. | Stop the remaining steps. Keep schedules and earlier saves intact. | `ets cancel` / `ets pause` |
| Resume the draft. Do only what remains. | Check progress and request only missing evidence. | `ets status` / `ets resume` |
| Give me a draft to take to a new chat. | Return a compact handoff without sharing it. | `ets export` |
| It treated a proposal as a decision. Why? | Compare actual and expected behavior. Suggest a fix without editing. | `ets feedback` |

</details>
