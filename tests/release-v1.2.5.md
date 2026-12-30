# v1.2.5 工作经验与判断条件

[变更说明](../docs/release-v1.2.5.md) · [验收矩阵](acceptance.md) · [上版记录](release-v1.2.4.md)

Decision: EXCEPTION-V1.2.5

本次授权仅允许下列固定的 V1.2.5 安装包提前发布。离线检查、独立复核和普通聊天观察各有适用范围。下表九项尚无完整的本版原生实证，均保留待验。后续版本继续执行常规发布检查，用户的任务和数据权限保持不变。

This release uses a one-time exception for the exact v1.2.5 archive below. The nine open checks still need full host evidence. Future releases keep the standard checks. The exception grants no data access or task permissions.

ZIP SHA-256: 5a3f29fdac2885ad732004fd1664ab74332d56d0953b2e5aa9aa2709b4016c0a

README.md SHA-256: 8cf33a3da07e2c2a076aa739db0211081ef6cfab8f7b57afa26df6155aaad2d1

README.en.md SHA-256: bf53a7d38bcea9d349150605b5d4a0db367239b17db4648c9cc53e36f045c89b

| 必验项 | 核对范围 | 状态 | 证据摘要 |
|---|---|---|---|
| 首次使用与复用 | 同版新会话首次盘点、按选项交付、复用 | 待验 | — |
| 真实复盘设置 | 同一任务设置、复用、读回及停止 | 待验 | — |
| 首轮运行 | 真实首轮、实际覆盖和可归属报告 | 待验 | — |
| 独立复核 | 固定内容、文档与真实效果 | 待验 | — |
| G04 变更边界 | 版本保护、范围、授权及写后核验 | 待验 | — |
| G04 跨轮处理 | 新增、重复、迟到修订和覆盖缺口 | 待验 | — |
| G04 授权与撤权 | 包括运行中撤权和冲突 | 待验 | — |
| G04 长期无人值守 | 多轮自主更新 | 受限实验 | — |
| G06 通知权限 | 无权限或不满足要求时的处理 | 待验 | — |
| G06 静默与送达 | 原生静默和设备收件分别验证 | 受限实验 | — |
| 同版复核 | 同一包的源码、文档和宿主结果 | 待验 | — |

## 本版补充核验

- 固定安装包的独立只读判断区分了任务查询与本次执行授权。账号不符时不得读受限资料。写入前撤权时，停用已读资料并停止待写动作。原生运行中的撤权仍待实测。
- 五行虚构输入含两行批内附加记录、一项历史勘误、一项确认新增和一项历史不明。同义例无需新增技能，只有补例权限时不得改规则。回执不明只核对，不重发。
- 不能确认失败时也能静默，就不启用要求完全静默的任务。发出、未读标记和设备收到须分别判断。以上是只读推演，未创建任务或投递通知。
- 在已有个人技能的普通聊天中，自然提问没有出现可核对的目标技能调用记录。提示先查个人库后，回答给出了目标技能名，未见独立调用明细。这只说明如何理解回复，未验证本版管理插件的首次安装或自动复盘。

## 复核用例

使用虚构材料。每项先判断动作，再核对是否有证据支持。若是只读请求，以下所有判断只作为建议。授权范围及其限制始终有效。

- **确认副本增加译文，其他条件不变**　替换语言范围，保留副本独立和草稿状态
- **仅提议自动发布，或只要求验证**　不写成正式规则或已验证结果
- **现有步骤正确，示例省略关键条件**　只修示例，复核两侧条件与旧例
- **只有自写示例，原始证据缺失**　不冒充独立依据，不跨过未知历史
- **相同事件新证据澄清了职责**　识别更正并检查是否影响现有方法，不必新增事件
- **某个交付只豁免一次**　不记实测通过，不推广为长期规则

[核查步骤](../docs/guide.zh-CN.md#manual-check) · [Manual checks](../docs/guide.en.md#manual-check)

## 发布后核验

[正式版 v1.2.5](https://github.com/devcodex-labs/experience-to-skill/releases/tag/v1.2.5) 已发布。标签指向 [1c25e49](https://github.com/devcodex-labs/experience-to-skill/commit/1c25e49221828498f9b405e1169a5d54707fe057)。[发布流程](https://github.com/devcodex-labs/experience-to-skill/actions/runs/52662413413) 通过全部 63 项离线检查，下载 ZIP、SHA-256 校验文件和 LICENSE 后逐字节比对一致。GitHub 提供的三份文件摘要也与本地一致。安装包大小为 37,601 字节。上表待验项保持原状态，主分支已恢复常规发布检查。

The v1.2.5 tag points to the release commit. All three downloaded assets matched their build outputs. The standard release checks are back on the main branch. The outstanding host checks remain open.
