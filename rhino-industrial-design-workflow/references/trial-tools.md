# 可选工具 · 对照清单与项目记录

在技能根目录调用 scripts/design_trials.py，仅依赖 Python 标准库。项目已有参数表或决策日志时优先沿用。以下为虚构的工具输入示例，数值不作为设计标准。

## 生成对照清单

```json
{
  "question": "旋钮直径与轴距组合如何影响边缘间距？",
  "baseline": "demo-01",
  "compare": "保持相同旋钮与轴线关系，按毫米计算边缘间距，再核实装配",
  "fixed": {"count": 2},
  "variables": {
    "diameter": {"base": 24, "levels": [28], "unit": "mm", "bounds": [22, 30]},
    "pitch": {"base": 40, "levels": [42], "unit": "mm"}
  },
  "pairs": [["diameter", "pitch"]],
  "budget": 4
}
```

`python scripts/design_trials.py plan experiment.json`

输入独立数值变量。首行是基线，然后逐个改变变量，仅对明确列入 pairs 的变量交叉取值，其他保持基线。budget 包含基线，超出则报错，不截掉对照组。只检查独立变量的可选 bounds。派生量、耦合约束与几何可行性由项目构造及检查程序负责。工具不启动建模、不对结果排名。

## 记录与检索

```json
{
  "id": "demo-01-gap",
  "version": "demo-01 → demo-02",
  "question": "旋钮外径变化时边缘间距如何变化？",
  "change": "轴距 40 mm 不变，同径旋钮外径 24 → 28 mm",
  "basis": "calculation",
  "evidence": "示例尺寸，间距为轴距减外径",
  "result": "边缘间距 16 → 12 mm",
  "limits": "同一平面、平行轴、等直径圆柱。未验证手部操作。"
}
```

```text
python scripts/design_trials.py add decision.json --ledger project/decisions.jsonl
python scripts/design_trials.py find 旋钮 --ledger project/decisions.jsonl
```

使用已有项目目录，串行追加。basis 取 proposal 建议、decision 决策、calculation 计算、inspection 检查、test 试验或 preference 偏好。用同一 ID 重试相同内容不会重复写入。修订用新 ID 并填 revises 指向旧 ID。检索连带返回相关修订。记录版本与可追溯证据，工具不验证陈述真伪。
