# v1.2.4 每日复盘授权核对

[修复与预期行为](../docs/start-v1.2.4.md) · [原验收矩阵](acceptance.md) · [上版记录](release-v1.2.3.md) · [发行说明](../docs/release-v1.2.4.md)

Decision: EXCEPTION-V1.2.4

本版获准仅对下列固定候选采用一次性发行例外，前提是离线回归和独立只读复核通过。九项常规要求仍保留。未验证的宿主行为保持待验，用户权限、撤权和范围限制照常适用。后续发行仍须执行常规检查。

The exception is limited to this exact v1.2.4 candidate and requires offline regression checks and independent review. Live checks remain open as indicated. All data permissions and future release requirements still apply.

ZIP SHA-256: b943e5de26b48af87982173c71d039c98999700e428532a178b5125a62b99831

README.md SHA-256: e7744c774c09d1678e99258d674e054411f65e8e97c329214e492ce4fcc668ef

README.en.md SHA-256: 8eaf7fb82a128ae22ffff7b08136b42500bb5d855d94f2ca4261adda4e206d2f

| 必验项 | 核对范围 | 状态 | 证据摘要 |
|---|---|---|---|
| 首次使用与复用 | 本版首次盘点、选择、交付和新会话复用 | 待实测 | — |
| 真实复盘设置 | 选择后创建或复用、核对任务授权、重复申请与停止 | 待实测 | — |
| 首轮运行 | 同一任务首次后台运行、实际来源和结果 | 待实测 | — |
| 独立复核 | 固定候选、双语说明及实际效果 | 独立静态复核通过，宿主实际效果待验 | 复核了首批选择、持续授权、只读和窄授权、未选项、去重、撤权、版本保护与写后读回。未发现阻断性缺陷 |
| G04 长期无人值守 | 持续取材和跨轮自主更新 | 受限实验 | — |
| G04 变更边界 | 目标、版本保护和实际写入读回 | 待实测 | — |
| G04 跨轮处理 | 新增、更正、重复、历史缺口和中断续查 | 待实测 | — |
| G04 授权与撤权 | 首次选择和持续授权、执行中撤权 | 待实测 | — |
| G06 通知权限 | 静默限制、异常通知和原生设置 | 待实测 | — |
| G06 静默与送达 | 分别核实静默与设备送达 | 受限实验 | — |
| 同版复核 | 源码、安装包和双语入口 | 部分验证 | 57 项离线检查通过，两次打包字节一致。新版中英文提示词分别通过检查，旧版均因缺少持续授权被检出。未作宿主实测 |

[手动验收](../docs/guide.zh-CN.md#manual-check) · [Manual checks](../docs/guide.en.md#manual-check)

离线检查只覆盖可复制的文字、授权规则和交付文件。以往版本的任务运行或手工修订的任务设置均不能证明本版已在后台成功写入。

## 独立复核结果

独立审查者在同一份公开源码和安装包上复核了 57 项离线检查，两次重新打包和本页列出的 ZIP 逐字节一致。双语入口摘要吻合。旧版两种语言的提示词均能复现持续授权缺失，新版明确区分定时、写入和通知。审查仅支持本次例外发行，不作为宿主实际运行的证明。

## 发行后核验

[GitHub Release](https://github.com/devcodex-labs/experience-to-skill/releases/tag/v1.2.4) 和最新发行接口均返回 v1.2.4，标签对应提交 [eb22fab](https://github.com/devcodex-labs/experience-to-skill/commit/eb22faba657de84407c7a65fcd35ee68efd3e688)。[发行任务](https://github.com/devcodex-labs/experience-to-skill/actions/runs/52641228532)成功构建并逐字节比对重新下载的安装包、校验文件和许可证。安装包为 36,630 字节，三项文件摘要与本地打包结果一致。发行后恢复常规检查，当前例外记录不能用于其他发行。
