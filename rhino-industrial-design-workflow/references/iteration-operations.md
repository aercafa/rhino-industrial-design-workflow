# 可选工具 · 增量规划与渲染日志

两个脚本都只需 Python 标准库。命令从技能目录运行，示例使用项目路径。规划器只读签名、列出依赖或记录结果，建模、检查和出图仍由项目工具执行。

## 配置

将下面示例按实际资源改为项目内的 iteration.json。相机、光照、材质、检查阈值、生成脚本或工具版本只放入使用它的节点。可追踪的文件放 inputs，其他影响结果的设置用 recipe 记录。

```json
{
  "inputs": {
    "part": "source/part.3dm",
    "shape": "params/shape.json",
    "finish": "params/finish.json",
    "builder": "scripts/build.py",
    "check": "scripts/check.py",
    "studio": "studio/light.blend",
    "front": "views/front.json",
    "side": "views/side.json"
  },
  "nodes": {
    "body": {"deps": ["part", "shape", "builder"], "outputs": ["build/body.3dm"]},
    "fit": {"deps": ["body", "check"], "outputs": ["build/fit.json"]},
    "preview": {"deps": ["body", "front", "finish", "studio"], "modes": ["draft"], "outputs": ["draft/front.png"]},
    "front_render": {"deps": ["body", "fit", "front", "finish", "studio"], "modes": ["release"], "outputs": ["release/front.png"]},
    "side_render": {"deps": ["body", "fit", "side", "finish", "studio"], "modes": ["release"], "outputs": ["release/side.png"]}
  }
}
```

```text
python scripts/iteration_plan.py plan --spec project/iteration.json --state project/build/state.json --mode release --node front_render
python scripts/iteration_plan.py record --spec project/iteration.json --state project/build/state.json --node body
```

- plan 默认 draft。按需重复 --node 选同一模式的多个目标，自动包含上游并去重。省略目标时规划该模式全部节点。只计算所选分支的内容签名。
- 按返回顺序处理 dirty 项。先核对已有文件，尤其是未登记、缺失或手改的输出。检查成功后才逐个 record，按上游到下游串行记录。脚本无法判断输出是否真的重新生成或符合要求。已有手改件另存保护或改为输入。保持状态文件与项目匹配。
- 输入、输出相对配置目录，不越界、不重叠；状态文件放在输入和输出之外。只签名相关文件或小目录，外部大资源可引用项目内已核实的版本清单。已有等效工作流时直接复用。

## 阶段复盘

```text
python scripts/audit_render_logs.py project/logs --glob "*.log" --glob "log*.txt" --csv project/review/events.csv
```

默认递归查找指定目录内的 *.log。仅统计 Blender 日志中可识别的 PNG 保存事件与对应时间，其他工具按其记录复核。保留旧目录分组和 motion.log 分类。重复文件名可能来自不同视图、试稿或必要修正。日志缺失、覆盖或计时不匹配时注明范围，不据此估算总耗时、费用或 token。
