# Experience to Skill

**Experience to Skill is an open-source ChatGPT plugin that turns lessons from your work into AI skills you can use again.**

Start with a correction you made to an AI draft, a task you do often, or a past conversation you’re allowed to review. The plugin helps you work out what went well, what evidence guided your decision and when to take a different approach. Take away a checklist or turn a method you’ve tested into a personal skill you can call on next time.

[中文](README.md) · [First steps](docs/guide.en.md#start) · [Downloads](docs/guide.en.md#download) · [What to ask](docs/guide.en.md#intents) · [Scheduled reviews](docs/guide.en.md#weekly)

## Why keep a lesson?

You change “Friday training confirmed” back to “Someone proposed Friday training.” The minutes are accurate now. Next week, with different notes, AI might make the same mistake. **What’s worth keeping is the reason you made that correction.**

| What keeps happening | What you can keep | How it helps next time |
|---|---|---|
| You correct the same mistake | A decision rule and a counterexample | Ask AI to check its next draft against the rule |
| You solved a similar problem but can’t recall how | Steps, evidence and conditions from accessible records | Decide which steps still apply |
| Two similar methods lead to opposite conclusions | When each applies and what’s still unclear | Resolve gaps before revising a method or adding a duplicate |

## What’s a skill? Can’t I just ask ChatGPT?

**A skill is a method you can ask AI to follow again.** A minutes review skill might specify what counts as a decision, how to check a date and what to ask when something is missing. A personal plugin can hold several skills.

| What you want | Where to start |
|---|---|
| Summarize a document once | Give an instruction in a regular chat. That’s a prompt. |
| Keep preferences such as “lead with the conclusion” | Check ChatGPT’s memory settings. |
| Organize related conversations, files and instructions | Use a ChatGPT project. |
| Apply the same criteria repeatedly, including exceptions | Use Experience to Skill to work out the method, then decide whether to make it a personal skill. |

For a one-off task, just ask. While you’re figuring out a method, keep an editable draft. Consider a skill when you can test the rule on another case.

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

The new evidence changes the decision about training. If the skill still calls it a proposal, revise the rule.

### Engineering · Catch a costly shortcut

Reusing a component once saved four days, but the team discovered a throughput problem just before launch. Keep a checklist that tests required features and minimum performance before comparing delivery time and maintenance cost. If the next component falls 30% short of the minimum, flag that gap even if it ships sooner. If it meets the requirements but upkeep is unknown, ask for an estimate.

### Customer support · Avoid a false promise

A draft once turned a submitted request into a completed refund. Check the request, approval and payment separately. With approval but no payment result, say “Your refund was approved. We’re checking whether the funds arrived.” If the payment record shows failure, explain what failed and refer it to the person handling the case.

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

## Try it for the first time

- **Already have access?** In a regular [ChatGPT](https://chatgpt.com/) chat, type `@`, then `experience-to-skill`. Select it from the list and check that its name appears in the message box. No coding required.
- **Can’t find it?** Check [whether private import is available](docs/guide.en.md#chatgpt-import). The source and package are public on GitHub. ChatGPT import depends on your account and the available tools. You can practice in a regular chat, though a correct answer alone can’t verify plugin use.
- **Already use Codex CLI?** Follow the [source installation instructions](docs/guide.en.md#codex-install). Codex and ChatGPT use [different ZIP files](docs/guide.en.md#download).

Never written down a lesson? Start here.

> Ask me about one small correction I made recently, one question at a time. When you have enough information, draft a rule I could use next time. Don’t save it.

## How do I ask for the right action?

**Select the plugin for the most reliable start.** A clear request to review your work may also match automatically. [Check existing activity](docs/guide.en.md#first-example) if you need to know. A formatting request or “just discuss this, don’t record it” should leave experience capture off.

| Goal | Try saying |
|---|---|
| Learn from a fix | Turn the fix into a three-step checklist. Where would it fail? |
| Check the rule and look for overlap | Find a counterexample and check for a skill with the same purpose. Advice only. |
| Create or revise a skill | Compare my approved rule with existing methods. Should I create or update a skill? Don’t change anything yet. |
| Find personal skills | Which skills can I use, and when should I use each one? |

You can also type `ets discover` in chat followed by material you’re allowed to analyze. [Browse all 34 request types](docs/guide.en.md#phrases)

## Can I learn from older conversations?

Start with one project and a short period so you can check what the review covered.

> Review only the last seven days of accessible records I’ve authorized for Project A. Show what you could and couldn’t see. Suggest up to three practices, with evidence, exceptions and overlap. Draft only.

[Start with past work, one case or a guided interview](docs/guide.en.md#discover). Choose a candidate and check the wording. Decide separately whether to save a lesson or create a skill. Test it on fresh material in a new chat.

## Can I schedule reviews?

**Start with a reminder.** Capture one correction at the end of each day, choose a useful method on Friday and review overlaps or outdated rules each month.

> Preview a reminder for Fridays at 6 pm Shanghai time. Just remind me to supply my notes. Don’t read my history or create a task.

Unattended review, background saving, automatic silence and notification delivery are **limited experiments** in v1.0.0. When the prerequisites can’t be verified, use a preview or a manual read-only review. Producing a report gives no permission to change skills. [Set a schedule, see a sample report and pause a task](docs/guide.en.md#weekly)

## Where do my lessons go? Who can see them?

Drafts stay in the chat under your ChatGPT settings. Before saving, verify the destination, owner and audience. DevCodeX maintains the public plugin. That role gives it no access to your personal materials. Installation doesn’t scan your chat history.

Use your own skill for daily work. When an exception comes up, check the proposed change and its impact before authorizing it. [Manage skills, disable them, revoke access or review deletion](docs/guide.en.md#manage)

## Questions and resources

**Do I need a server or a subscription?** The project is open source under the [MIT License](LICENSE). You don’t need to host a server to follow this guide. ChatGPT and Codex access, usage limits and possible charges depend on the platform and your account.

**What happens if I switch devices, upgrade or uninstall?** Check the account, workspace, version and skills you can actually see. The public plugin and personal assets are maintained separately. Verify availability and isolation for your setup. Manage deletion of personal records separately.

[Full guide and FAQ](docs/guide.en.md#faq) · [Download v1.0.0](https://github.com/devcodex-labs/experience-to-skill/releases/tag/v1.0.0) · [Verified scope and limits](docs/release-v1.0.0.md) · [中文指南](docs/guide.zh-CN.md)
