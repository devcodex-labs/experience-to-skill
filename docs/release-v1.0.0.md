# v1.0.0 发布范围 · Release scope

[中文使用指南](guide.zh-CN.md#download) · [English user guide](guide.en.md#download)

发布门禁修订日期 · Release criteria revised 2026-12-27

## 中文

GitHub 交付包含可由 Codex CLI 原生安装的源码、`experience-to-skill-1.0.0.zip`、对应的 SHA-256 校验文件和 MIT 许可证。网页端可在账号有权访问且能选中插件时，从 **Try in chat** 或普通聊天的 `@` 列表开始。私有 ZIP 导入限支持该功能的官方 Plugin Creator 入口和获准账号。GitHub 交付范围仅含公共包。源码测试默认验证源码。要验证下载的 ZIP，运行 `ETS_RELEASE_ZIP=/实际路径/experience-to-skill-1.0.0.zip python3 -B -m unittest discover -s tests -k test_archive_inventory_integrity_and_source_bytes`。

| 验收项 | v1.0.0 发布范围 |
|---|---|
| G04 无人值守自动复盘和后台持久化 | 受限实验。完整验证仍需两次独立的真实定时后台运行。首轮写入并读回，次轮核对同一记录，纯重复保持记录和版本不变。 |
| G06 自动静默和相关通知送达 | 受限实验。完整验证仍需实证无变化时静默，并分别核实允许发送时的发送和实际送达。G06 的冲突、并发、权限、撤权和未知结果保护仍须验收。 |

实际运行身份、持续授权、撤权行为和用户通知要求只有全部核实后，才可考虑激活实验能力。条件未闭合时，仅预演或手动只读复盘，不激活任务、不写入，也不承诺自动静默或送达。手动复盘仍须核对来源权限和资料覆盖。单独授权的经验保存继续遵循其原有确认和读回规则。

完整设计、测试和原验收状态继续保留。发布仍要求在声明支持的入口验证普通用户获取与实际使用、个人资产隔离、授权与确认、可靠去重和恢复，以及对固定候选的独立复证。平台或第三方的限制只有在记录证据和影响、且通过受支持替代路径的验收后，才可排除于本版本承诺。项目缺陷仍须处理。

## English

GitHub distribution covers the source for native installation in Codex CLI, `experience-to-skill-1.0.0.zip`, its SHA-256 checksum and the MIT license. If the plugin can be selected by your account on the web, start with **Try in chat** or the `@` list in an ordinary chat. Private ZIP import requires a supported official Plugin Creator entry and account permission. The GitHub deliverables cover the public package only. The default tests check the source. To verify a downloaded ZIP, run `ETS_RELEASE_ZIP=/path/to/experience-to-skill-1.0.0.zip python3 -B -m unittest discover -s tests -k test_archive_inventory_integrity_and_source_bytes`.

| Acceptance check | v1.0.0 release scope |
|---|---|
| G04 Unattended review and background persistence | Limited experiment. Full verification still requires two independent scheduled background runs. The first writes and reads back the record. The second checks that same record. A duplicate-only run must preserve the record and its version. |
| G06 Automatic silence and related notification delivery | Limited experiment. Full verification still requires evidence of silence when nothing changes, and separate evidence of sending and actual delivery when notices are allowed. Conflict, concurrency, permissions, revocation and unknown-result safeguards under G06 still require acceptance. |

Experimental activation requires verified run identity, continuing authorization, revocation behavior and user notification requirements. Until all are verified, use preview or manual read-only review. Keep task activation and writes off, and treat automatic silence and delivery as unverified. Check source permissions and coverage for manual review. Saving a lesson under separate authorization still follows the existing confirmation and read-back rules.

The complete design, tests and actual acceptance statuses still apply. Release requires verifying ordinary-user acquisition and real use through the supported entry point, personal asset isolation, authorization and confirmation, reliable deduplication and recovery, and independent verification of the fixed candidate. A platform or third-party limitation may be excluded from this version's commitments only with evidence of the limitation and its impact and successful acceptance through a supported alternative. Product defects still require resolution.
