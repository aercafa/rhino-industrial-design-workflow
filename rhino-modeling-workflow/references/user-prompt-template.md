# User Prompt Template

When starting a Rhino modeling request, ask the user for the smallest high-impact information set that prevents wrong geometry.

## Basic Task

- What is the model purpose: concept, structure white model, engineering reconstruction, surface prep, installation scene, or electronics layout?
- What output do you need: `.3dm`, STEP, SVG, screenshots, report?
- What precision is required: approximate, dimensioned, or production/reference accurate?
- What structures must be modeled?
- What structures can be simplified or ignored?

## Dimensions

- Overall OD: width/length x height x depth/thickness
- Display AA or visible opening if relevant
- glass/metal/frame OD if relevant
- hole diameters and center distances
- R values/chamfers
- mounting angle, height, or datum

## Input Material

- Is the source text only, single image, multi-image, CAD drawing, STEP, or existing Rhino model?
- If image-only: provide at least one true measurement and, if possible, front/top/side/back views.
- If CAD/DWG/STEP: specify which details to ignore.

## Coordinate And Scene

- What is the front direction?
- Where is origin?
- For scenes, where is each local origin?
- What is ground/wall/table datum?
- How should multiple groups be arranged?

## Output Verification

Ask explicitly if needed:

- verify no Mesh
- verify no Rhino text objects
- verify units and key dimensions
- provide object counts and validation report
- copy outputs to a target folder
