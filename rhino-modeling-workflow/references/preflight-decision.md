# Preflight Decision Guide

Model generation is the last part of the workflow. Most failures happen before scripting: unclear source material, missing dimensions, no coordinate system, or unasked assumptions.

## Determine The User Input Type

### Text-only brief

Extract and confirm:

- model purpose: concept, structure white model, engineering reconstruction, appearance design, installation scene, electronics layout
- output: `.3dm`, STEP, SVG, screenshots, Markdown report
- unit, usually mm
- required structures and allowed omissions
- precision level: approximate, dimensioned, or production/reference accurate
- target folder and naming convention

Ask if any of these change the modeling route.

### Single image

A single perspective image is not enough for accurate shape, depth, backside, thickness, hidden structure, or hole position. Treat it as a concept source only unless the user provides measured dimensions.

Ask for the smallest useful set:

- one true size baseline, such as overall length/width/height or a known port size
- front/side/top/back images or a generated three-view target
- which face is the product front and which direction is up
- whether the task is concept visual, editable Rhino prep, or engineering model
- which structures must be built and which can be ignored

### Multiple photos or generated views

Use them to infer three views and part relationships, but still require a measured scale baseline. Generated three views help reduce perspective ambiguity, but they are still design references, not measured drawings.

### CAD/DWG/STEP/dimensioned drawing

Prefer the drawing over rendered images. Identify:

- units and scale
- OD, AA, thickness, R values, opening sizes, hole diameters, hole centers
- front/back/side view correspondence
- coordinate origin and mounting datum
- which drawing details can be ignored

### Existing Rhino file

Before changing it, inspect:

- file units
- object type counts: Curve, Surface, Brep, Mesh, Annotation/Text
- layer names and visibility
- bounding boxes and far-away geometry
- whether curves are actual NURBS or polyline approximations
- local origins and group positions

## Ask Before Building When Missing

Ask if the answer changes geometry, scale, coordinate logic, or detail level. Do not ask about facts that can be discovered from files.

High-impact questions include:

- What is the real overall size or one reliable measured dimension?
- Is this concept, editable surface prep, or engineering reconstruction?
- Which face is front and what is the product coordinate system?
- For scenes: where is each local origin and what is the ground/wall/table datum?
- Which components are mandatory, and which small features can be ignored?

If the user does not answer but asks to continue, proceed only with clearly stated assumptions.
