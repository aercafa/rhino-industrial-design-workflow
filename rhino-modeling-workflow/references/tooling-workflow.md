# Tooling Workflow

## Default: CLI + Python/rhino3dm

Use this first for deterministic generation of `.3dm`, SVG, and Markdown reports. It is best for:

- parameterized models
- drawing-based geometry
- curve skeletons and low-UV surfaces
- validation scripts that reopen the 3DM and count object types
- repeatable outputs saved to a project folder

After generation, always reopen the file with `rhino3dm` or a Rhino script to verify units, object counts, Mesh/Text counts, layer names, and bounding boxes.

## Rhino.exe / Rhino Python

Use Rhino itself when `rhino3dm` cannot do the operation reliably, such as:

- booleans and trims that need Rhino kernel behavior
- fillets/chamfers/joins that must match Rhino results
- `NetworkSrf`, `Sweep2`, `MatchSrf`, `MoveUVN`, Zebra/curvature workflows
- importing DWG/STEP in ways `rhino3dm` cannot inspect completely

Do not close user Rhino windows. If a hidden Rhino process was started only for the task, close it carefully after confirming it is not the user's active document.

## Computer Use

Computer Use is not the default modeling engine. Use it only when UI observation or interaction is genuinely needed:

- inspect Rhino viewport results, layers, selected objects, or error dialogs
- confirm visual problems the API cannot reveal
- operate a Rhino command that has no stable CLI/script equivalent
- recover from UI-only plugin dialogs or Rhino exceptions

Prefer screenshots and targeted UI checks over long manual sessions.

## MCP / Plugins

Use MCP or plugins only when they are actually available and fit the task, such as document sessions, browser research, or future Rhino-control tooling. Do not claim a Rhino MCP exists unless it is callable in the current tool list. If no suitable MCP exists, use CLI/rhino3dm/Rhino.exe and say so when relevant.

## Image Generation

Use image generation when the task benefits from a clean concept reference or orthographic target, especially with single-image product concepts. The generated image is a design reference, not a measured drawing. Convert it into simplified three views and curves only after choosing assumptions.
