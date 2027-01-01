# Experience to Skill

**Experience to Skill is an open-source ChatGPT plugin that turns the judgment you use at work into personal skills you can use again.**

A colleague suggests training on Friday. AI records it as confirmed. You fix the sentence. Will you have to catch the same mistake in the next set of minutes?

Give the plugin that correction. It helps you identify what counts as evidence. **Record a decision only when it was approved. Leave unsupported dates and owners open.** Turn that method into a personal “Minutes review” skill and use fresh examples to see what it still misses.

<a id="contents"></a>

**Contents**

[Get started](#start) · [Check for updates and upgrade](#upgrade) · **[Copy the prompt](#quick-start)** · [Schedule reviews and improve skills](#review-cycle) · [Permissions](docs/guide.en.md#permissions) · [Full guide](docs/guide.en.md) · [中文](README.md)

[What is a skill?](#skills) · [Why use it?](#why) · [Examples](#examples) · [How it works](#workflow) · [Roles](#roles) · [How to ask](#intents) · [Past work](#discover) · [Capabilities and limits](#support) · [Privacy](#privacy) · [FAQ](#faq)

<a id="start"></a>

## Get started

Open a new regular [ChatGPT](https://chatgpt.com/) chat, type `@` and select `experience-to-skill`. If you already have it, start using it or [check for updates](#upgrade). If it’s missing, check your account, workspace and whether the plugin is enabled before importing again. For a first install, follow [private import on the web](docs/guide.en.md#chatgpt-import).

[Latest stable release](https://github.com/devcodex-labs/experience-to-skill/releases/latest) · [Choose a ZIP](docs/guide.en.md#download) · [Check the full workflow](docs/guide.en.md#manual-check) · [Codex CLI installation](docs/guide.en.md#codex-install)

**v1.2.6 is under review. The public download remains v1.2.5.** Check whether a new name distinguishes nearby tasks with descriptions hidden. Existing skill names stay unchanged. [Example](docs/release-v1.2.6.md) · [Verification](tests/release-v1.2.6.md)

This page describes **v1.2.5**. Check your installed version. The release page identifies the public download. [See the v1.2.5 acceptance status](tests/release-v1.2.5.md).

**Is this lesson useful?** Try changing one condition. If you confirm that a draft should also include translations, the copy should still be a draft. Asking about publication does not authorize it. [See the v1.2.5 example and status](docs/release-v1.2.5.md)

<a id="quick-start"></a>

## Copy this prompt to see which skills your work could become

**Select the plugin and send the full prompt. The first reply is an inventory.** Confirm your choices to save the selected items and schedule daily reviews. This also authorizes future private saves, new skills and updates. For suggestions only, replace the paragraph starting “I authorize” with “Keep daily reviews read-only. Suggest changes without saving lessons or creating or editing skills.”

```text
Use Experience to Skill to review my work now.
You may review what I provide and all accessible ChatGPT work chats with no date limit. Exclude personal matters, sensitive information and credentials.

First list every candidate skill you find. Group them by value and explain what each helps with and why.
Check standalone skills and skills in plugins. Separate selectable actions from information only. Give each item's status and suggested action.
Show counts and IDs for all selectable items and for recommendations, then let me choose. Exclude covered, grouped, removed, inactive and unverified items from both choices.
After I confirm, save only the selected lessons privately. Create or improve the selected personal skills as needed and tell me how to use them.

After I confirm, create a daily task at 23:00 local time to review new work chats, corrections and gaps in the same scope until I pause or cancel it.
I authorize this task for that period to work only in my confirmed private skill library. Automatically save supported new lessons privately, automatically create skills for distinct unmet needs and automatically update existing skills when corrections or additions are justified, without per-item approval. Prefer reuse. Leave unselected items alone. Do not delete or share. Hold only items with unclear evidence, missing permission or a decision for me. Read back each change.
Notify me only of new findings, material corrections, decisions I need to make or new problems. Read back the task and tell me whether the task is active, what it can do automatically and when it will run next. Check for an existing review first. Do not duplicate it or change prior permissions without approval.
```

### Choose the practices you want to keep

This fictional first reply identifies eight possibilities. Earlier conversations are only partly accessible.

**Choose from four actions (01–04), including two recommendations (01 and 02).**

| ID | Skill | How it helps | Suggested action and reason |
|---|---|---|---|
| 01 | Minutes review | Separate proposals from decisions | Recommended new skill. Proposals repeatedly became firm decisions. |
| 02 | Delivery check | Detect missing export rows | Recommended update to “Delivery check”. Compare row counts after checking fields. |
| 03 | Project handoff | Flag open decisions | Create. Several handoffs required a second check. |
| 04 | Weekly summary | Separate progress, risks and requests | Create. The same sorting recurs each week. |

**Four items for information only (05–08). Both choices exclude them.**

| ID | Finding | Status and next step |
|---|---|---|
| 05 | Invoice duplicates | Already covered. Use the standalone “Invoice duplicates” skill. |
| 06 | Quote review | Needs evidence. One temporary discount cannot establish a rule. |
| 07 | Shift checks | Confirmed removed. Restoring or recreating it requires a separate decision. |
| 08 | Export row count | Grouped under 02. Both cases detect missing rows, so propose one change. |

In this example, selected items go into your private “Work methods” plugin. After confirmation, the daily 23:00 local review can save lessons and create or improve skills there until you pause, cancel or withdraw permission. Check the actual library, proposed changes and continuing permission before choosing.

Reply **“Accept all”** (01–04), **“Recommended only”** (01 and 02) or **“Confirm 01 and 03.”** “Show me the change to 02” and “Skip for now” leave everything unchanged. Check the destination, proposed changes and schedule before you choose. To get the skills without a schedule, add “Don’t set up daily reviews.”

**What if an old skill is missing?** The plugin list alone cannot establish the status of a standalone skill. Without evidence of removal, its status stays unverified and no duplicate is created.

**What should I get?** For 01 and 03, look for where the two lessons were saved, which skills are ready and whether daily reviews are active. Open the link or look up “Minutes review.” Next time, ask “Check these minutes. What have we decided?” A saved note alone cannot confirm skill creation.

**Do I need to remember every skill name?** You can ask naturally. To give your own methods priority, add “First check my work experience library for a relevant method. If you find a match, read it before answering. Otherwise, answer directly.” To use a specific skill, select its personal plugin with `@` and name the skill. [Check what ran](docs/guide.en.md#intents)

**Will I need to approve edits tomorrow?** Once you confirm the full request above, routine changes within scope can proceed. An update saying “example added” needs no reply. Conflicting rules may still need your decision. Native access and approval requirements still apply. [Change a read-only task](#review-cycle)

**How far back does it go?** Last year’s corrections count too. Larger reviews can proceed in batches. Check what was covered and what’s missing. A partial search can’t establish full coverage. [Already reviewed just the last few days?](docs/guide.en.md#resume-history)

For a single case, say “Use only this conversation. Extract a lesson without searching history, saving anything or scheduling a task.” [See the full example](docs/guide.en.md#first-review)

<a id="support"></a>

## What can run automatically?

| What you want | What to expect |
|---|---|
| Extract a lesson | Get a usable method, evidence and an exception now. A discussion alone does not change your personal assets. |
| Create or update a personal skill | Check the target, change and permissions. Apply an authorized change where supported and verify the result. |
| Detect duplicates and reuse skills | Compare accessible skills and processing records. Flag gaps for review. |
| Run daily reviews | Create or reuse a native task when the source and access can be verified for scheduled runs. Check status and next run, then check actual coverage after the first run. |
| Let a task write a new example on its own | One independent scheduled run wrote a counterexample from fictional evidence, appended it to a designated private test skill, read it back and checked three cases. |
| Keep collecting, saving or editing unattended | Limited experiments. Each run needs verifiable access, permission, revocation checks and relevant processing history. A one-time grant ends after that use. |
| Stay quiet when nothing changes or deliver alerts to a device | Limited experiments. A visible report cannot prove device delivery. |

Installation does not scan your chats, create tasks or edit personal skills. [See the verified scope and limits](docs/release-v1.2.5.md)

<a id="upgrade"></a>

## Check for updates and upgrade

**Already installed?** Open the original plugin’s page in ChatGPT. Compare **Version** under **Information** with the [latest stable release on GitHub](https://github.com/devcodex-labs/experience-to-skill/releases/latest). For example, `1.2.5` and `v1.2.5` match. You can skip the upgrade.

**Want ChatGPT to check and upgrade for you?** In a new regular chat, type `@`, select the official **Plugin Creator** and send the whole block below. For a check only, send “Compare my installed experience-to-skill version with the latest stable release from devcodex-labs/experience-to-skill on GitHub. Show both versions and sources. Change nothing.”

```text
Compare my installed experience-to-skill plugin in ChatGPT with the latest stable release at
https://github.com/devcodex-labs/experience-to-skill/releases/latest
Report both versions. If mine matches or is newer, stop there. Never reinstall or downgrade.
I authorize one in-place upgrade only if my version is older and you can uniquely identify the private, non-test plugin I own.
Use the plugin ZIP from that release. Verify it against the matching .zip.sha256 file first. If you can’t download them, tell me which two files to attach.
Preserve the plugin’s identity, settings and private access. Never create, delete or share a plugin. Leave my personal library, skills, tasks and permissions untouched.
Stop and explain if the version, permissions or checksum can’t be verified, custom changes would be lost, or the original plugin changes before you write.
Read back the original plugin’s version and updated files. Report the before and after versions and key changes. If the outcome is unclear, check without retrying.
```

You don’t need to repeat your first review. Select `experience-to-skill` in a **new regular chat** after upgrading. An older chat may still use earlier rules. [Verify the upgrade, attach the files or resolve a problem](docs/guide.en.md#upgrade)

<a id="review-cycle"></a>

## Scheduled reviews and skill updates

After you confirm your selection, the [starter prompt](#quick-start) requests daily reviews at 23:00 local time. You can change the time. **Once the task is active, you don’t need to repeat the prompt.** Each review checks new work, corrections and gaps left by earlier reviews. It skips verified work that hasn’t changed. Reviews continue until you pause or cancel the task. An earlier permission expiry stops the affected work.

**Is it active?** Check the name, status, time zone and next run. Inspect the saved instructions for automatic private saves, new skills and updates. If every edit still needs approval, automatic maintenance is not configured. Check actual changes after the first run. Pause it in Scheduled or say “Pause my daily review. Keep my skills.”

**Will it see tomorrow’s work?** Scheduled runs may have less access. If necessary, choose an accessible [corrections log](docs/guide.en.md#weekly-log). If quiet runs cannot be guaranteed, decide whether to accept regular task notifications. Today's review and authorized saves can continue. Choose a [reminder](docs/guide.en.md#weekly) only if that's what you want.

### How do I keep an existing skill useful?

**Already have a read-only task?** Upgrading preserves existing permissions. To change that task, select it and send this request.

> Update only this daily review. Keep the sources, timing, term and notifications. For the existing term I authorize automatic private saves, new skills and minimal updates in my confirmed private library without per-item approval. Never delete or share. Hold only affected items on conflict or missing permission. Check each write. Read back the settings. Do not create or run another task.

| What the review finds | What to do |
|---|---|
| A proposal has since been approved | Revise the conclusion about this event. Keep the original evidence. The rule still works. |
| Two records disagree on the meeting date | Keep “this Friday” until the meeting date is confirmed. Leave a rule that already covers this case alone. |
| AI repeatedly reads “proposed for approval” as “approved” | Check which rule ran. For an authorized, verified gap, add an example and test both a proposal and an approval. |
| A reusable contract review method emerges | Check existing skills. If it fills a distinct gap and permission covers it, create and verify a new skill in the same private library. |

<a id="auto-improve"></a>

### When will a skill change?

For suggestions only or changes outside the grant, compare how “Minutes review” would classify a purchase proposed for approval. If the old rule reports an approval, consider the correction to “pending approval” before choosing.

- **Save this improvement.** The new rule stays in the skill for future use. Other changes need separate permission.
- **Keep the current skill.** Leave it unchanged. Active independent reviews continue.
- **Set up automatic improvements.** See what you can automate. Opening setup leaves the skill and task untouched.

To explore setup yourself, send this request.

> Help me set up automatic improvements for my personal skills. Use an actual skill to show what needs approval each time, when you can add examples and when you can apply changes I approved in advance. Explain the scope and expiry. Wait for my approval before enabling anything.

[Compare permissions with examples](docs/guide.en.md#permissions). Long-term unattended editing remains a limited experiment.

### Can I allow one new example?

Yes, within a specific grant. In a test, the rule required proof of a credit, yet a draft treated “refund approved, still processing” as money received. The task wrote a counterexample from the correction. The updated skill withheld confirmation for a pending refund, confirmed a matched credit and still recognized a rejected request.

**Scheduling, saving lessons and editing a skill are separate choices.** [Check the permissions](docs/guide.en.md#permissions) and select “Append counterexamples only” for one run. This covers new examples under an existing correct rule. Ask for a proposed revision if the rule itself is wrong. If authority or withdrawal cannot be verified, protected access and edits stop.

[Copy a one-time grant](docs/guide.en.md#one-example) · [Set up weekly suggestions](docs/guide.en.md#weekly-log) · [Inspect changes or withdraw](docs/guide.en.md#withdraw)

[Daily, weekly and monthly setup](docs/guide.en.md#weekly) · [Worked revision](docs/guide.en.md#iteration) · [Pause or cancel](docs/guide.en.md#schedule-controls)

[↑ Back to contents](#contents)

<a id="why"></a>

## Why keep a lesson?

You change “Friday training confirmed” back to “Someone proposed Friday training.” The minutes are accurate now. Next week, with different notes, AI might make the same mistake. **What’s worth keeping is the reason you made that correction.**

| What keeps happening | What you can keep | How it helps next time |
|---|---|---|
| You correct the same mistake | A decision rule and a counterexample | Ask AI to check its next draft against the rule |
| You solved a similar problem but can’t recall how | Steps, evidence and conditions from accessible records | Decide which steps still apply |
| Two similar methods lead to opposite conclusions | When each applies and what’s still unclear | Resolve gaps before revising a method or adding a duplicate |

<a id="skills"></a>

## What’s a skill? Can’t I just ask ChatGPT?

**A skill is a method you can ask AI to follow again.** A minutes review skill might specify what counts as a decision, how to check a date and what to ask when something is missing. A personal plugin can hold several skills.

| What you want | Where to start |
|---|---|
| Summarize a document once | Give an instruction in a regular chat. That’s a prompt. |
| Keep preferences such as “lead with the conclusion” | Check ChatGPT’s memory settings. |
| Organize related conversations, files and instructions | Use a ChatGPT project. |
| Apply the same criteria repeatedly, including exceptions | Use Experience to Skill to work out the method, then decide whether to make it a personal skill. |

For a one-off task, just ask. While you’re figuring out a method, keep an editable draft. Consider a skill when you can test the rule on another case.

<a id="examples"></a>

## Does the method work on a different case?

These three fictional examples show what to look for in your own results.

### Meeting minutes · Use a correction twice

**First, give the plugin some evidence.** Select it and send this example.

> The inventory meeting assigned Lin the checklist. Its deadline is open. Someone suggested Friday training, but it wasn’t approved. There’s no meeting date. AI previously treated a proposal as a decision. Use only these notes to draft a method for checking minutes. Give a counterexample. Don’t save, create a skill or send anything.

**Check the draft.** Here’s a checklist you might keep for future meetings.

1. Look for evidence of approval. Keep proposals under discussion as suggestions.
2. Check each owner separately. Lin owns the checklist. That tells us nothing about who owns training.
3. Keep “Friday” as written if there’s no date to anchor it to. Leave the checklist deadline open.

**Try a different case.** Copy the checklist to try it out. If you’ve [created and tested a personal skill](docs/guide.en.md#personal-skill), select “Minutes review” next time and try this request.

> Check these minutes for decisions, proposals, owners and deadlines. Friday training was approved. The owner is still open. Wang will prepare this month’s reports. No meeting date was recorded.

| Item | Status | Owner | Timing |
|---|---|---|---|
| Training | Approved | To confirm | “Friday” as written, calendar date unknown |
| Prepare monthly reports | Assigned | Wang | No deadline given |

The new evidence changes the decision about training. If the answer still calls it a proposal, check which skill ran and whether it saw the new evidence before changing the rule.

### Engineering · Catch a costly shortcut

Reusing a component once saved four days, but the team discovered a throughput problem just before launch. Keep a checklist that tests required features and minimum performance before comparing delivery time and maintenance cost. If the next component falls 30% short of the minimum, flag that gap even if it ships sooner. If it meets the requirements but upkeep is unknown, ask for an estimate.

### Customer support · Avoid a false promise

A draft once turned a submitted request into a completed refund. Check the request, approval and payment separately. With approval but no payment result, say “Your refund was approved. We’re checking whether the funds arrived.” If the payment record shows failure, explain what failed and refer it to the person handling the case.

[↑ Back to contents](#contents)

<a id="workflow"></a>

## How does it work?

```mermaid
flowchart TD
    A["Your example or authorized records"] --> B["Find a useful decision, its evidence and exceptions"]
    B --> C["Check for overlap, conflicts and gaps"]
    C --> D["List all candidates, benefits and reasons"]
    D -->|Inspect or defer| I["Keep the list without writing"]
    D -->|Choose and confirm| E["Act within the confirmed scope"]
    E --> F["Save the lesson or update the skill and verify it"]
    E --> G["Activate the authorized review"]
    F --> H["Apply it to new work"]
    H -->|An exception| B
    G -->|New evidence and corrections| J["Check overlap, evidence and permissions"]
    J -->|Material change in scope| F
    J -->|Conflict| K["Ask only for the decision needed"]
```

Review checks three kinds of overlap. Have you recorded this event before? Have you captured the same lesson? Does a skill already do this job? Preserve corrections to old events. Leave duplicate checks open when history is incomplete. Ask what evidence would overturn a conclusion before you adopt it.

<a id="roles"></a>

## Where could I use this?

| Work | Possible skill | What to check next time |
|---|---|---|
| Engineering | Component selection | Do time savings hide a performance gap? |
| Product | Requirements review | Can positive interviews support a claim about higher purchase rates? |
| QA | Export diagnosis | Were rows missing in the response or only in the exported file? |
| Design | Status messages | Did the interface announce success after losing the connection? |
| Marketing | Campaign review | Are audiences and observation periods comparable? |
| Sales and support | Refund replies | What payment evidence is still missing after approval? |
| Administration and project management | Meeting minutes | What was approved and what’s still open? |
| HR | Training after a transfer | Which courses are mandatory and which exemptions need approval? |
| Finance and data | Reconciliation | Which fees explain the discrepancy and what remains unexplained? |

<a id="intents"></a>

## How do I ask for the right action?

**Select `experience-to-skill` to capture or review a lesson. For everyday work, select the personal skill that holds your rule.** For example, select your meeting notes skill and ask “Which stories can we schedule?” A formatting request alone should leave experience capture off.

Plugin and skill descriptions are in English. You can ask in English or Chinese. ChatGPT may match a skill automatically, but a correct answer alone does not prove it did. For important decisions, select the skill and [check the activity record](docs/guide.en.md#first-example). “Just discuss this, don’t record it” should leave the lesson unsaved.

| Goal | What to say |
|---|---|
| Discover a lesson | Which correction from this chat alone is most useful? |
| Extract a method | Give me a one-sentence rule, its evidence and a counterexample. |
| Save or improve a skill | Add the exception we approved to my Minutes review skill. Change just that part and show me the saved result. |
| Review now | Review the log I supplied this week without scheduling anything. |
| Schedule a review | Set up a daily review as in the [starter prompt](#quick-start). Check for an equivalent task first so I only have one. |
| Manage or restore | Show what changed in the last version without restoring it. |

You can also type `ets discover` in chat followed by material you’re allowed to analyze. [Browse all 34 request types](docs/guide.en.md#phrases)

[↑ Back to contents](#contents)

<a id="discover"></a>

## Can I learn from older conversations?

Yes. The [starter prompt](#quick-start) covers all accessible work history. You can narrow the scope to a project or a time period if you prefer.

> Use only the last seven days of work records you can access and I authorize for Project A. Identify the most useful decision to reuse, its evidence and an exception. Tell me what you could actually check.

[Start with history, one example or an interview](docs/guide.en.md#discover). If you have already given specific permission, work can proceed. For a trial, say “Preview only. Don’t save anything or create a task.”

<a id="privacy"></a>

## Where do my lessons go? Who can see them?

Drafts stay in the chat under your ChatGPT settings. Before saving, verify the destination, owner and audience. DevCodeX maintains the public plugin. That role gives it no access to your personal materials. Installation doesn’t scan your chat history.

Use your own skill for daily work. When an exception comes up, check the proposed change and its impact before authorizing it. [Manage skills, disable them, revoke access or review deletion](docs/guide.en.md#manage)

<a id="faq"></a>

## Questions and resources

**Do I need a server or a subscription?** The project is open source under the [MIT License](LICENSE). You don’t need to host a server to follow this guide. ChatGPT and Codex access, usage limits and possible charges depend on the platform and your account.

**What happens if I switch devices, [upgrade](#upgrade) or uninstall?** Check the account, workspace, version and skills you can actually see. The public plugin and personal assets are maintained separately. Verify availability and isolation for your setup. Manage deletion of personal records separately.

[Full guide and FAQ](docs/guide.en.md#faq) · [Download the stable release](https://github.com/devcodex-labs/experience-to-skill/releases/latest) · [Verified scope and limits](docs/release-v1.2.5.md) · [中文指南](docs/guide.zh-CN.md)

[↑ Back to contents](#contents)
