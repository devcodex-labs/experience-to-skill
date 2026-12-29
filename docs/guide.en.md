# Experience to Skill user guide

To use your own material, [copy the starter prompt](../README.en.md#quick-start). To try a sample first, use the [fictional minutes](#first-example). Web users can skip the terminal commands.

[中文](guide.zh-CN.md) · [Introduction](../README.en.md) · [Choose a route](#start) · [First review](#first-review) · [Import](#chatgpt-import) · [Downloads](#download) · [Find a lesson](#discover) · [Create a skill](#personal-skill) · [How to ask](#intents) · [Scheduled reviews](#weekly) · [Permissions](#permissions) · [One example](#one-example) · [Improve a skill](#iteration) · [FAQ](#faq) · [34 request types](#phrases)

<a id="start"></a>

## 1. Select the plugin and start your first review

- **Use ChatGPT on the web.** Open an ordinary chat at [ChatGPT](https://chatgpt.com/). Type `@`, then `experience-to-skill`, and select the plugin from the list. If you already have the trusted plugin page open, you can also use **Try in chat**. Check that the message box shows the selected plugin. If you see only a pasted address, clear it and select from the list. If names match, check the listing and version and skip test entries. Use an existing working installation.
- **Can’t find it?** See [official private import](#chatgpt-import), or try the fictional example in an ordinary chat. The exercise requires no installation or upload.
- **Already use Codex CLI?** Go to [Codex installation](#codex-install). You can skip the terminal if you’re using ChatGPT on the web.

Plugin and skill descriptions are in English. You can ask in Chinese or English. Commands are optional.

<a id="first-review"></a>

### From one correction to your first review

Select the plugin and send [the prompt in the README](../README.en.md#quick-start). Choose the short or advanced version. Try this fictional exchange in the same chat without creating a task.

**Nothing written down yet?** Describe one sentence you corrected. With no material, the assistant should ask about that case first. If you already provided enough evidence, it can go straight to a draft.

> **You**　I changed “Friday training confirmed” back to “Someone proposed training on Friday.” The minutes for M17 show a proposal and no vote. Use only this information. Don’t save anything.
>
> **A useful draft**　Look for the words that document a decision. Keep a proposal as a suggestion. A date alone cannot prove approval. If the group explicitly approved training but left the date open, write “Approved, date pending.”

This gives you evidence to look for next time. “Be more careful” leaves out that judgment. Without relevant history, keep the draft and leave its novelty open.

If your only note is “I changed the header to blue for today’s screenshot”, there may be nothing to keep. A review can end without creating a skill.

**See the choices together.** Approve only the parts you want. The others can stay at the draft stage.

| Your goal | What to specify | What to check |
|---|---|---|
| Find lessons in past work | Name an authorized source and time range, such as 90 days of corrections to minutes | Check actual coverage and gaps. Paste a de-identified excerpt if necessary. |
| Keep the lesson | Choose a private destination and the exact material to save | Check the saved text on read-back. If unsaved, keep your own copy. |
| Reuse it next time | Compare any existing minutes skill first. If there is a gap, confirm the private plugin and first skill or the specific change. | Check the version and difference, then [try two new cases](#verify). |
| Review daily | Confirm a source the task can read, time zone, start and end, notifications and allowed actions | Check the actual status and next run. Inspect coverage and suggestions after the first run. |

**Want only a daily or weekly report?** For example, reply “Use the log we checked for daily reviews. Suggestions only. Do not save lessons or edit skills. Use the schedule we previewed.” Leave the task off if it cannot keep unchanged results quiet as requested. If you want a result every time instead, explicitly allow native result notifications.

**What will tomorrow’s review cover?** For a daily review at 23:00 Asia/Shanghai, check new records and corrections from the last verified cutoff up to, but excluding, the current cutoff. If no progress was saved, provide the earlier summary and its known time range. A single excerpt only establishes what was in that excerpt.

**Check what changes with new material.** Assume these cases come from the same log and earlier decisions and processing history are verified. Consider each row separately.

| What happened next | What a useful review would say |
|---|---|
| M17 received formal approval. The same approval arrived twice. | Count one factual correction and skip the duplicate. The method still works. |
| M18 was approved without a date | Record “Approved, date pending.” Reuse the method on the new event. |
| M19 was misclassified because an older rule looked only for the word “approved” in “not yet approved” | Suggest a revised decision test and a contrasting case. Permission to append examples alone cannot change the rule. |
| The second half of the log was unavailable | Report the gap and keep the last verified progress point. Unread material cannot support a no-change claim. |

Choose either a daily or a weekly review. Check for a matching task first. [Change the schedule](#cadence) · [Authorize an example](#one-example) · [Verify the first run](#run-check) · [Pause and withdraw](#withdraw)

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

<a id="download"></a>

### Download v1.1.2

Open the [v1.1.2 release](https://github.com/devcodex-labs/experience-to-skill/releases/tag/v1.1.2) or follow a direct link below. For newer versions, see the [latest stable release](https://github.com/devcodex-labs/experience-to-skill/releases/latest). Always match the installer and checksum versions.

| Use | File |
|---|---|
| Supported ChatGPT private import | [experience-to-skill-1.1.2.zip](https://github.com/devcodex-labs/experience-to-skill/releases/download/v1.1.2/experience-to-skill-1.1.2.zip), kept zipped |
| Check the plugin ZIP | [Matching SHA-256 file](https://github.com/devcodex-labs/experience-to-skill/releases/download/v1.1.2/experience-to-skill-1.1.2.zip.sha256) |
| Codex CLI installation | [Source code (zip)](https://github.com/devcodex-labs/experience-to-skill/archive/refs/tags/v1.1.2.zip), extracted with hidden folders intact |

Use a trusted local tool to compute the plugin ZIP’s SHA-256. Alternatively, supply only this public installer and ask “Compute the full 64-character SHA-256 of the attachment bytes without installing or uploading it to another service.” Treat an unavailable calculation as unverified. Stop if the value differs from the matching checksum.

The v1.1.2 plugin ZIP has SHA-256 `b9cfd812fb8064675c410a61da6a772e0c91e516f82c80daa4d615cb4b6fb90f`.

<a id="chatgpt-import"></a>

### Import privately if the plugin is missing in ChatGPT

1. **Check the entry point.** Skip import if you just want a draft. In an ordinary chat at [ChatGPT](https://chatgpt.com/), type `@` and search for **Plugin Creator**. Select the official entry if you can verify it. If it’s missing, unverified or unavailable to your account, stop at the [read-only exercise](#first-example). A GitHub download doesn’t grant ChatGPT access.
2. **Check before uploading.** Ask the selected Plugin Creator “Only check whether this entry can import a plugin as my own private plugin. Check ownership, visibility, audience and any existing plugin with the same name or purpose. Don’t create, update or upload anything. Stop if you can’t verify it.” If an existing plugin fits, check its version and use it. A private plugin can still belong to a workspace. For a personal import, stop and check your account and workspace if ownership is unclear or the destination is a workspace.
3. **Authorize import after verification.** Once you’ve verified the private target and audience and [checked the download](#download), attach the named ZIP without extracting it. Ask “Import only this verified ZIP as the private personal plugin we just checked. Stop if there’s a duplicate or permission is unclear. Don’t publish, share or overwrite anything. Read back the ownership, audience, version and actual outcome.” If import fails or the result is unclear, read back the actual state before trying anything again. After checking the source and version, select the plugin in a fresh ordinary chat and try the [exercise](#first-example).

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

The first list can show `experience-to-skill` as `not installed`. After installing, look for `installed, enabled` and the version of your source, here `1.1.2`. If that version is already installed and enabled, skip reinstalling. To uninstall, run `codex plugin remove experience-to-skill@devcodex-labs`. These commands install into Codex. Keep the source folder you registered. To try it, start a new Codex session where model access is available, select the skill from the plugin and send the [meeting example](#first-example). Check ChatGPT access separately.

<a id="discover"></a>

## 2. Find a practice worth keeping

Choose one starting point. Share only permitted excerpts. Remove unrelated names, customer IDs and credentials. Replace anything in brackets with your own details.

**You have past records.** Start with one project and a short period.

> Review only the [work records] you can access with my permission for [project] over the last seven days. Give the dates in Shanghai time. List what you could and couldn’t see. Rank up to three practices by reuse value. For each, show evidence, a counterexample and how it relates to existing methods. Draft only. Don’t save or schedule anything.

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
| A skill for later | Check for an existing skill. Give me a proposal and test cases without changing anything. | Why to create, reuse or update, with scope and risks |

Accepting wording, saving a record and changing a skill are separate decisions. When saving an explicitly authorized draft with incomplete history, keep its review status open and preserve prior progress. Stick to a chat draft if there’s no safe destination.

<a id="personal-skill"></a>

## 4. Turn a method you trust into a personal skill

For “Minutes review,” put the rules you accept in the same chat. Ask to see the proposal first.

> Check only my authorized skills. If there’s a match, show which exception is missing. Otherwise propose a Minutes review skill. Explain when to run it, when to skip it, who can use it, what would change and how to test and recover it. Don’t create or update anything yet.

Look for the reason behind the rule, such as requiring evidence of approval before calling something a decision. For a new personal plugin, check its name, personal ownership, audience and first skill. For project-specific work, spell out the project, role and source permissions to verify on each use.

**Ready to create it?** Check the destination and tool permissions first. The following request authorizes creation. Skip it if you only want a draft.

> Create “Minutes review” only in the private personal plugin we checked. Use the approved rules and exceptions. Leave out the original notes and don’t share it. Read back the rules and tell me where it was saved, its version, where to select it and what still needs testing.

If you have no personal plugin, authorize the specific first plugin and the skill it will contain before creation. For an existing skill, change only the agreed parts of the version you checked. After a timeout, uncertain result or competing edit, inspect the current state before doing anything else. Avoid duplicate creation or overwriting. If creation is unavailable, take a copy of the proposal and pending steps to a supported tool and check permissions again.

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

Try a suggestion using the material you provide now. A reminder only asks you for notes. Long-running unattended operation, automatic silence and notification delivery are limited experiments. Leave the affected task off if continuing authority, revocation or notification preferences cannot be honored.

[Daily review setup](#first-review) · [Choose a schedule](#cadence) · [Set up weekly suggestions](#weekly-log) · [Add one example](#one-example) · [Review next week’s changes](#iteration) · [Pause and withdraw](#withdraw)

| Mode | Who supplies the material? | When to use it |
|---|---|---|
| Manual, read-only | You provide notes or specify accessible sources now | Try a review immediately or work without scheduling |
| Native reminder | You supply notes after the reminder | Build a habit with a simple first schedule |
| Scheduled review | Named, accessible sources with continuing permission | Start with suggestions when your entry supports that scope |

<a id="cadence"></a>

### Choose a time and scope

These examples request previews only. Use Shanghai time (Asia/Shanghai) for these examples or adjust the time zone, workdays and project to suit you.

- **End of day.** “Preview a daily 6 pm reminder to note one correction I made today. Reminder only. Don’t read records or create a task.”
- **Weekly review.** “Preview a Friday 6 pm review of authorized Project A records for the preceding seven days, ending just before 6 pm. Show new practices, corrections and gaps. Don’t save, change skills or schedule anything.”
- **Monthly summary.** “Preview a 9 am review on the first of each month. Use only the weekly reports I specify from the previous calendar month. Deduplicate events and flag overlapping skills or outdated rules. Advice only, no changes or scheduling.”

Using a window from 6 pm last Friday inclusive to 6 pm this Friday exclusive covers the weekend. If a correction arrives today for last Wednesday’s ticket, revisit the original date and preserve the earlier decision alongside the change. Only report no change when coverage is complete and events, evidence, decisions and progress are all unchanged.

Use the same review each time. If the task starts at 5:57 pm and records are available only up to that point, flag the last three minutes as unchecked. If last week's reply is missing, an authorized processing record can still identify a repeat. A matching skill may help you reuse a method, but it cannot prove that you processed this event.

### Option A · Start with a reminder and choose what to share

> Preview a Friday 6 pm Shanghai time reminder to answer three questions. What did I correct? What evidence told me to do so? Where would the rule fail? Remind me only, with no history access. Check for an existing reminder first. Show the next time, how I’ll be reminded and how to pause. Don’t create a task yet.

After checking the details, if reminders are supported, say “Create only the reminder we just reviewed. Read back its name, time zone, next occurrence and status.” When reminded, paste your three answers and ask “Use only these notes to draft one lesson with a counterexample and a test. Don’t save it.” If reminders are unavailable, use the same prompt manually.

<a id="permissions"></a>

### What should I authorize?

Select Experience to Skill in a regular chat. If you only want a weekly report, use the first row. Ask to see the scope before agreeing. Complete any required approval in the native interface. Pasting a prompt cannot give the task access to a file.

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

> Preview a single native task for [date, time and zone]. Use only [de-identified correction and allowed relevant history] to check the existing [skill] in my private personal plugin [name]. For this preview I allow reading just this source and target. Show the account, schedule, source window, actual file, version, applicable rule, example boundaries, expiry [time], withdrawal route and recovery point. Check whether the task can observe withdrawal during execution, enforce one write and read it back. A native result notification is fine. Do not schedule or write yet.

**Send this only after verifying the scope.** When the host confirms the current task, account and authority, you do not need to find a run number. If approval is required at execution, the edit must wait for it.

> Create and schedule the verified task for one run only. I authorize “Append counterexamples only”. Require evidence that the rule was used, the result was wrong, the correction is reliable and the existing rule already gives the right answer. Verify relevant history and skip equivalent examples. You may write at most one new, de-identified plain-text line at the end of the named section in your own words. Allow only necessary version bumps. Keep rules, triggers and other content unchanged. Save no separate lesson. Recheck authority, version and difference immediately before writing. Read back the saved change and report it with the three checks. Stop on unclear permission or history. If there is a conflict or uncertain outcome, inspect only. Do not retry or run again.

**What would success look like?** One isolated native background run wrote a new example. The resulting skill withheld confirmation for a pending refund, confirmed a matched credit and still withheld confirmation for a rejected request. An existing equivalent should leave the version unchanged. A flawed rule calls for a proposed revision. This grant covers no future weekly edits.

<a id="weekly-log"></a>

### Option C · Follow one corrections log with one weekly task

**Limited experiment.** Long-running unattended operation, automatic silence and device delivery still need full verification. You can preview this flow first. Actual operation depends on actual access to new records, verified execution identity and permission, and support for your notification choices. Never assume access to project attachments or all chats.

1. **Choose a source and preview.** Specify a minutes corrections log the task can access. Include a stable ID, date, mistake, evidence and correction. For example, “M17, Tuesday, incorrectly marked purchase approved, proposal awaiting a vote, corrected to pending.” Name your actual file and agree on an end date and time zone. Suggestions require no write permission or phone receipt.

   > Preview a Friday 6 pm Shanghai time review of my specified minutes log. Cover last Friday at 6 pm through this Friday just before 6 pm, plus authorized corrections received this week for older records. Show available evidence, gaps and proposed improvements. Suggest only. Do not schedule, save or edit.

2. **Choose allowed effects.** Suggestions are the default. Separately name a destination to save lessons, or approve exact edits and alternatives. To add examples only, check the limits below first. If continuing permission, revocation or safe updates cannot be verified, keep the proposal pending.

   > Preview “Append counterexamples only” for that log and the designated example section of my existing private personal minutes skill. Allow at most one de-identified example per week when the rule was used, a mistake and reliable correction are documented, the existing rule entails the result and no equivalent exists. Keep judgment and triggers unchanged. Save no other record. Identify account, task, file location, starting version, covered transitions, expiry, revocation and recovery. Do not act yet.

3. **Activate only after checking.** Fill in the actual source, expiry and any target needed for your chosen action. Send the following only if the selected mode works and you want activation. Choose “Suggestions only” for advice. An explicit mute applies even to errors.

> Use a native ChatGPT task every Friday at 6 pm Shanghai time to extract lessons with Experience to Skill from the source, window and expiry we verified. Suggestions only. Save no separate record and do not edit skills. Native result notifications are fine. Check for an existing task first to avoid duplicates. Leave it off if any condition cannot be met. Read back the actual settings and next run.

For quiet weeks, replace the notification preference with “Notify only for valuable new findings or a first important exception. Keep repeats and unchanged results quiet. Leave it off if that cannot be honored.” Weekly edits need a separate check of continuing permission, total allowance, permitted versions, overlapping runs, history, withdrawal and expiry. Only then replace both sentences “Suggestions only. Save no separate record and do not edit skills.” with “Append counterexamples only within the verified continuing grant. Save no separate record.” Keep suggestions only if anything is unclear. A single-use grant cannot carry over.

4. **Check the first and later results.** If “proposed for approval” became “approved”, consider adding the missing example only when the existing rule is correct. After an authorized append, check the version and difference, then retest the mistake, “approved” and an old case. A repeat needs no edit. A later approval changes that event alone. Propose corrections to flawed rules. Keep old reports with their own runs. Flag unavailable records.
5. **Stop when needed.** Pause the native task and check in-flight work. Expired, revoked or uncertain permission stops affected access, use, disclosure and pending writes. Completed edits are not automatically undone.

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

**Will it read all my chats? Do I have to use it daily?** Installation doesn’t scan your account. You can supply one example whenever you like. Try a [reminder](#weekly) for regular reviews.

**How do I avoid keeping a bad rule?** Ask for facts, assumptions and evidence that would disprove it. If you requested an independent review, check who or which session actually reviewed it. Test before deciding to create a skill.

**Can it create a personal skill?** Start with a proposal. Delivery depends on the available tool, the personal destination, permissions and your approval. [Test in a new chat](#verify) to distinguish saving a skill from finding it and using it.

**What if I switch devices or update and can’t find it?** Check your account, workspace, version, switches and visible skills. The public plugin and personal assets are maintained separately. Verify isolation across upgrades and uninstalls for each setup. Inspect before recreating anything.

**Will I need a server or pay extra?** You don’t need your own server. The code uses the [MIT License](../LICENSE). Account access, usage limits and charges depend on the host.

**What’s been verified?** Separate native tasks demonstrated read-only extraction from supplied fictional material and one independent scheduled run that wrote, saved and read back a new counterexample in an isolated private skill. Long-running unattended use, actual withdrawal during a run, automatic silence and device delivery still need separate evidence. Import and upgrade access can vary by account. [See the v1.1.2 release scope](release-v1.1.2.md)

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
| Preview a Friday review. Don’t schedule it yet. | Distinguish reminders and automatic reviews. Check timing, sources and notifications. | `ets task create` |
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
