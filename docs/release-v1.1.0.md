# v1.1.0 发布范围 · Release scope

[中文使用指南](https://github.com/devcodex-labs/experience-to-skill/blob/v1.1.0/docs/guide.zh-CN.md#download) · [English guide](https://github.com/devcodex-labs/experience-to-skill/blob/v1.1.0/docs/guide.en.md#download) · [v1.0.0](https://github.com/devcodex-labs/experience-to-skill/blob/v1.1.0/docs/release-v1.0.0.md)

## 中文

从一次纠错开始，先问“下次遇到类似情况，依据什么判断，什么情况不能照搬？” v1.1.0 提供五个常用入口、简短确认稿和中英文每周复盘示例。

正式范围包括用户主动发起的经验发现、提炼、去重、手动复盘与明确授权的个人技能维护。安装不会授予长期访问权。

现在可以从一份指定的工作报告开始，先看哪些经验值得沿用、哪些判断需要增加条件、哪些证据还缺失。你可以只看建议。需要长期保存时，单独指定保存位置和允许的操作。要改个人技能，先核对原版本、具体差异、适用范围和恢复办法。原有授权仍完整覆盖同一项修改时，无需重复确认。

**安装和升级**　Codex CLI 使用带有 `.agents/plugins/marketplace.json` 的项目源码。支持私有导入的 ChatGPT 入口使用 `experience-to-skill-1.1.0.zip`，下载后核对同名 SHA-256 文件。安装或更新公共管理插件不会自动替换你的个人技能。GitHub 发布也不会自动更新你已安装的云端副本。项目按 MIT 许可分发。

**定时复盘**　先试用原生提醒，按需提供材料。长期无人值守及其后台增补、自动静默和通知送达均为**受限实验**。短期观察无法证明长期可靠性，任务完成或报告可见也不能证明静默、发出或设备收到。无法在对应入口核实后台身份、持续授权、撤权效果、运行时间或通知要求时，仅预演或手动只读，不启用自动复盘或写入。单独授权的具体变更只在目标、权限、版本和恢复条件全部满足时执行。用户明确要求静默时，异常也不能绕过该要求。

**证据边界**　隔离合成用例覆盖指定历史报告读取、单次固定授权变更、独立读回、去重和导出核对。它们无法证明完整聊天历史可用、永久后台授权有效、设备已收到通知，或系统能自动批准未来未知的修改。读取失败要保留缺口，遇到版本冲突或结果未知时先只读核对。

**自动改进**　除了逐项批准或从已批选项中选一项，可以单独授权“仅追加反例”。允许为一个已有个人私有技能的指定区域生成脱敏反例。原判断、触发、权限不变。只有来源、证据、版本、次数、到期、运行中撤权及恢复均有保障时才执行。只给建议无需写权限或设备回执。详见[验收记录](https://github.com/devcodex-labs/experience-to-skill/blob/v1.1.0/tests/release-v1.1.0.md)。

## English

Try asking “What helped me make this decision, and when would it fail?” This version adds five starting points, shorter drafts and weekly review examples in English and Chinese.

The release covers user-initiated discovery, extraction, deduplication, manual review and authorized personal skill maintenance. Installation grants no continuing access.

Start with a specific work report. Review what still works, what needs an exception and which evidence is missing. You can stop at a proposal. Specify a destination and permitted actions before saving a lesson. Check the current version, exact change, scope and recovery path before editing a personal skill. A valid approval covering the same change can be reused.

**Install and upgrade.** Use the project source containing `.agents/plugins/marketplace.json` for Codex CLI. Where ChatGPT supports private import, use `experience-to-skill-1.1.0.zip` and check its matching SHA-256 file. Updating the management plugin does not automatically replace personal skills. A GitHub release does not update an existing cloud installation. The project is distributed under the MIT license.

**Scheduled review.** Start with a native reminder and supply notes when needed. Long-running unattended review including background edits, automatic silence and notification delivery are **limited experiments**. A short run cannot prove long-term reliability. Task completion or a visible report cannot establish silence, dispatch or device receipt. If the entry cannot verify the running task, continuing authorization, revocation, timing or notification terms, use preview or manual read-only review. Leave automatic review and writes off. A separately approved change requires a verified target, permissions, version and recovery conditions. Explicit mute covers exceptions too.

**Evidence limits.** Isolated synthetic cases covered a named historical report, one pre-approved change, independent read-back, deduplication and export checks. These results do not establish full chat access, permanent authority, notification delivery or approval of future unspecified edits. Preserve coverage gaps. Inspect conflicting versions or uncertain results before any further action.


**Automatic improvement.** Alongside exact approval or one of several approved edits, a separate “Append counterexamples only” grant can allow a new de-identified example in one existing private personal skill section. Judgment, triggers and access stay unchanged. Verify source, evidence, version, limits, expiry, in-flight revocation and recovery before acting. Suggestions need no write permission or device receipt. See [release evidence](https://github.com/devcodex-labs/experience-to-skill/blob/v1.1.0/tests/release-v1.1.0.md).
