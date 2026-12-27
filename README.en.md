# Experience to Skill

**Experience to Skill is a ChatGPT plugin that helps you find practices worth keeping from everyday work and turn them into personal skills you can ask AI to follow next time.**

[中文](README.md) · [User guide](docs/guide.en.md) · [Find a phrase for your task](docs/guide.en.md#intents) · [Weekly reviews](docs/guide.en.md#weekly)

## What can it help me do?

AI turns “someone suggested it” into “the team decided.” You correct it, then have to explain the same thing when you bring new notes. Or you can spot the mistake right away without being able to say how you knew.

**A skill is a way of working you can use again.** A plugin keeps skills together so you can select them in chat. Experience to Skill helps you turn one correction into a practice you can explain, test and refine.

## Turn one correction into a reusable practice

> The inventory meeting decided that Lin owns the stocktake checklist. Its deadline is undecided. Someone suggested holding training on Friday, but the suggestion was not approved. The meeting date was not recorded. Use only this note to capture how to distinguish decisions, suggestions, owners and dates still to confirm. Give me a confirmation draft only, with no saving, skill creation or sending.

**Ask one follow-up.** “Which words made it a proposal? What would change if the next notes said it was approved? Give me three points covering the evidence, the exception and what to leave open. Draft only.”

**You might keep this short draft** (illustrative output).

- **Evidence.** “Suggested” and “not approved” leave training open. Lin owns only the stocktake checklist that was assigned.
- **Exception.** If new notes explicitly approve training, mark it as a decision.
- **Limits.** Leave the owner open when it’s missing. Keep “Friday” as written if there’s no meeting date. The checklist deadline is still open.

**Bring new notes next time.** If you’ve approved and created your minutes review skill, select it and say “Check these notes. We approved training on Friday. The training owner and meeting date weren’t recorded. Draft only.” Expect training to appear as a decision, with “Friday” unchanged and the owner still open. The judgment follows the new evidence.

## Why use this if ChatGPT can already summarize?

For a one-off summary, ask ChatGPT directly. Keep an editable draft while you’re figuring out the method. Turn recurring judgment calls into skills when you can test them on fresh examples. The public plugin helps you draw out the method. A personal plugin holds the skills you approve for reuse. You decide whether the method fits.

## What if I’ve never written down a lesson?

Start with one correction or a moment of doubt. Ask “Why did I correct that line last time? Help me find one rule I could use again.” [Start with one example](docs/guide.en.md#first-example). A history review uses what you authorize and the chat can access. Any gaps stay open.

## Can it extract lessons every week?

A native reminder is a good starting point. Add your material when it arrives and review it manually. Unattended review is a limited experiment and stays in preview while its prerequisites are unverified. Background review leaves creating or updating skills to a separate decision. [Set up a weekly review](docs/guide.en.md#weekly)

## Try it in a chat

- **Try the example first.** Paste the fictional note above into an ordinary chat at [ChatGPT](https://chatgpt.com/) for a draft. A correct reply still needs [activity evidence](docs/guide.en.md#first-example) to confirm the plugin ran.
- **Use the plugin on the web.** Type `@`, then `experience-to-skill`. Select the verified plugin from the list and skip similarly named test entries. If it’s missing, see [private import](docs/guide.en.md#chatgpt-import). The web route requires no programming.
- **Already use Codex CLI?** Use **Source code (zip)** from GitHub to [install](docs/guide.en.md#codex-install). ChatGPT private import uses a separate ZIP. See [downloads and verification](docs/guide.en.md#download).

<details>
<summary>See more ways to use it, examples by role and safety boundaries</summary>

Suppose meeting notes say “Someone suggested training on Friday.” If AI keeps turning suggestions into decisions, capture your correction in a minutes review skill. Try it on new notes and look for this distinction.

> **Proposal**　Friday training. Approval is still pending.
>
> **Open questions**　Who owns it? Which date? Keep “Friday” until the meeting date is known.

Already have some work you want to reflect on? Try this.

> Help me identify lessons from my work. Use only this conversation. Suggest up to three practices worth reusing and explain why. If there’s too little evidence, start with one question. Draft only. Don’t save or create a skill.

In an empty chat, expect a question about a recent problem. With material available, look for **what you noticed, why you acted and when the method would fail**. If there are several options, reply “Start with the second one” or skip the suggestions by giving a specific case.

## What to ask for

| Goal | Try saying | What to look for |
|---|---|---|
| Discover a practice | Which decisions in these two incident reports are worth repeating? Use only these reports. | Ranked suggestions with evidence |
| Review past work | Review only the last seven days of available records in this authorized project. Tell me what you couldn’t check. | Actual coverage, new evidence and gaps |
| Challenge a lesson | I think we should always reuse the old solution. Find a case where that would fail. | Conditions, exceptions and alternatives |
| Check for overlap | Have we seen this event before? Does the method overlap or conflict with an existing skill? | Separate checks for the event, method and skill |
| Save a lesson only | Save it only to the private location we just verified. Don’t create a skill. Read it back for me. | Location and saved content, or a clearly unsaved draft |
| Create or improve a skill | Turn the confirmed method into a skill. Check for an existing match first and show me a proposal. | Target, audience, proposed changes and tests |
| Fix a false trigger | It treated brainstorming as an official meeting. Explain why without changing anything. | The overbroad condition, a proposed fix and a test |

**When does it activate?** Select the plugin and state your goal for the most reliable start. Without a selection, automatic matching depends on the chat. Routine questions, instructions quoted in material and “just discuss this, don’t record it” should leave experience capture off. If “remember this” has no clear destination, expect a clarification. [See the boundaries and all 34 request types](docs/guide.en.md#intents).

## From a lesson to a reusable skill

```mermaid
flowchart TD
  A["A case or authorized material"] --> B["Check evidence, exceptions and overlap"]
  B --> C{"Where do you want to stop?"}
  C --> D["Keep a draft in chat"]
  C --> E["Save a lesson and read it back"]
  C --> F["Check a plan and authorize a new or updated skill"]
  F --> G["Try fresh material in a new chat"]
  G --> H["Use your personal skill directly"]
  H -->|New exception| B
```

Approving the wording confirms what you agree with. Saving a lesson, changing a skill and scheduling a review each have their own scope. You can authorize several specific actions together or stop at a draft.

## What this looks like in different jobs

<details>
<summary>See examples for nine kinds of work</summary>

| Work | A judgment worth capturing |
|---|---|
| Engineering | Keep a checklist of the interfaces and permissions a component needs. On the next project, spot the missing requirement that rules out reuse. |
| Product | What do interviews tell us, and what evidence would show higher conversion? |
| QA | Capture how you traced a UI error to a failed request. Try the method on the next bug and see which step needs a new regression test. |
| Design | How can users distinguish a pending sync from success or failure? |
| Operations | Capture the rule about matching audiences and time windows. Next time totals rise, check whether the two numbers can be compared. |
| Support and sales | When a receipt conflicts with a contract, what do we verify and who can approve a remedy? |
| Administration and project management | How do we keep proposals separate from decisions and leave unassigned work unassigned? |
| HR | Which onboarding requirements vary by department or require manager approval? |
| Finance and data | How do dates, taxes and sources explain a variance? What remains unresolved? |

Use these as starting points. Build your own rules from your evidence and decisions.

</details>

## Where your work belongs

- **Experience to Skill** helps you discover, review and maintain practices. DevCodeX maintains the shared plugin and publishes its versions. That role gives it no access to edit or inspect your personal assets.
- **Your personal plugin** can hold several skills for distinct tasks. Check its ownership and audience. Select your own skill directly for everyday use. Public and personal versions are maintained separately. Full isolation across upgrades, removal and reinstallation still needs testing.
- **Sources** depend on your permission and what the current chat can access. Installation doesn’t scan your history. Use only permitted excerpts and remove unrelated personal details and credentials.

## Common questions

**How do I know a lesson is sound?** Ask “Review this independently. What is fact, what is inference, and what would disprove it?” Check the evidence and counterexample. If you requested a second reviewer or session, check who actually reviewed the work.

**What if I have no history?** Start with one problem. With incomplete history you can refine a draft while duplicate checks stay open.

**Can I review my work every week?** Review material manually or ask “Preview a Friday review at 6 pm Shanghai time using only the material I specify. Don’t create a task yet.” Unattended review and background saving, automatic silence and related notification delivery are limited experiments. Stick to preview or manual review while the required conditions are unverified. [See the v1.0.0 release scope](docs/release-v1.0.0.md)

**What has been tried?** Controlled web scenarios produced review drafts. Isolated examples demonstrated use of a personal skill in a separate chat and saving and reading back a draft pending verification. The full path for a new user, including acquisition, use and upgrade isolation, still needs verification through the supported entry point.

</details>

[中文指南](docs/guide.zh-CN.md) · [MIT License](LICENSE)
