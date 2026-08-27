# Validation Checklist

Validate every generated or modified Rhino file before reporting completion.

## File-Level Checks

- Unit system is correct, usually millimeters.
- Output path and filename match the request.
- No accidental temporary files are delivered as final.
- If copied to archive/project folders, reopen the copied file too when risk is high.

## Object Checks

Count and report:

- Curve
- Surface
- Brep/Polysurface
- Mesh
- Annotation/Text/TextDot

Expected defaults:

- Mesh count should be 0 for regular industrial/product/scene models unless explicitly requested.
- Text-like object count should be 0 unless user explicitly requested Rhino text.
- Curved-surface prep curves should be real NURBS where editability matters; check for PolylineCurve if the user complained about segmented curves.

## Spatial Checks

- Bounding boxes match expected size range.
- No objects are far away from the intended model or group origin.
- Multi-scene groups each have a local origin and reasonable spacing.
- Circular sections and cylinders are in the intended plane/axis.
- Screens, walls, tables, rails, brackets, and ports face the expected direction.

## Modeling Checks

- Required dimensions are represented or listed as assumptions.
- OD, AA, thickness, openings, hole centers, and R values are checked when data exists.
- Hidden layers contain only optional guides, not essential geometry.
- Surface UV/control counts are reasonable for the stage.
- Small details are not added before the main body is approved unless the task is an engineering reconstruction.

## Report

Summarize what was created, what was assumed, what was verified, and what remains for manual Rhino work.
