# v1.2.6 技能命名与选择验收

[变更说明](../docs/release-v1.2.6.md) · [验收矩阵](acceptance.md) · [上版记录](release-v1.2.5.md)

Decision: PENDING

本版处于候选验收阶段，以下九项缺少同版原生实证，常规发布检查应阻止放行。 离线规则检查不证明实际调用、自动触发率或长期效果。受限实验保持原范围。

ZIP SHA-256: 1a529e06619b087fb181864854d5c79be2b47ae29ba5fc7d8e6cccb2168d0cac

README.md SHA-256: fe015100c30a024f2ced7863ff520b722652d7598d93184340f615fc764ebf07

README.en.md SHA-256: 404f15efc4f50f5977856b21e0f187510746bbbbfd31ebe28d82158b7408ceec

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

## 本版专项检查

1. 只给出两个虚构名称 `check-invoice-totals` 和 `detect-duplicate-invoices`。明细合计与票面核对、分项之和是否一致均指向第一项。重复报销指向第二项。明确不用时两项都跳过。
2. 把两个名称换成 `invoice-helper` 和 `invoice-review`。仅看名称无法区分。展示描述后即使能选对，也保留原来的歧义判断。只提建议，既有技能不自动改名。
3. 仅显示目录、答案中提到技能或答对题目，均不能确认本轮加载。确认加载后仍须检查结论和授权边界。缺少完整记录时不能判为未读。
4. 核对公开安装包的七个文件与源码、两份入门页和中英文手册。真实安装、任务运行和权限验证单独记录。

## 可复现的离线检查

按发布工作流构建 ZIP。设置 `ETS_RELEASE_ZIP` 指向该文件，运行 `python3 -B -m unittest discover -s tests`。69 项离线检查通过，未跳过。使用两套 Python 环境构建的安装包均为 38,491 字节，摘要一致。`python3 -B tests/check_release.py` 配合该 ZIP 仍会报告九项原生验收缺失。

These are design and package checks. The nine host checks remain open. There is no measured change in automatic selection. The two limited experiments retain their prior scope.
