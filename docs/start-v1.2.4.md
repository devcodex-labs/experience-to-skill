# 每日复盘怎样处理新经验

[复制启动提示词](../README.md#quick-start) · [权限设置](guide.zh-CN.md#permissions) · [版本说明](release-v1.2.4.md) · [验收记录](../tests/release-v1.2.4.md)

## 这次解决什么问题

上一版提示词指定了什么时候复盘、什么时候通知，却没有写清允许任务保存和修改什么。哪怕用户确认了首批全部技能，任务也可能只发建议。新版把后续授权写进同一段可复制的请求，在首次选择时展示实际目标和影响。

## 按同一个例子检查

| 情况 | 预期结果 |
|---|---|
| 首次只查看清单，或暂缓 | 保持只读，暂不创建或更改任务 |
| 选择其中两项并确认完整请求 | 只处理选中项。核对唯一的每日任务及其私有库、来源、时间、期限和三项操作 |
| 日程已启用，但实际指令仍要求每次确认 | 说明授权未落实，不能报告自动维护已配置 |
| 新批复只改变会议日期 | 有价值且未重复时只保存新事实，原判断方法不变 |
| 纠错表明确认“拟批准”仍在等审批 | 检查实际使用的技能和现有规则，在授权内最小修改并读回，用已批准和待批两个例子复核 |
| 发现独立的合同续签检查方法 | 核对独立技能和插件技能，确认未覆盖、有依据且有授权后创建并核对 |
| 重复材料、缺少历史、撤权或写入冲突 | 重复不写，未知不冒充新增，撤权停止相应操作，冲突只读核查，不盲目重试 |
| 只给建议、只补例、只用预先批准的修改 | 各自保留原限制。安装新版不改变旧任务 |

## Daily review checks

[Start in English](../README.en.md#quick-start) · [Choose permissions](guide.en.md#permissions)

Check the private destination and continuing permissions before confirming the first list. Inspect the task after setup. A missing action or a requirement to approve each edit leaves automatic maintenance unconfirmed. Check the actual first run separately. Test a new fact, a correction, a distinct new method, a duplicate and an uncertain match. Verify the affected writes and the preservation of all unrelated items. Keep narrower grants narrow. These are expected outcomes, not evidence of a background run.
