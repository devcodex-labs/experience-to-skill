# Experience to Skill v1.2.6

## 只看名称，能选对技能吗？

“核对这张发票的明细加起来是否等于总额”和“查这张发票有没有重复报销”需要不同的检查。新建技能时，先用动作和对象区分 `check-invoice-totals` 与 `detect-duplicate-invoices`。英文描述开头写清主要任务和判断条件，随后说明最容易混淆的例外。

只看名称，依次检查自然提问、同义改写、相邻任务和明确拒用。再看描述与正文，核对适用边界。如果两个名称仍然难以区分，先修改新草稿或复用已有方法。原有技能保留名称、路径和引用。此前确认的译文复制要求仍然有效，复制后的草稿不会因为有人建议发布就自动上架。

这是写作和审查规则。各入口的实际加载、回答是否提及技能和任务质量分开记录。缺少当轮加载证据时记为未知。本版不承诺自动命中率提升，不新增后台任务或扩大权限。

[查看验收状态](https://github.com/devcodex-labs/experience-to-skill/blob/main/tests/release-v1.2.6.md) · [中文指南](https://github.com/devcodex-labs/experience-to-skill/blob/main/docs/guide.zh-CN.md#manual-check)

## Can you pick the right skill by name?

Checking whether invoice lines add up and spotting a duplicate claim require different decisions. New drafts use action-and-object names such as `check-invoice-totals` and `detect-duplicate-invoices`. Start the description with the main task and distinguishing condition, followed by the closest exclusion.

Compare names alone on a request, a paraphrase, a neighboring task and an explicit opt-out. Then inspect the descriptions and instructions. Resolve ties in new drafts or reuse an existing method. Existing names, paths and references stay stable. Earlier decisions still apply. For example, adding translations to a copy keeps it a draft unless publication is approved.

Report actual loading, mentions and task quality separately. Missing load evidence remains unknown. This release makes no claim of improved automatic selection. It adds no background tasks or permissions.

[Verification status](https://github.com/devcodex-labs/experience-to-skill/blob/main/tests/release-v1.2.6.md) · [English guide](https://github.com/devcodex-labs/experience-to-skill/blob/main/docs/guide.en.md#manual-check)
