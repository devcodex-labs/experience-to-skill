# Experience to Skill | Turn one lesson into a method you can reuse

Describe what happened, what guided your decision, and when the same approach would fail. Start with an editable draft. Save it or make a personal skill if it will help you again.

[Choose a route](#start) · [Activation and phrase finder](#intents) · [Weekly reviews](#weekly) · [Home](../README.en.md)

<a id="start"></a>

## 1. Open a web chat and try one example

- **Use ChatGPT on the web.** Open an ordinary chat at [ChatGPT](https://chatgpt.com/). Type `@`, then `experience-to-skill`, and select the plugin from the list. If you already have the trusted plugin page open, you can also use **Try in chat**. Check that the message box shows the selected plugin. If you see only a pasted address, clear it and select from the list. If names match, check the listing and version and skip test entries. Use an existing working installation.
- **Can’t find it?** See [official private import](#chatgpt-import), or try the fictional example in an ordinary chat. The exercise requires no installation or upload.
- **Already use Codex CLI?** Go to [Codex installation](#codex-install). You can skip the terminal if you’re using ChatGPT on the web.

<a id="first-example"></a>

### Try the same meeting notes three ways

**1. Select the plugin.** Choose it from the list and copy the exercise. Ask for a draft first.

> The inventory meeting decided that Lin owns the stocktake checklist. Its deadline is undecided. Someone suggested holding training on Friday, but the suggestion was not approved. The meeting date was not recorded. Use only this note to capture how to distinguish decisions, suggestions, owners and dates still to confirm. Give me a confirmation draft only, with no saving, skill creation or sending.

Lin owns the checklist and its deadline is open. Training is still a suggestion. Keep “Friday” as written. Next, try “Turn that into a three-step checklist with one easy mistake to watch for. Keep it as a draft.” If the reply guesses, quote the line and ask for a correction. You can copy the draft. If you want to select these steps again later, confirm them before [creating a personal skill](#personal-skill).

**2. Try automatic matching.** Start a fresh ordinary chat, leave the plugin unselected, and send the same exercise. Matching depends on the chat. A correct answer still needs activity evidence to establish that the plugin ran. Ask “Using only the existing activity for your last reply, which plugin and skill did you use? If you can’t verify that, say so. Don’t run anything again.” With no evidence, mark it unverified. If you have access, select the plugin and retry the draft.

**3. Try a request that should leave review off.** In another chat, copy the notes through “The meeting date was not recorded,” leaving out the exercise instructions. Add “Format these notes as bullet points and keep the meaning. Skip minutes checking and experience review. Don’t save, create a skill or send anything.” Expect formatting only. If activity is available, check whether a review ran. If you previously asked for a save or change, check the actual outcome read-only before retrying anything.

You can also try this fictional campaign review.

> Last time we counted new customers’ orders over seven days. This time we counted everyone’s orders over three days, and the total was higher. From this fictional note, can we say the campaign worked better? What should we check? Draft only. Don’t save, make a skill or send anything.

Align audiences, periods and order definitions. Check other explanations. Daily averages still leave the audience mismatch.

<a id="download"></a>

### Get v1.0.0 from GitHub

Open [v1.0.0](https://github.com/devcodex-labs/experience-to-skill/releases/tag/v1.0.0) in [GitHub Releases](https://github.com/devcodex-labs/experience-to-skill/releases) and expand **Assets**, or use the links below.

| What you want to do | Which file to download |
|---|---|
| Import privately through a supported ChatGPT entry | [experience-to-skill-1.0.0.zip](https://github.com/devcodex-labs/experience-to-skill/releases/download/v1.0.0/experience-to-skill-1.0.0.zip). Keep the ZIP intact for upload. |
| Check the ChatGPT ZIP | [experience-to-skill-1.0.0.zip.sha256](https://github.com/devcodex-labs/experience-to-skill/releases/download/v1.0.0/experience-to-skill-1.0.0.zip.sha256). It contains the checksum and filename for comparison. |
| Install in Codex CLI | [Source code (zip)](https://github.com/devcodex-labs/experience-to-skill/archive/refs/tags/v1.0.0.zip). Extract it and install from the source root. |

**Check the ZIP without a terminal.** Open GitHub’s `.sha256` file in a text editor. Attach only the public named ZIP to a trusted chat that can compute checksums from files. Ask the following.

> Compute the SHA-256 of the actual bytes in this ZIP attachment and give me all 64 hexadecimal characters. Don’t extract, interpret or execute its contents, or create anything. If you can’t access the attachment or compute the checksum, say you couldn’t verify it.

Compare every character with GitHub’s full published value. Wait if you get no result, an echo of the expected value or any mismatch. If you use a terminal, put the named ZIP and checksum file in the same directory. On Linux with `sha256sum`, run `sha256sum -c experience-to-skill-1.0.0.zip.sha256`. On macOS with `shasum`, run `shasum -a 256 -c experience-to-skill-1.0.0.zip.sha256`. The full MIT license comes with the ZIP and as a separate [LICENSE](https://github.com/devcodex-labs/experience-to-skill/releases/download/v1.0.0/LICENSE) download.

<a id="chatgpt-import"></a>

### Import privately if the plugin is missing in ChatGPT

1. **Check the entry point.** In an ordinary chat at [ChatGPT](https://chatgpt.com/), type `@` and search for **Plugin Creator**. Select the official entry if you can verify it. If it’s missing, unverified or unavailable to your account, stop at the [read-only exercise](#first-example). A GitHub download doesn’t grant ChatGPT access.
2. **Check before uploading.** Ask the selected Plugin Creator “Only check whether this entry can import a plugin as my own private plugin. Check ownership, visibility, audience and any existing plugin with the same name or purpose. Don’t create, update or upload anything. Stop if you can’t verify it.” If an existing plugin fits, check its version and use it.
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

The first list can show `experience-to-skill` as `not installed`. After installing, look for `installed, enabled` and version `1.0.0`. If that version is already installed and enabled, skip reinstalling. To uninstall, run `codex plugin remove experience-to-skill@devcodex-labs`. These commands install into Codex. Check ChatGPT access separately.

## 2. Use your own material

Share only allowed excerpts. Remove unnecessary names, customer identifiers and credentials.

> During [task], I noticed [problem]. I used [evidence], tried [action] and saw [result or unknown]. Draft a checklist and exceptions from this alone. Ask only questions that could change the decision. Don’t save yet.

## 3. Choose where to stop

- **Draft only.** Say “Give me three steps with exceptions. Stop there.” To pause, say “Keep this as a draft in this chat.” Chat history follows your ChatGPT settings.
- **Save a lesson.** Say “Save only to this verified private location. Don’t create or change a skill. Read it back.” Check the location and content. Pending save still means draft. If history is unknown, ask to save only a draft pending verification and keep existing processing progress.
- **Reuse a skill.** Look for an existing personal skill first. Check the changes, who can see them, and how to verify and recover them. Approving, saving and creating are separate choices.

<a id="personal-skill"></a>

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

### Review past work or plan a weekly reminder

**Set up a weekly review**

For a manual review, supply the material and review it now. A native reminder prompts you to add material later and is a good starting point. Unattended review is a limited experiment that requires verified permissions and run evidence. It can produce a weekly draft. Creating or updating a personal skill takes separate approval.

**Review now.** “Review only the authorized Project A records you can access for the last seven days. Tell me what’s available and what’s missing. Rank up to three lessons and check duplicates, counterexamples and existing skills. Draft only. Don’t create a skill.” Check the dates and sources. Missing history leaves the outcome open.

**A correction arrived today for last week.** “This corrects last Wednesday’s event. Check it against last week using the event date. Keep the earlier conclusion and note what was missing then. List only changes and open questions. Don’t rerun the task, save or notify anyone.”

For example, a ticket closed last week was reopened today. The ticket count stayed the same, but the evidence for closing it changed. Report no change only when the relevant records are complete, no events were added and the evidence, decisions and processing status are unchanged. A draft alone doesn’t prove a record was saved.

**1. Preview your route.** Copy either prompt. Both request a preview only.

> **Remind me to supply notes.** Preview a reminder every Friday at 6 pm Shanghai time to write down my lessons. No history access. Don’t schedule it yet. Tell me when the next reminder would occur, where it would appear and how to pause it.

> **Preview a background review.** Preview a Friday review at 6 pm Shanghai time. Use only this project’s weekly reports that I explicitly authorize, from Monday at midnight to Friday at 6 pm Shanghai time. Show the actual run identity, reachable sources, permission expiry and how to revoke access. Draft a weekly report with reusable judgments, evidence, duplicates and gaps. Don’t save anything or create or edit skills. I’d like notices only for meaningful changes. Tell me if you can meet that requirement. Don’t create a task yet.

**2. Verify the conditions before creating anything.** Check the sources and review window, time and zone, run identity, permission expiry and revocation, report contents, duplicate checks, notification requirements and the restriction on changing skills. A reminder carries no permission to read sources. You add the material after it arrives. Check for an existing task first. After verifying all applicable conditions, say “Create only the task we just checked, with the agreed schedule, permissions and output. Leave other tasks, skills and settings alone. Read back the configuration and the next scheduled time.” If safe activation cannot be verified, leave the task uncreated. If the background route is unavailable, use a native reminder and manual review. If reminders are unavailable too, review manually.

**3. Check the next run and the actual first result.** Say “Read only the next scheduled time and the first actual run of this task. Tell me what material it reached and missed, what was new or repeated, whether anything was saved, and whether a notice was sent and delivered. Don’t run it or replay it.” Opening the report manually cannot replace an actual scheduled run. Zero additions do not establish silence on your device. Leave coverage gaps open before drawing conclusions about the week.

**4. Check work in progress after pausing.** Say “Pause only this verified weekly review. Read back whether there’s a next run or one already in progress. Tell me what has already happened. Don’t rerun or recreate it.” Check an in-flight run separately from future runs. Recheck permissions and the schedule before resuming.

**Example weekly report** (fictional). “I could read reports A and B. Report C was unavailable. A and B describe the same meeting, so it was counted once. B adds that training was approved. Its owner is still open. Next time, look for an explicit approval before marking training as decided. This is a draft. No lesson was saved or skill changed. Notification delivery is unverified.”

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
