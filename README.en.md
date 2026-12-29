# Experience to Skill

**Experience to Skill is an open-source ChatGPT plugin that turns the judgment you use at work into personal skills you can use again.**

A colleague suggests training on Friday. AI records it as confirmed. You fix the sentence. Will you have to catch the same mistake in the next set of minutes?

Give the plugin that correction. It helps you identify what counts as evidence. **Record a decision only when it was approved. Leave unsupported dates and owners open.** Turn that method into a personal “Minutes review” skill and use fresh examples to see what it still misses.

<a id="contents"></a>

**Contents**

[Get started](#start) · **[Copy the prompt](#quick-start)** · [Schedule reviews and improve skills](#review-cycle) · [Permissions](docs/guide.en.md#permissions) · [Full guide](docs/guide.en.md) · [中文](README.md)

[What is a skill?](#skills) · [Why use it?](#why) · [Examples](#examples) · [How it works](#workflow) · [Roles](#roles) · [How to ask](#intents) · [Past work](#discover) · [Capabilities and limits](#support) · [Privacy](#privacy) · [FAQ](#faq)

<a id="start"></a>

## Get started

In a regular [ChatGPT](https://chatgpt.com/) chat, type `@` and select `experience-to-skill` from the list. If you can select it, go straight to the prompt. If it is missing, check [private import on the web](docs/guide.en.md#chatgpt-import). For Codex CLI, follow the [source installation steps](docs/guide.en.md#codex-install).

[Download v1.1.2](https://github.com/devcodex-labs/experience-to-skill/releases/tag/v1.1.2) · [Latest stable release](https://github.com/devcodex-labs/experience-to-skill/releases/latest) · [Which ZIP do I need?](docs/guide.en.md#download)

<a id="quick-start"></a>

## Capture a lesson and preview daily reviews with one prompt

**Copy the whole block. There are no blanks to fill in.** Add a de-identified correction or let ChatGPT ask you for one. You can change the time. Sending this starts a conversation. Saving and scheduling still need your approval.

```text
Use Experience to Skill to find a lesson worth keeping from my work
and preview a daily review.

Use only records I supply or explicitly authorize. If none, ask what I corrected
recently and why. Prioritize decisions I often correct or where a mistake is costly.
Suggest at most one lesson with evidence, steps and a counterexample.
Distinguish duplicates, corrected facts and rule defects. Flag gaps as unresolved.

Skip a new skill if ChatGPT alone or an existing skill already handles the job.
Skip the lesson if nothing is worth keeping. Before proposing a new skill or an edit,
say what I could stop correcting. Only add what an existing skill lacks.
When drafting a skill, write its description entirely in English. Say when it
applies and when it doesn't. Put an example in my own words in the body.

Review new records and corrections daily at 23:00 Asia/Shanghai for 30 days.
Suggestions only. Notify me only of new findings, decisions I need to make
or new exceptions. Keep other runs quiet. Leave it off if this is unavailable.

Show sources, private saves, skill creation or edits and scheduling together
for separate approval. Draft only until I confirm. Then act as approved,
avoid duplicates and verify the result. If active, show the next run and how to pause.
```

**What makes a skill worth keeping?** ChatGPT can turn meeting notes into a list on its own. Your editorial team might only schedule a story once the chair marks it “final,” even after a unanimous vote. If you keep reminding ChatGPT of that rule every week, add it to your meeting notes skill. When the chair marks a story final, only that story’s status changes.

You can accept just one part, for example, “I agree with the rule. Give me a checklist only. Don’t save or schedule anything.” Check which source a scheduled task can read. Specify what may change before allowing skill edits. [See the conversation and first review](docs/guide.en.md#first-review).

<details>
<summary>Advanced option · Review past work and plan automatic examples</summary>

Use this prompt instead of the short one if you have records ready. The initial 90-day window is a suggestion. Choose the specific source and access you want to allow. You can keep the rest of your chats private.

```text
Use Experience to Skill to review past work and plan ongoing improvements
to my personal skills. Propose an initial 90-day review. Use only sources
I name and authorize that you can read. Exclude personal details and credentials.
Ask if the source is unclear. Do not search other chats. Explain coverage and gaps.

Find recurring mistakes I corrected and methods supported by evidence.
Recommend up to three useful lessons. Skip those with insufficient evidence.
Distinguish personal preferences, project conventions and general methods.
Keep one-off exceptions local to the case.
Check for duplicate events, practices and skills. Mark uncertain history.
Separate corrected facts from rule defects. If coverage has gaps, keep the last
verified progress point. Report those gaps and leave the overall result open.
Skip a new skill if ChatGPT alone or an existing skill is enough. Only add what
an existing skill lacks. For any change, say what I could stop correcting.
When drafting a skill, describe its scope and exceptions entirely in English.
Put an example in my own words in the body.
Propose a private plugin and its first skill only if needed.

Preview one native ChatGPT task at 23:00 Asia/Shanghai each day for 30 days,
then stop. Review new material and corrections. Check for an existing task
only within the authorized scope.
Notify me only about new findings, decisions I need to make or new exceptions.
Keep other runs quiet. Leave the task off if you cannot meet these terms.

Show the effects and permissions for suggestions, private saves, creating
or editing skills and enabling the task as separate choices.
If useful, propose adding de-identified counterexamples to one existing
private skill when the rule is sound and the evidence is sufficient. Limit it to one
per run and 30 overall. Preserve rules, triggers and sharing. Specify the location,
version, covered transitions, expiry, withdrawal route and recovery point.
If continuing access, limits or in-flight withdrawal cannot be verified,
keep edits at the suggestion stage.

Group the decisions for me. Draft and preview only until I confirm.
Then act only within the approved scope. Verify saves and changes.
If the task is active, show the next run and how to pause.
```

[Limit permission to add examples](docs/guide.en.md#one-example) · [Pause and withdraw](docs/guide.en.md#withdraw)

</details>

<a id="support"></a>

## What can run automatically?

| What you want | What to expect |
|---|---|
| Extract a lesson | Get a rule, counterexample and checklist. Draft only by default. |
| Create or update a personal skill | Check the target, change and permissions. Apply an authorized change where supported and verify the result. |
| Detect duplicates and reuse skills | Compare accessible skills and processing records. Flag gaps for review. |
| Review a corrections log on a schedule | Choose a source the scheduled task can read. Ask for suggestions only. A native task has completed a read-only review of supplied fictional material. |
| Let a task write a new example on its own | One independent scheduled run wrote a counterexample from fictional evidence, appended it to a designated private test skill, read it back and checked three cases. |
| Keep collecting, saving or editing unattended | Limited experiments. Each run needs verifiable access, permission, revocation checks and relevant processing history. A one-time grant ends after that use. |
| Stay quiet when nothing changes or deliver alerts to a device | Limited experiments. A visible report cannot prove device delivery. |

Installation does not scan your chats, create tasks or edit personal skills. [See the verified scope and limits](docs/release-v1.1.2.md)

<a id="review-cycle"></a>

## Scheduled reviews and skill updates

Keep the original wording, your correction and the evidence for it. For example, a draft said “purchase approved” when the minutes said “proposed for approval” and the vote had yet to take place.

The [starter prompt](#quick-start) suggests a daily review at 23:00 Asia/Shanghai for 30 days. You can choose [a Friday review](docs/guide.en.md#weekly-log) instead. Pick one schedule and check for an existing task and source before creating anything.

**What if the task cannot read new material?** Paste a de-identified excerpt for a manual review. You can also choose [a reminder](docs/guide.en.md#weekly) to build a habit. Check notification preferences before activation. If the task cannot stay quiet as requested, leave it at the preview stage until you decide.

### How do I keep an existing skill useful?

If you already have a weekly task, update it in place.

> Adjust the weekly task we just discussed to compare the log with my “Minutes review” skill. Keep its time, source, expiry and notification settings. Identify rules that already work, facts that changed and genuine gaps. Suggest the smallest change with a counterexample and a way to test it. Wait for my approval before editing the skill. Only change this task's review instructions.

| What the review finds | What to do |
|---|---|
| A proposal has since been approved | Revise the conclusion about this event. Keep the original evidence. The rule still works. |
| Two records disagree on the meeting date | Keep “this Friday” until the meeting date is confirmed. Leave a rule that already covers this case alone. |
| AI repeatedly reads “proposed for approval” as “approved” | Check whether the right skill actually ran. If the rule is sound but lacks an example, suggest one and test it against an actual approval. |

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
    C --> D{"Where do you want to stop?"}
    D --> E["Keep a draft"]
    D --> F["Authorize saving a lesson and verify the result"]
    D --> G["Review and authorize a new or updated skill"]
    G --> H["Try fresh examples in a new chat"]
    H --> I["Reuse it in daily work"]
    I -->|Counterexample| B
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
| Save or improve a skill | Which example is missing from my minutes check? Suggest only. |
| Review now | Review the log I supplied this week without scheduling anything. |
| Schedule a review | Verify the source and expiry, then follow the [weekly example](docs/guide.en.md#weekly-log) to set up one native task. |
| Manage or restore | Show what changed in the last version without restoring it. |

You can also type `ets discover` in chat followed by material you’re allowed to analyze. [Browse all 34 request types](docs/guide.en.md#phrases)

[↑ Back to contents](#contents)

<a id="discover"></a>

## Can I learn from older conversations?

Start with one project and a short period so you can check what the review covered.

> Review only the last seven days of accessible records I’ve authorized for Project A. Show what you could and couldn’t see. Suggest up to three practices, with evidence, exceptions and overlap. Draft only.

[Start with past work, one case or a guided interview](docs/guide.en.md#discover). Choose a candidate and check the wording. Decide separately whether to save a lesson or create a skill. Test it on fresh material in a new chat.

<a id="privacy"></a>

## Where do my lessons go? Who can see them?

Drafts stay in the chat under your ChatGPT settings. Before saving, verify the destination, owner and audience. DevCodeX maintains the public plugin. That role gives it no access to your personal materials. Installation doesn’t scan your chat history.

Use your own skill for daily work. When an exception comes up, check the proposed change and its impact before authorizing it. [Manage skills, disable them, revoke access or review deletion](docs/guide.en.md#manage)

<a id="faq"></a>

## Questions and resources

**Do I need a server or a subscription?** The project is open source under the [MIT License](LICENSE). You don’t need to host a server to follow this guide. ChatGPT and Codex access, usage limits and possible charges depend on the platform and your account.

**What happens if I switch devices, upgrade or uninstall?** Check the account, workspace, version and skills you can actually see. The public plugin and personal assets are maintained separately. Verify availability and isolation for your setup. Manage deletion of personal records separately.

[Full guide and FAQ](docs/guide.en.md#faq) · [Download the stable release](https://github.com/devcodex-labs/experience-to-skill/releases/latest) · [Verified scope and limits](docs/release-v1.1.2.md) · [中文指南](docs/guide.zh-CN.md)

[↑ Back to contents](#contents)
