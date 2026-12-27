# Experience to Skill

[中文](README.md) · [User guide](docs/guide.en.md) · [Find a phrase for your task](docs/guide.en.md#intents)

**Turn a judgment you make repeatedly at work into a personal skill you can use again.** Start with a good decision, a mistake or a correction you gave AI. Explore the evidence, look for exceptions and check what already exists. Then choose whether to keep a draft, save the lesson or improve a skill.

Suppose meeting notes say “Someone suggested training on Friday.” If AI keeps turning suggestions into decisions, capture your correction in a minutes review skill. Try it on new notes and look for this distinction.

> **Proposal**　Friday training. Approval is still pending.
>
> **Open questions**　Who owns it? Which date? Keep “Friday” until the meeting date is known.

## Try it in a chat

If **experience-to-skill** is available to your account in ChatGPT on the web, open it and select **Try in chat**. You can also type `@experience-to-skill` in an ordinary chat and select the plugin from the list. Check that it appears in the message box, then send this.

> Help me identify lessons from my work. Use only this conversation. Suggest up to three practices worth reusing and explain why. If there’s too little evidence, start with one question. Draft only. Don’t save or create a skill.

In an empty chat, expect a question about a recent problem. With material available, look for **what you noticed, why you acted and when the method would fail**. If there are several options, reply “Start with the second one” or skip the suggestions by giving a specific case.

**Get v1.0.0 from GitHub.** Follow the [download and verification steps](docs/guide.en.md#download) to get the ZIP for supported private import in ChatGPT or the source for native installation in Codex CLI. ChatGPT import depends on the entry point and your account access. If the plugin is unavailable, paste the fictional exercise above into an ordinary chat and request a draft only.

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
| Engineering | When can we reuse a component? Which missing feature rules it out? |
| Product | What do interviews tell us, and what evidence would show higher conversion? |
| QA | How do we trace a UI error through a request and test boundary cases? |
| Design | How can users distinguish a pending sync from success or failure? |
| Operations | What can we compare when campaign audiences and time windows differ? |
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

[中文指南](docs/guide.zh-CN.md) · [MIT License](LICENSE)
