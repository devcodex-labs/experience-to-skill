# Experience to Skill user guide

Try a fictional meeting first. See whether you can turn the reason for a correction into a rule you can use next time. If you use ChatGPT on the web, skip the terminal commands.

[中文](guide.zh-CN.md) · [Introduction](../README.en.md) · [Choose a route](#start) · [Import](#chatgpt-import) · [Downloads](#download) · [Find a lesson](#discover) · [Create a skill](#personal-skill) · [How to ask](#intents) · [Scheduled reviews](#weekly) · [Improve a skill](#iteration) · [FAQ](#faq) · [34 request types](#phrases)

<a id="start"></a>

## 1. Open a web chat and try one example

- **Use ChatGPT on the web.** Open an ordinary chat at [ChatGPT](https://chatgpt.com/). Type `@`, then `experience-to-skill`, and select the plugin from the list. If you already have the trusted plugin page open, you can also use **Try in chat**. Check that the message box shows the selected plugin. If you see only a pasted address, clear it and select from the list. If names match, check the listing and version and skip test entries. Use an existing working installation.
- **Can’t find it?** See [official private import](#chatgpt-import), or try the fictional example in an ordinary chat. The exercise requires no installation or upload.
- **Already use Codex CLI?** Go to [Codex installation](#codex-install). You can skip the terminal if you’re using ChatGPT on the web.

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

### Get v1.0.0 from GitHub

Go to [GitHub Releases](https://github.com/devcodex-labs/experience-to-skill/releases), open [v1.0.0](https://github.com/devcodex-labs/experience-to-skill/releases/tag/v1.0.0) and expand **Assets**, or use the links below.

| What you want to do | Which file to download |
|---|---|
| Import privately through a supported ChatGPT entry | [experience-to-skill-1.0.0.zip](https://github.com/devcodex-labs/experience-to-skill/releases/download/v1.0.0/experience-to-skill-1.0.0.zip). Keep the ZIP intact for upload. |
| Check the ChatGPT ZIP | [experience-to-skill-1.0.0.zip.sha256](https://github.com/devcodex-labs/experience-to-skill/releases/download/v1.0.0/experience-to-skill-1.0.0.zip.sha256). It contains the checksum and filename for comparison. |
| Install in Codex CLI | [Source code (zip)](https://github.com/devcodex-labs/experience-to-skill/archive/refs/tags/v1.0.0.zip). Extract it and install from the source root. |

**Check the ZIP without a terminal.** Open GitHub’s `.sha256` file in a text editor. Attach only the public named ZIP to a trusted chat that can compute checksums from files. Ask the following.

> Compute the SHA-256 of the actual bytes in this ZIP attachment and give me all 64 hexadecimal characters. Don’t extract, interpret or execute its contents, or create anything. If you can’t access the attachment or compute the checksum, say you couldn’t verify it.

Compare every character with GitHub’s full published value. The SHA-256 for the v1.0.0 plugin ZIP is `d876b9f4801eeb60f27b87a6eec25c911c9d9b8f057c87889d5deccb7dd5a041`. Wait if you get no result, an echo of the expected value or any mismatch. If you use a terminal, put the named ZIP and checksum file in the same directory. On Linux with `sha256sum`, run `sha256sum -c experience-to-skill-1.0.0.zip.sha256`. On macOS with `shasum`, run `shasum -a 256 -c experience-to-skill-1.0.0.zip.sha256`. The full MIT license comes with the ZIP and as a separate [LICENSE](https://github.com/devcodex-labs/experience-to-skill/releases/download/v1.0.0/LICENSE) download.

<a id="chatgpt-import"></a>

### Import privately if the plugin is missing in ChatGPT

1. **Check the entry point.** Skip import if you just want a draft. In an ordinary chat at [ChatGPT](https://chatgpt.com/), type `@` and search for **Plugin Creator**. Select the official entry if you can verify it. If it’s missing, unverified or unavailable to your account, stop at the [read-only exercise](#first-example). A GitHub download doesn’t grant ChatGPT access.
2. **Check before uploading.** Ask the selected Plugin Creator “Only check whether this entry can import a plugin as my own private plugin. Check ownership, visibility, audience and any existing plugin with the same name or purpose. Don’t create, update or upload anything. Stop if you can’t verify it.” If an existing plugin fits, check its version and use it. A private plugin can still belong to a workspace. For a personal import, stop and check your account and workspace if ownership is unclear or the destination is a workspace.
3. **Authorize import after verification.** Once you’ve verified the private target and audience and [checked the download](#download), attach the named ZIP without extracting it. Ask “Import only this verified ZIP as the private personal plugin we just checked. Stop if there’s a duplicate or permission is unclear. Don’t publish, share or overwrite anything. Read back the ownership, audience, version and actual outcome.” If import fails or the result is unclear, read back the actual state before trying anything again. After checking the source and version, select the plugin in a fresh ordinary chat and try the [exercise](#first-example).

<a id="codex-install"></a>

### Install in Codex CLI

Extract [Source code (zip)](https://github.com/devcodex-labs/experience-to-skill/archive/refs/tags/v1.0.0.zip) for v1.0.0. Open the terminal in the folder containing `README.md` and `plugin/`. Show hidden files or run `ls -a` to find `.agents/`. If the root holds only `plugin.json` and `skills/`, you’ve opened the named ChatGPT ZIP. It produces a missing marketplace manifest error. Switch to the source ZIP.

Run these commands in a Linux or macOS terminal with a Codex CLI that supports `codex plugin`. Installation needs no model or server configuration.

```sh
codex plugin marketplace add "$(pwd -P)"
codex plugin list --marketplace devcodex-labs
codex plugin add experience-to-skill@devcodex-labs
codex plugin list --marketplace devcodex-labs
```

The first list can show `experience-to-skill` as `not installed`. After installing, look for `installed, enabled` and version `1.0.0`. If that version is already installed and enabled, skip reinstalling. To uninstall, run `codex plugin remove experience-to-skill@devcodex-labs`. These commands install into Codex. Keep the source folder you registered. To try it, start a new Codex session where model access is available, select the skill from the plugin and send the [meeting example](#first-example). Check ChatGPT access separately.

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

Select your own skill for daily work. Before revising it, ask “List only the skills you have permission to check. Show versions, conditions and overlap. No changes yet.”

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

[Choose a schedule](#cadence) · [Turn findings into a proposed change](#iteration) · [Manage the task](#schedule-controls)

| Mode | Who supplies the material? | When to use it |
|---|---|---|
| Manual, read-only | You provide notes or specify accessible sources now | Try a review immediately or work without scheduling |
| Native reminder | You supply notes after the reminder | Build a habit with a simple first schedule |
| Unattended review | A background run uses only specified sources it can access with continuing permission | Limited experiment, only when all conditions are verified |

<a id="cadence"></a>

### Choose a time and scope

These examples request previews only. Use Shanghai time (Asia/Shanghai) for these examples or adjust the time zone, workdays and project to suit you.

- **End of day.** “Preview a daily 6 pm reminder to note one correction I made today. Reminder only. Don’t read records or create a task.”
- **Weekly review.** “Preview a Friday 6 pm review of authorized Project A records for the preceding seven days, ending just before 6 pm. Show new practices, corrections and gaps. Don’t save, change skills or schedule anything.”
- **Monthly summary.** “Preview a 9 am review on the first of each month. Use only the weekly reports I specify from the previous calendar month. Deduplicate events and flag overlapping skills or outdated rules. Advice only, no changes or scheduling.”

Using a window from 6 pm last Friday inclusive to 6 pm this Friday exclusive covers the weekend. If a correction arrives today for last Wednesday’s ticket, revisit the original date and preserve the earlier decision alongside the change. Only report no change when coverage is complete and events, evidence, decisions and progress are all unchanged.

### Option A · Start with a reminder and choose what to share

> Preview a Friday 6 pm Shanghai time reminder to answer three questions. What did I correct? What evidence told me to do so? Where would the rule fail? Remind me only, with no history access. Check for an existing reminder first. Show the next time, how I’ll be reminded and how to pause. Don’t create a task yet.

After checking the details, if reminders are supported, say “Create only the reminder we just reviewed. Read back its name, time zone, next occurrence and status.” When reminded, paste your three answers and ask “Use only these notes to draft one lesson with a counterexample and a test. Don’t save it.” If reminders are unavailable, use the same prompt manually.

### Option B · Preview unattended review (limited experiment)

> Preview a Friday 6 pm Shanghai time review of the specified Project A reports for the preceding seven days. Use only authorized material. Rank up to three candidates by value, each with a decision, evidence and exceptions. Check for overlap and suggest improvements to existing skills. Don’t save lessons or edit skills. I want alerts only for material changes. First check the background run identity, sources, permission expiry and revocation, notification and stop options. Show a draft report. Don’t create a task.

1. **Check the scope first.** Specify sources, time window, frequency, personal destination, allowed actions, expiry, revocation and exception notices. Check that the right task will run, permission will still be valid and revoking it will stop access. Verify that the background run can reach the sources and meet notification requirements from activation onward. Attachments in this chat may be unavailable in the background.
2. **Stop at preview if anything is unclear.** Unattended review, background writes, silence on unchanged results and delivery to your device are unproven in v1.0.0. When any prerequisite is unknown, don’t create, resume, invoke or edit a task to activate automatic review. Don’t write state. Use Option A or manual read-only review.
3. **Only if every check passes and you want activation**, say “Create only the automatic review we verified. Stop if there’s a task for the same purpose. Use the approved schedule, access and notifications. Propose candidates only. Don’t edit skills. Check the task ID, the personal destination it’s linked to, its status and next run.” Inspect any uncertain outcome before acting again. Permission to review grants no permission to save lessons or change skills.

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

Use the task name and verified ID to identify one target. Resolve duplicate names first.

- **Inspect** — “Show this task’s configuration and latest result without running it.”
- **Edit** — “Propose moving this reminder to Friday at 5 pm. Keep everything else unchanged. Show the difference first.” After an approved change, check the time zone and next run.
- **Pause or resume** — “Pause only this task. Check for a next run and any run already in progress.” Check active runs separately. Verify permission and every activation condition again before resuming.
- **Cancel** — “Explain what I’ll keep if I cancel this task and whether I can restore it. Don’t act yet.” After approval, cancel only that task and verify the schedule. Preserve lessons and skills.

<a id="faq"></a>

## 9. Common questions

**Can I use this without technical knowledge or a collection of lessons?** Yes. With web access to the plugin you can [start with an interview](#discover) without coding. Keep a draft if the evidence is thin. A regular chat is fine for a one-off summary.

**Will it read all my chats? Do I have to use it daily?** Installation doesn’t scan your account. You can supply one example whenever you like. Try a [reminder](#weekly) for regular reviews.

**How do I avoid keeping a bad rule?** Ask for facts, assumptions and evidence that would disprove it. If you requested an independent review, check who or which session actually reviewed it. Test before deciding to create a skill.

**Can it create a personal skill?** Start with a proposal. Delivery depends on the available tool, the personal destination, permissions and your approval. [Test in a new chat](#verify) to distinguish saving a skill from finding it and using it.

**What if I switch devices or update and can’t find it?** Check your account, workspace, version, switches and visible skills. The public plugin and personal assets are maintained separately. Verify isolation across upgrades and uninstalls for each setup. Inspect before recreating anything.

**Will I need a server or pay extra?** You don’t need your own server. The code uses the [MIT License](../LICENSE). Account access, usage limits and charges depend on the host.

**What’s been verified?** Controlled web examples demonstrated review drafts, use of a synthetic personal skill in a separate chat, and saving and reading back a draft in a private destination. Full import and upgrade paths need verification for each account. [See the v1.0.0 release scope](release-v1.0.0.md)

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
