# Rhino 工业设计建模与迭代

从 [SKILL.md](SKILL.md) 开始。按任务选用[规则几何](references/block-brep-workflow.md)、[复杂曲面](references/curved-surface-workflow.md)、[几何检查](references/validation-checklist.md)或[局部修改](references/product-model-iteration.md)。

比较变体时使用[设计实验](references/design-experiments.md)和[对照清单](references/trial-tools.md)。多轮任务可查[增量规划](references/iteration-operations.md)与[经验记录](references/design-decisions.md)。

在支持技能的环境中调用 `$rhino-industrial-design-workflow`。只读检查可执行 `python scripts/inspect_3dm.py model.3dm --details`，需要 rhino3dm。其他三个脚本仅使用 Python 标准库。
