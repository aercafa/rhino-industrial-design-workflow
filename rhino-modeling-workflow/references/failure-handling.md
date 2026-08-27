# Failure Handling

## Script Too Large Or Generation Fails

- Split scripts into smaller modules or staged generators.
- Generate geometry in phases: preflight, curves, primary surfaces, details, validation.
- Avoid one huge patch/write when the environment has shown write failures.
- If a failed write leaves a 0-byte file, delete it or use a new shorter filename before retrying.

## Disk Space Or Temp Failures

If C drive or Temp is full:

- check available filesystem space first
- set `TEMP` and `TMP` to a writable project drive such as F
- write outputs directly to the project folder
- postpone installation into `C:\Users\...\.codex\skills` until space is available

## Rhino / rhino3dm API Defaults

Do not rely on default construction planes or axes.

Common traps:

- circles may default to XY plane
- cylinders may default to Z axis
- text/annotation objects may appear if labels are generated inside Rhino
- unsupported Rhino operations in `rhino3dm` require Rhino.exe scripting or manual handoff

Always verify bounding boxes and object types after writing a file.

## Model Drift And Misalignment

If parts drift or multi-angle views disagree:

- stop adding detail
- re-establish local origin and axes
- rebuild from the main OD/section/axis relationship
- hide or delete reasoning lines from visible layers
- use group-local coordinates and then place the group globally

## Curves Look Smooth But Are Not Editable

If curves are segmented or overly dense:

- replace sampled polylines with true NURBS
- use fewer control points and mathematical tangents/vectors
- store optional construction aids on hidden layers
- prioritize editable control structure over visual smoothness
