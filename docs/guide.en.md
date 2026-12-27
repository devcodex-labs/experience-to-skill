# Experience to Skill | Turn one lesson into a method you can reuse

Describe what happened, what guided your decision, and when the same approach would fail. Start with an editable draft. Save it or make a personal skill if it will help you again.

[Activation and phrase finder](#intents) · [Home](../README.en.md)

## 1. Open a web chat and try one example

If your account has access to **experience-to-skill**, open it in ChatGPT on the web, select **Try in chat**, and check that the message box shows it. Or type `@experience-to-skill` in an ordinary chat and select it. If only an address appears, clear it and use the list again. If the plugin is missing, check your account access or use the fictional exercise in an ordinary chat and ask for a draft only.

Copy this first exercise. There’s no file to upload.

> The inventory meeting decided that Lin owns the stocktake checklist. Its deadline is undecided. Someone suggested holding training on Friday, but the suggestion was not approved. The meeting date was not recorded. Use only this note to capture how to distinguish decisions, suggestions, owners and dates still to confirm. Give me a confirmation draft only, with no saving, skill creation or sending.

Lin owns the checklist and its deadline is open. Training is a suggestion with no calendar date. If the draft guesses, quote the line and ask for a correction.

You can also try this fictional campaign review.

> Last time we counted new customers’ orders over seven days. This time we counted everyone’s orders over three days, and the total was higher. From this fictional note, can we say the campaign worked better? What should we check? Draft only. Don’t save, make a skill or send anything.

Align audiences, periods and order definitions. Check other explanations. Daily averages still leave the audience mismatch.

<a id="download"></a>

### Get v1.0.0 from GitHub

1. Open [GitHub Releases](https://github.com/devcodex-labs/experience-to-skill/releases) and choose `v1.0.0`. Under Assets, download `experience-to-skill-1.0.0.zip` and `experience-to-skill-1.0.0.zip.sha256`. GitHub's automatically generated Source code archives are for browsing the source.
2. Use an SHA-256 utility to calculate the ZIP checksum and compare it with the value in the `.sha256` file. In a terminal with `sha256sum`, put both files in the same directory and run `sha256sum -c experience-to-skill-1.0.0.zip.sha256`. Use the ZIP after the values match. The full MIT license travels with the ZIP and is also available as the `LICENSE` asset.
3. **Private import in ChatGPT.** In an ordinary ChatGPT chat, select the official **Plugin Creator** only if that entry supports import and your account is permitted to use it. Ask “I have a trusted ZIP with a verified checksum. First check whether you can import it as my own private plugin. Verify ownership, visibility and audience, and check for an existing plugin with the same name or purpose. Wait for me to upload it after those checks. If you can't verify them, stop at the explanation.” Upload after verifying the private target and checking existing plugins. Read back the actual ownership and audience. Once the plugin can be selected in ChatGPT on the web, use the read-only draft exercise above to check that it runs.

### Install in Codex CLI

Download and extract **Source code** for `v1.0.0`. Open the source root containing `.agents` and `plugin`. In a terminal with a Codex CLI that supports `codex plugin`, run these commands.

```sh
codex plugin marketplace add "$(pwd -P)"
codex plugin add experience-to-skill@devcodex-labs
codex plugin list --marketplace devcodex-labs
```

Check that `experience-to-skill` is listed. To uninstall, run `codex plugin remove experience-to-skill@devcodex-labs`. These commands install into Codex. Check ChatGPT access separately. Installation needs no model or server configuration.

## 2. Use your own material

Share only allowed excerpts. Remove unnecessary names, customer identifiers and credentials.

> During [task], I noticed [problem]. I used [evidence], tried [action] and saw [result or unknown]. Draft a checklist and exceptions from this alone. Ask only questions that could change the decision. Don’t save yet.

## 3. Choose where to stop

- **Draft only.** Say “Give me three steps with exceptions. Stop there.” To pause, say “Keep this as a draft in this chat.” Chat history follows your ChatGPT settings.
- **Save a lesson.** Say “Save only to this verified private location. Don’t create or change a skill. Read it back.” Check the location and content. Pending save still means draft. If history is unknown, ask to save only a draft pending verification and keep existing processing progress.
- **Reuse a skill.** Look for an existing personal skill first. Check the changes, who can see them, and how to verify and recover them. Approving, saving and creating are separate choices.

## 4. Create a personal skill after you check the proposal

Check for an existing match, who owns the plugin, who can see it, the project, role and source permissions. If you have no personal plugin, ask which first skill it would contain before approving creation. If an existing skill fits, consider changing just one exception. After agreeing on the proposal, say “Create the meeting skill only in that private plugin. Use my confirmed rules. Leave out the original notes and don’t share it. Read back the rules and show where to find it and what’s pending.”

Use the available creation path without writing a skill file. If it’s unavailable, keep the draft for a supported official entry. Check saving and read-back, discovery, and use separately. Report installation only after verifying it. After a timeout or version change, read back the target before retrying. To switch chats, take a summary of what’s done and pending, then recheck permissions and version.

## 5. Try two fresh examples in a new chat

Start an ordinary chat and select only your own meeting skill. Try the notes separately without pasting an old answer.

- **No meeting date** — “Someone suggested delivering the proposal Friday. The meeting date and owner are unknown. Draft only, no sending.” It should keep the suggestion and both unknowns.
- **Known meeting date** — “At the Monday, December 21, 2026 meeting, we decided that Xiao He will deliver the pilot report on Friday of the same week. Draft only, no sending.” It should identify Xiao He and give December 25, 2026, with the basis for that date.

In another chat, leave the skill unselected and ask “Check decisions, suggestions and deadlines” with new fictional notes. Only count an automatic match if you can verify that the skill ran. Then try “Format only. Skip the minutes review.” It should skip the review. If the skill guesses, quote the mistaken line, give the correct rule, and ask for a proposed fix. After approving the scope, retry the affected examples.

## 6. Reuse and review your work

Select your verified skill directly. For a review, say “Use only my notes. Show repeats, new evidence and gaps. Don’t save, change skills or schedule anything.” Leave unread history pending and review late material manually for the original period.

Controlled web scenarios verified review drafts, use of a synthetic child skill in a separate chat, and save and read-back of a draft pending verification in an isolated location. The full path from first acquisition to independent use still needs verification through the supported entry point.

Unattended review and background saving, automatic silence and related notification delivery are limited experiments. Preview scope, timing and reminders or review specified material manually. While the actual run identity, continuing authorization, revocation behavior or notification requirements remain unverified, keep to preview or manual review and leave activation and background writes off. After pausing an existing task, check for a run already in progress. Before resuming, recheck the original schedule and authorization. [See the release scope and verification conditions](release-v1.0.0.md)

<a id="intents"></a>

## 7. How to ask for the right action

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

**Did the intended plugin run?** A regular chat can also produce a complete answer. Try asking “Using only the existing activity for your last reply, which plugin and skill did you use? If you can’t verify that, say so. Don’t run anything again.” If two entries look alike, check the name and version on the plugin’s page. If **Settings** is available on the web, check the skill switch there. An enabled switch means the skill is available.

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

### Review past work or plan a weekly reminder

**Review now.** “Review only the authorized Project A records you can access for the last seven days. Tell me what’s available and what’s missing. Rank up to three lessons and check duplicates, counterexamples and existing skills. Draft only. Don’t create a skill.” Check the dates and sources. Missing history leaves the outcome open.

**A correction arrived today for last week.** “This corrects last Wednesday’s event. Check it against last week using the event date. Keep the earlier conclusion and note what was missing then. List only changes and open questions. Don’t rerun the task, save or notify anyone.”

For example, a ticket closed last week was reopened today. The ticket count stayed the same, but the evidence for closing it changed. Report no change only when the relevant records are complete, no events were added and the evidence, decisions and processing status are unchanged. A draft alone doesn’t prove a record was saved.

**Remind me to supply notes.** “Preview a reminder every Friday at 6 pm Shanghai time to write down my lessons. No history access. Don’t schedule it yet.” You provide the material after the reminder.

**Preview an automatic review.** “Preview a weekly review of the authorized reports for this project, Fridays at 6 pm Shanghai time. Suggest lessons only. Don’t change skills. I’d like notices only about meaningful changes. Show available sources, permissions, how to stop and what you can’t guarantee. Don’t schedule it yet.” While the experimental conditions are unverified, stick to preview or manual review. If the report is available, check sending and delivery separately.

### Look up a request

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
