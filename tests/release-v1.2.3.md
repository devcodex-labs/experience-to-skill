# v1.2.3 默认使用体验验收

[用户目标、实施与用例](../docs/start-v1.2.3.md) · [原验收矩阵](acceptance.md) · [上版证据](release-v1.1.2.md) · [发布说明](../docs/release-v1.2.3.md)

Decision: EXCEPTION-V1.2.3

**仅 v1.2.3 本次发行获准例外。** 该决定仅适用于下列 SHA-256 对应的安装包。九项必验要求仍未全部取得证据，表内保留各自状态。后续版本继续执行原发布检查。使用者的授权、可见范围、撤权和写入保护均保持不变。

**One release only.** The exception applies only to the v1.2.3 ZIP identified below. All nine required checks remain open or partial. Future releases retain the normal acceptance requirements. Permissions and data safeguards are unchanged.

ZIP SHA-256: f2ec44e6c3550a437e29f4db609ec12dc146931b1f14aaa03f55085f8926932c

README.md SHA-256: a1408b9863b1be8e2c3e83bed611f92569fed3303906b2757ac46a6590023ad4

README.en.md SHA-256: ba7a769f93121a893046f382b78dbb80ccfa5a1f54dc903047a4bc38354cc3ec

| 必验项 | 核对范围 | 状态 | 证据摘要 |
|---|---|---|---|
| 首次使用与复用 | 普通新会话中首次回顾不限日期，列全多批候选，确认前只读，核对历史覆盖、实际提炼、保存、技能查找、交付和新例复用 | 部分验证 | 已核对首次只读盘点的推荐范围和数量，已移除项未被选入。缺少本版保存、交付、读回和新会话复用的完整证据 |
| 真实复盘设置 | 确认选择后才按约定创建或复用原生定时任务，读回、重复请求、停止与清理 | 待验 | — |
| 首轮运行 | 同一任务的首次后台运行、对应结果、实际来源覆盖和未观察区间 | 待验 | — |
| 独立复核 | 固定候选、双语说明和实际效果 | 待验 | — |
| G04 长期无人值守 | 持续取材和跨轮自主更新 | 受限实验 | — |
| G04 变更边界 | 精确目标、版本和写入后核对 | 待核 | — |
| G04 跨轮处理 | 新增、更正、重复、历史缺口和中断后的续查 | 待核 | — |
| G04 授权与撤权 | 提取、存储、定时和未来改动分别授权。未选、暂缓和查看详情不写入。查看自动改进选项不能触发写入 | 待核 | — |
| G06 通知权限 | 严格静默不满足时不启动，不改变全局偏好 | 待核 | — |
| G06 静默与送达 | 实际静默与设备送达分别验明 | 受限实验 | — |
| 同版复核 | 候选源码、安装包、主入口和双语指南 | 待核 | — |

[手动验收步骤](../docs/guide.zh-CN.md#manual-check) · [Manual checks](../docs/guide.en.md#manual-check)

本次候选接替 [v1.2.2](release-v1.2.2.md)。前次发现的问题是已有技能的状态未核实，仍被计入全选。按[本次用例](../docs/start-v1.2.3.md)核对独立技能、插件内技能以及全选和推荐范围。未更改定时运行及通知逻辑。保留可核实、适用的原证据，针对变更部分和未获证实的结果补验。

## 已核对的范围

55 项自动化检查通过。公开安装包由源码重复生成后字节一致，六份技能文件与账号插件读回内容一致。结构检查、局部观察和旧版后台测试均不能证明本版全流程通过。

## 尚缺的证据

除表中首次使用与复用的剩余环节外，复盘设置、首次后台运行、独立复核、变更边界、跨轮处理、授权与撤权、通知权限及同版复核仍需按原要求分别取证。长期无人值守以及通知静默与设备送达继续作为受限实验。

## 发行后核验

[正式发行页](https://github.com/devcodex-labs/experience-to-skill/releases/tag/v1.2.3)和最新发行接口均返回 v1.2.3，标签指向 [88538b8](https://github.com/devcodex-labs/experience-to-skill/commit/88538b827b073d42f234a2a5eea32e9bcad3879f)。[发布任务](https://github.com/devcodex-labs/experience-to-skill/actions/runs/52482311429)通过了 55 项自动化检查，并逐字节比对了重新下载的安装包、SHA-256 文件和许可证。安装包为 35,718 字节，与本页记录的 SHA-256 一致。

本次例外已用完。主分支恢复原发布工作流，常规验收检查仍将这份记录判为未通过。上述核验只证明发行与下载完整性。
