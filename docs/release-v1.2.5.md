# Experience to Skill v1.2.5

## 一项新决定，应该改掉哪几句话？

假设你先要求“只复制原文，副本保持草稿”，随后确认“译文也一起复制”。复盘时应更新语言范围，同时保留草稿限制。只提出“要不要自动发布”不会改变这个决定。

- 提炼时区分建议、已确认的变化和实际观察。保留未被替代的条件与范围。
- 只有示例写错时修正示例。已有方法可用但描述漏掉了真实问法时，优先补描述。缺少原始依据时保留待核实。
- 检查时改变一个条件，看答案是否跟着改变。正文正确但例子会误导，也需要修正。写入后再核对实际内容。

**怎么用。** [安装或核对版本](https://github.com/devcodex-labs/experience-to-skill/blob/main/docs/guide.zh-CN.md#download)，再从[完整启动提示词](https://github.com/devcodex-labs/experience-to-skill/blob/main/README.md#quick-start)开始。已有技能想直接复用时，在问题前加一句“先在我的工作经验库里查找适用的方法，匹配就读取后再回答，不匹配就直接回答。”需要指定时，用 `@` 选择自己的个人插件。升级不会重设已有任务或扩大权限。

**验收范围。** 本次仅对 V1.2.5 例外放行，后续版本沿用常规检查。离线检查和独立合成场景已通过。普通聊天没有足够证据证明每次都能自动调用。本版尚未完成首次交付、真实任务的创建与首轮运行、跨轮写入、运行中撤权和通知权限的完整实测。长期无人值守、静默和设备送达仍属受限实验。[查看逐项记录](https://github.com/devcodex-labs/experience-to-skill/blob/main/tests/release-v1.2.5.md)

## What should change when you correct a decision?

Suppose you originally asked to copy the source text into a draft. Later you confirm that translations should be copied too. Include those translations and keep the copy in draft status. A suggestion to publish it does not authorize publication.

The review separates suggestions, accepted changes and observations. An example can be corrected without rewriting the method. When a description misses a common request, preserve the method and its limits. Check how changing a single condition affects the action, then compare the delivered content with the authorized change.

**Getting started.** [Check your installation](https://github.com/devcodex-labs/experience-to-skill/blob/main/docs/guide.en.md#download) and [use the starter](https://github.com/devcodex-labs/experience-to-skill/blob/main/README.en.md#quick-start). To reuse a saved method, try “First check my work experience library for a relevant method. If you find a match, read it before answering. Otherwise, answer directly.” Select your personal plugin with `@` when you want a specific skill. Updating preserves existing tasks and their permissions.

**Verification.** A one-time release exception applies only to v1.2.5. Future releases keep the standard checks. Offline tests and independent synthetic reviews passed. Automatic selection in ordinary chats remains unconfirmed. End-to-end checks of first delivery, scheduling, the first background run, cross-run edits, in-flight revocation and notification permissions remain incomplete for this build. Long-term unattended use, silent operation and device delivery remain limited experiments. [See the evidence](https://github.com/devcodex-labs/experience-to-skill/blob/main/tests/release-v1.2.5.md)
