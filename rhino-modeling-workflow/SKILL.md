---
name: rhino-modeling-workflow
description: Guide AI-assisted Rhino modeling tasks, choosing between preflight clarification, image-to-three-view NURBS curve preparation, and drawing-driven Brep/polysurface modeling. Use for Rhino, 3DM, NURBS, G2/G3 surfaces, CAD/STEP reconstruction, installation scenes, and product/terminal modeling.
metadata:
  short-description: Rhino modeling workflow guardrails
---

# Rhino Modeling Workflow

Use this skill when a task asks Codex to plan, generate, inspect, repair, or review Rhino/3DM models, especially product shells, touch terminals, installation scenes, electronics trays, Brep/polysurface structures, or complex NURBS surface prep.

## First: Classify The Input

Before modeling, determine what the user actually supplied:

- **Text-only request:** extract goal, model use, output format, known dimensions, required/ignored structures, precision level, and target folder. Read [references/preflight-decision.md](references/preflight-decision.md).
- **Single perspective image:** treat it as concept/reference only. Ask for at least one real dimension and missing views before claiming accuracy. Use it to infer a three-view draft, not an engineering model.
- **Multiple images or generated views:** use them to triangulate views, but still require at least one measured size baseline for scale.
- **DWG/DXF/STEP/STP/dimensioned drawings:** enter drawing-driven reconstruction. Prefer dimensions and coordinate baselines over visual matching. Read [references/block-brep-workflow.md](references/block-brep-workflow.md).
- **Existing Rhino model:** inspect units, layers, object types, bounding boxes, far-away objects, Mesh/Text counts, and local coordinate logic before editing or rebuilding.

## Tool Choice

Default to **CLI + Python/rhino3dm** for repeatable `.3dm`, SVG, and Markdown output that can be validated after generation. Read [references/tooling-workflow.md](references/tooling-workflow.md) before choosing Rhino.exe, Computer Use, or an MCP/plugin workflow.

## Modeling Route

- **Complex G2/G3, Class-A-like, shell, egg/large continuous surface, or organic NURBS work:** do not promise final G2/G3 quality. Prepare clean three views, core NURBS interpolation/control curves, section curves, axes, and handoff notes. Read [references/curved-surface-workflow.md](references/curved-surface-workflow.md).
- **Blocky, straight-line, sheet-metal, enclosure, bracket, table, wall, scene, or drawing-based structure:** build coordinate-driven Brep/Surface/Polysurface models. Prioritize local origins, exact OD/AA/thickness/hole data, and validation. Read [references/block-brep-workflow.md](references/block-brep-workflow.md).

## Non-Negotiable Guardrails

- Do not treat a single perspective/render/generative image as an engineering drawing.
- Ask high-impact questions before modeling when dimensions, orientation, backside, thickness, installation baseline, or required detail level are missing.
- Put assumptions in the report and object/layer names; do not hide guesses inside geometry.
- Avoid Mesh for regular shells, sheet metal, brackets, glass, cabinets, and terminals unless the user explicitly asks for mesh.
- Do not put Rhino Text/TextDot/Annotation objects in generated models unless explicitly requested; use filenames, layers, object names, SVG, and Markdown for labels.
- For multi-scene models, each scene/group must have a local origin. Arrange scenes by moving group origins, not by scattering parts in global space.
- Validate every generated 3DM. Read [references/validation-checklist.md](references/validation-checklist.md).
- If generation fails, handle script size, disk space, API defaults, and Rhino direction issues using [references/failure-handling.md](references/failure-handling.md).

## User Intake Template

When the user is starting a new modeling task and the input is underspecified, ask using [references/user-prompt-template.md](references/user-prompt-template.md). Keep questions few but high-impact; communication is often the best modeling tool.
