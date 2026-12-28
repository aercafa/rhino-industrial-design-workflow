# Rhino 工业设计建模与迭代

**Rhino Industrial Design Workflow** 是面向产品设计师和工业设计团队的 AI 建模技能。从草图、尺寸图或已有 3DM 出发，保留关键约束，生成可编辑的几何，比较方案并复核交付件。

[安装](#安装) · [试跑一个实验](#试跑一个实验) · [工作流入口](rhino-industrial-design-workflow/SKILL.md) · [脚本与边界](#脚本与边界)

> 已有一个鼠标上壳，底部接口和按键位置已经冻结。现在要判断背峰后移 4 mm 是否改善侧面轮廓。
>
> 工作流会保留原版，先对照相同尺度下的侧轮廓与关键截面，复查相邻曲面和接口。只需要看轮廓时，可以省去整套材质渲染。

## 核心亮点

| 设计任务 | 工作流如何处理 |
| --- | --- |
| 从参考图起步 | 区分准确复原、局部优化与提取灵感，标明无法由透视图确定的尺寸 |
| 深化产品造型 | 保留可编辑轮廓和主截面，复杂曲面按拓扑、接缝和高光走势检查 |
| 做系列变体 | 分开冻结输入、独立参数与派生尺寸，先回代已知版本，再试边界组合 |
| 比较方案 | 设置基线、控制变量、选择需要交叉比较的因素，限制样本数量 |
| 局部修改和出图 | 依据依赖关系复用未变结果。只改侧视相机时，可单独规划侧视图 |
| 复核与积累经验 | 回读 3DM，区分源件异常与新增问题。保留决策依据、适用条件和后续修订 |

## 安装

下载仓库 ZIP 并解压，或克隆仓库。

```sh
git clone https://github.com/aercafa/rhino-industrial-design-workflow.git
cd rhino-industrial-design-workflow
```

将仓库里的 **[rhino-industrial-design-workflow](rhino-industrial-design-workflow/) 内层目录**完整复制到对应位置。安装后应直接看到该目录下的 `SKILL.md`、`agents/`、`references/` 和 `scripts/`。

| 环境 | 目标目录示例 |
| --- | --- |
| Codex | `~/.codex/skills/rhino-industrial-design-workflow/` |
| Hermes | `$HERMES_HOME/skills/rhino-industrial-design-workflow/` |
| Antigravity 项目 | `<项目根目录>/.agents/skills/rhino-industrial-design-workflow/` |

在新会话中选择技能。支持显式调用的环境可输入 `$rhino-industrial-design-workflow`。实际几何操作需要宿主具备相应工具，复杂曲面构建、布尔及原生分析可能需要 Rhino 或 RhinoCommon。

从旧版 `rhino-modeling-workflow` 升级时，先备份手工改动，将旧目录移出技能搜索范围，并更新项目中的旧路径和调用名。已有 Git 克隆可在仓库内执行以下命令。

```sh
git remote set-url origin https://github.com/aercafa/rhino-industrial-design-workflow.git
git pull --ff-only
```

## 如何使用

把相关模型、图纸或参考图交给助手，说明要改变的部分、必须保留的约束和希望得到的成果。以下提示可以直接改用。

**从图片建立可编辑模型**

> 用 $rhino-industrial-design-workflow 根据这两张参考图建立手持控制器外壳，已知总长 165 mm。保留抓握段轮廓，区分实测与推测尺寸，交付带主截面的 3DM。

**比较已有产品的变体**

> 用 $rhino-industrial-design-workflow 在源模型副本上比较端板长度。冻结屏幕、安装孔和支撑，控制在三个方案以内。给同尺度正视图和一张关键剖面，列出发现的干涉与未验证项。

**只更新一项成果**

> 用 $rhino-industrial-design-workflow 将外观涂层改成深灰哑光。几何、贴图与布光保持不变，只出一张原机位效果图。

## 试跑一个实验

只需 Python 3，以下命令均从**仓库根目录**运行。[旋钮示例](examples/knobs.json)使用两个相同圆柱旋钮，考察直径和轴距如何影响边缘间距。

```sh
python rhino-industrial-design-workflow/scripts/design_trials.py plan examples/knobs.json
```

命令输出四组参数和相对基线的变化量。下表最后一列按「轴距 − 直径」计算，便于核对。

| 组合 | 直径 mm | 轴距 mm | 边缘间距 mm |
| --- | ---: | ---: | ---: |
| 基线 | 24 | 40 | 16 |
| 只改直径 | 28 | 40 | 12 |
| 只改轴距 | 24 | 42 | 18 |
| 同时改变 | 28 | 42 | 14 |

删除示例中的 `pairs` 字段，只保留前三组。将原配置的 `budget` 降到 3，工具会提示超出预算。清单用来规划对照，实际装配和操作舒适度仍需单独验证。

## 脚本与边界

| 工具 | 用途 | 说明 |
| --- | --- | --- |
| [inspect_3dm.py](rhino-industrial-design-workflow/scripts/inspect_3dm.py) | 只读检查单位、图层、块实例、几何类型与有效性 | [检查范围](rhino-industrial-design-workflow/references/validation-checklist.md) |
| [design_trials.py](rhino-industrial-design-workflow/scripts/design_trials.py) | 生成对照清单，追加和检索项目决策 | [输入示例](rhino-industrial-design-workflow/references/trial-tools.md) |
| [iteration_plan.py](rhino-industrial-design-workflow/scripts/iteration_plan.py) | 通过内容签名列出需要更新的节点，支持单视图目标 | [规划与记录](rhino-industrial-design-workflow/references/iteration-operations.md) |
| [audit_render_logs.py](rhino-industrial-design-workflow/scripts/audit_render_logs.py) | 从 Blender 日志统计 PNG 保存事件和已报告时间 | [日志口径](rhino-industrial-design-workflow/references/iteration-operations.md#阶段复盘) |

仅 3DM 检查脚本依赖 `rhino3dm`。使用时将 `model.3dm` 换成实际文件路径。

```sh
python -m pip install rhino3dm
python rhino-industrial-design-workflow/scripts/inspect_3dm.py model.3dm --details
```

退出码 `0` 表示基础读取和有效性检查无报警，`1` 表示读取或遍历失败，`2` 表示有无效或无法检查的几何。包围盒用于粗筛。精确碰撞、连续性、制造公差和实物表现需要对应检查。增量规划工具不会自动启动 CAD 或渲染器。

## 深入阅读

[曲面深化](rhino-industrial-design-workflow/references/curved-surface-workflow.md) · [设计实验与参数化复用](rhino-industrial-design-workflow/references/design-experiments.md) · [增量迭代](rhino-industrial-design-workflow/references/product-model-iteration.md) · [项目经验](rhino-industrial-design-workflow/references/design-decisions.md)
