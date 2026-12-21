# Rhino Modeling Workflow

面向工业产品外观设计的 Rhino 建模 Skill。可以从文字、参考图、尺寸资料或已有 3DM 开始，把造型意图转成可调整的轮廓、截面与曲面，再回读文件检查结果。

[工作流入口](rhino-modeling-workflow/SKILL.md) · [复杂曲面](rhino-modeling-workflow/references/curved-surface-workflow.md) · [几何验证](rhino-modeling-workflow/references/validation-checklist.md) · [3DM 检查脚本](rhino-modeling-workflow/scripts/inspect_3dm.py)

## 安装

下载或克隆本仓库，将内层 [rhino-modeling-workflow](rhino-modeling-workflow/) 文件夹完整复制到目标工具的技能目录。安装后应能找到 `rhino-modeling-workflow/SKILL.md`，并保留同级的 `references/` 和 `scripts/`。更新前请备份自行修改过的文件。

| 使用环境 | 安装位置示例 |
|---|---|
| Codex | `~/.codex/skills/rhino-modeling-workflow/` |
| Hermes | `$HERMES_HOME/skills/rhino-modeling-workflow/` |
| Antigravity 工作区 | `<项目根目录>/.agents/skills/rhino-modeling-workflow/` |

在新会话中选择技能，或在 Codex 中输入 `$rhino-modeling-workflow`。实际建模需要当前环境具备相应的几何工具。仅阅读工作流无需安装 Python 依赖。

## 试一试

> 用 $rhino-modeling-workflow 优化这份鼠标上壳 3DM。保留底部轮廓，让背峰略微后移，检查侧面是否出现局部鼓包。另存可编辑模型。

工作流在开始时判断一次意图。目标明确就直接执行，关键取舍不清时集中询问，通常 2—3 个问题。后续沿用已确认的条件。

| 参考意图 | 建模重点 |
|---|---|
| 准确 | 以已知尺寸和可证实的形态为准，标明单张透视图无法确定的区域 |
| 优化 | 保护指定特征，在副本上修改，并对照原型检查 |
| 灵感 | 提取比例、体量或转折关系，自主组织新形态 |

没有参考图时，可从文字直接确定造型变量。模型无法看图时，依据尺寸、截面和用户反馈推进，标明未经视觉确认的部分。

## 按需深化

普通任务只读主文件。多方向曲率、复杂交汇或连续性问题再进入[曲面专项](rhino-modeling-workflow/references/curved-surface-workflow.md)，从拓扑、截面和边界入手，分别检查位置、切向与曲率。几何有效性、接缝连续性和视觉品质需要各自的证据。

## 只读检查 3DM

在仓库根目录执行，使用已安装 Python 的环境。

```sh
python -m pip install rhino3dm
python rhino-modeling-workflow/scripts/inspect_3dm.py model.3dm
python rhino-modeling-workflow/scripts/inspect_3dm.py model.3dm --details
```

脚本输出 JSON，报告单位、文档容差、图层数、顶层对象数、沿块引用实际展开的几何类型及异常。加 `--details` 可查看实例路径和保守的世界坐标包围盒。输入文件保持只读。

| 退出码 | 含义 |
|---|---|
| 0 | 基础读取和有效性检查无报警 |
| 1 | 读档或遍历失败 |
| 2 | 存在无效或无法检查的几何对象 |

脚本不检查碰撞、自交、曲率连续性或制造公差。开放设计面是否合格取决于设计目标。涉及装配时还需单独核对接触、间隙和穿透。
