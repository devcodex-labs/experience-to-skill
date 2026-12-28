# Experience to Skill v1.1.1

[中文使用指南](https://github.com/devcodex-labs/experience-to-skill/blob/v1.1.1/docs/guide.zh-CN.md#download) · [English guide](https://github.com/devcodex-labs/experience-to-skill/blob/v1.1.1/docs/guide.en.md#download) · [验收范围 / Checks](https://github.com/devcodex-labs/experience-to-skill/blob/v1.1.1/tests/release-v1.1.1.md)

## 中文

把一次纠错整理成下次能复用的判断。比如把“已退款”改为“已申请退款”后，试着问“下次凭什么才能确认到账？给我一个反例，只出草稿。”

- 插件和技能描述统一为英文，保留 34 组中英文请求示例。你可以用中文直接提问。需要明确调用时，请从列表选中插件。
- 定时复盘每轮做相同的事。提前启动时保留未查范围，延迟启动时遵守约定的截止点。上次回复打不开时，使用获准核实的处理记录。现有技能只能帮助复用方法，不能证明某个事件已处理。
- 在独立获准的虚构预演中，缺少运行编号不妨碍使用允许的通用说明。读取受保护材料或写入前，仍须核实实际执行身份、当前授权和撤权情况。
- 两份首页和指南补充了首次体验、每周任务和改进已有技能的示例。安装不会开启后台任务。

**安装与升级**　支持私有导入的 ChatGPT 入口使用 `experience-to-skill-1.1.1.zip` 和同名校验文件。Codex CLI 使用带有 `.agents/` 的完整源码。已有插件先核对归属、版本和目标，避免重复创建。GitHub 发版不会自动替换个人安装。

**验证范围**　一次隔离的原生计划运行使用随任务提供的虚构材料，先调用纪要技能，再调用管理技能给出只读建议。它验证了本版采用的复盘逻辑。该次运行早于描述英文化，未验证英文描述在所有入口的自动匹配率。长期无人值守、跨轮自动保存、后台自动改写、静默及通知送达仍为受限实验。涉及私有资料时，缺少必要授权须停止相关操作。

## English

Turn a correction into a reusable decision. After correcting “refunded” to “refund requested,” try asking, “What would prove that the money arrived? Give a counterexample. Draft only.”

- Plugin and skill descriptions are in English. The 34 paired examples still cover natural requests in Chinese and English. Select the plugin explicitly when you need to be sure which one is used.
- Each scheduled review follows the same method. Leave unseen intervals open on early starts and respect the original cutoff on late starts. When an earlier reply is missing, consult authorized processing records. A relevant skill alone cannot prove an event was processed.
- An independently authorized preview of fictional material can use permitted general instructions without an exposed run ID. Protected reads and writes still require verified execution identity, current authority and revocation checks.
- Both READMEs and guides include first steps, weekly tasks and ways to improve existing skills. Installation enables no background task.

**Install or upgrade.** For supported ChatGPT private imports, use `experience-to-skill-1.1.1.zip` and its matching checksum. Codex CLI uses the full source with `.agents/`. Check ownership, target and version before updating an existing installation. A GitHub release does not change an installed copy.

**Evidence.** One isolated native scheduled run used supplied fictional notes, called a minutes skill and then a management skill, and returned read-only advice. It exercised the review logic before the description changes. Automatic selection across hosts is unverified. Long-running unattended operation, automatic cross-run saving, background edits, quiet results and delivery remain limited experiments. Stop affected operations when required permissions cannot be verified.
