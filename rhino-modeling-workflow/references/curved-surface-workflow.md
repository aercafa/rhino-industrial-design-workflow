# Curved Surface / Complex NURBS Workflow

Use this for G2/G3-like shells, large continuous surfaces, organic product forms, egg/shell forms, eyewear-like surfaces, and cases where high-quality curvature matters.

## Scope Boundary

Do not promise final G2/G3, G4, Class-A, or production-ready curvature from AI-only generation. The stable AI deliverable is preparation:

- structure understanding
- clean three-view reference
- coordinate system
- low-noise NURBS control curves
- section curves and axes
- control-vector suggestions
- handoff notes for manual Rhino continuation

## Recommended Flow

1. Understand parts and surfaces: body, cap, seam, transparent part, buttons, ports, cable exits, underside, mounting surfaces.
2. Create or infer front/top/side/end views. Use generated orthographic images only as visual references.
3. Establish axes and origin. For products, use X length, Y depth, Z height unless a drawing says otherwise.
4. Create few, meaningful NURBS curves:
   - outer silhouette
   - major section profiles
   - parting lines
   - axes and centerlines
   - interface holes as simple curves
5. Prefer true NURBS curves over dense sampled polylines. Avoid curves that look smooth but have too many points to edit.
6. Compute control points from geometry where possible:
   - straight segment tangents align with the segment direction
   - round-end/stadium controls follow tangent and normal vectors
   - circle/ellipse sections are explicit in the correct plane
   - control handles use radius-proportional offsets
7. Generate only simple low-UV surfaces if useful. Otherwise stop at curve skeleton and handoff.
8. Leave manual continuation to Rhino: `Loft`, `Sweep2`, `NetworkSrf`, `Rebuild`, `MatchSrf`, `MoveUVN`, `Zebra`, `CurvatureGraph`.

## Avoid

- Do not use dense polyline sampling for core curves.
- Do not build all reasoning lines into the model.
- Do not add ribs, small ports, labels, or texture before silhouette and main surfaces are approved.
- Do not trust default API planes or cylinder axes. Explicitly verify bounding boxes.
- Do not put visual labels into Rhino model space.

## Handoff Output

A good curved-surface prep output includes:

- `.3dm` with named NURBS curves and optional low-UV surfaces
- hidden layer for control vectors and validation axes
- SVG or image sheet for three-view explanation
- Markdown report stating assumptions, scale basis, and manual next steps
