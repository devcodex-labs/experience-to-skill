# Experience to Skill

**Experience to Skill is an open-source ChatGPT plugin that turns lessons from your work into AI skills you can use again.**

A colleague suggests training on Friday. AI records it as confirmed. You fix the sentence, but how can you get AI to make the right call next time?

Give the plugin that correction. It helps you turn it into a rule. **Record a decision only when the group approved it. Keep a suggestion as a proposal and leave missing owners and dates open.** Keep the checklist or test it on a fresh case and turn it into your own “Minutes review” skill.

- **Discover lessons.** Start with one correction, a repeated task or records you have permission to review.
- **Reuse a method.** Select your own skill next time to apply the same criteria to new material.
- **Keep improving.** Compare new cases with your method to separate corrected facts, missing rules and work already handled.

[First steps](#start) · [Install or upgrade](docs/guide.en.md#download) · [Weekly reviews](#review-cycle) · [Permissions](docs/guide.en.md#permissions) · [Full guide](docs/guide.en.md) · [v1.1.2](https://github.com/devcodex-labs/experience-to-skill/releases/tag/v1.1.2) · [Latest stable release](https://github.com/devcodex-labs/experience-to-skill/releases/latest) · [中文](README.md)

**Try it now.** Select `experience-to-skill` in a regular chat and send this request. [Can't find the plugin?](docs/guide.en.md#chatgpt-import)

> I changed “refunded” to “refund requested” because I only had the application form. Using just this case, draft one reusable rule and a counterexample. Don't save anything.

Check that the answer distinguishes a request, approval and receipt of money. A request alone cannot support a promise that the customer has been refunded.

<a id="contents"></a>

**Contents**

| Keep improving | Explore | Get started |
|---|---|---|
| [Scheduled reviews and updates](#review-cycle) | [Capabilities and limits](#support) | [First steps](#start) |
| [Review past work](#discover) | [Why use it?](#why) · [What's a skill?](#skills) | [How to ask](#intents) |
| [Test a change](docs/guide.en.md#iteration) | [Worked examples](#examples) · [How it works](#workflow) | [Create a skill](docs/guide.en.md#personal-skill) |
| [Skills and privacy](#privacy) | [Roles](#roles) | [FAQ](#faq) |

<a id="support"></a>

## What can run automatically?

| What you want | What to expect |
|---|---|
| Extract a lesson | Get a rule, counterexample and checklist. Draft only by default. |
| Create or update a personal skill | Check the target, change and permissions. Apply an authorized change where supported and verify the result. |
| Detect duplicates and reuse skills | Compare accessible skills and processing records. Flag gaps for review. |
| Extract lessons from a weekly corrections log | Choose a source the scheduled task can read. Ask for suggestions only. A native task has completed a read-only review of supplied fictional material. |
| Let a task write a new example on its own | One independent scheduled run wrote a counterexample from fictional evidence, appended it to a designated private test skill, read it back and checked three cases. |
| Keep collecting, saving or editing unattended | Limited experiments. Each run needs verifiable access, permission, revocation checks and relevant processing history. A one-time grant ends after that use. |
| Stay quiet when nothing changes or deliver alerts to a device | Limited experiments. A visible report cannot prove device delivery. |

Installation does not scan your chats, create tasks or edit personal skills. [See the verified scope and limits](docs/release-v1.1.2.md)

<a id="review-cycle"></a>

## Scheduled reviews and skill updates

Record **why you corrected the answer**. For example, the draft said “purchase approved” but the minutes said “proposed for approval” and the vote had yet to take place. Keep the date, original wording, mistake and evidence together. Let ChatGPT look for patterns each week and check the method against new cases.

**Start with a weekly report.** Look for new lessons, corrections to earlier records and gaps in skills you already use. If the task cannot read a log, start with a reminder and paste the material yourself.

### Preview first, then decide whether to enable it

Replace the log in this example with a specific source you're willing to share that the scheduled task can actually access. If you don't have one, [start with a reminder](docs/guide.en.md#weekly).

> Preview a Friday 6 pm Shanghai time review of my specified minutes corrections log. Cover the period from 6 pm last Friday up to, but excluding, 6 pm this Friday. Show actual coverage, new mistakes, corrections to older entries and unresolved questions. Don't schedule, save or edit anything.

Once you have agreed on the source, permissions and expiry date, use this request to create the task.

> Use a native ChatGPT task every Friday at 6 pm Shanghai time to extract lessons with Experience to Skill. Use the source, expiry and review window we just checked. Check for an existing task first to avoid duplicates. Suggestions only. Native result notifications are fine. Don't save lessons or edit skills. If permissions, the source or the expiry are unclear, tell me what's missing and leave it off. Confirm the next run and how to pause it.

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

<a id="start"></a>

## Try it for the first time

- **Already have access?** In a regular [ChatGPT](https://chatgpt.com/) chat, type `@`, then `experience-to-skill`. Select it from the list and check that its name appears in the message box. No coding required.
- **Can’t find it?** Check [whether private import is available](docs/guide.en.md#chatgpt-import). GitHub hosts the stable source and package. ChatGPT import depends on your account and the available tools. You can practice in a regular chat, though a correct answer alone can’t verify plugin use.
- **Already use Codex CLI?** Follow the [source installation instructions](docs/guide.en.md#codex-install). Codex and ChatGPT use [different ZIP files](docs/guide.en.md#download).

Never written down a lesson? Start here.

> Ask me about one small correction I made recently, one question at a time. When you have enough information, draft a rule I could use next time. Don’t save it.

<a id="intents"></a>

## How do I ask for the right action?

Plugin and skill descriptions are in English. Ask in English or Chinese, or specify a reply language. **Select the plugin for the most reliable start.** A clear request to review your work may also match automatically. [Check existing activity](docs/guide.en.md#first-example) if you need to know. A formatting request or “just discuss this, don’t record it” should leave experience capture off.

| Goal | What to say |
|---|---|
| Discover a lesson | Which correction from this chat alone is most useful? |
| Extract a method | Give me a one-sentence rule, its evidence and a counterexample. |
| Save or improve a skill | Which example is missing from my minutes check? Suggest only. |
| Review now | Review the log I supplied this week without scheduling anything. |
| Schedule a review | Verify the source and expiry, then follow the [weekly example](#review-cycle) to set up one native task. |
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
