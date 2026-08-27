# Block / Brep / Polysurface Workflow

Use this for regular forms: terminals, kiosks, sheet metal, brackets, electronics trays, tables, walls, cabinets, glass panels, rails, display installations, and CAD drawing reconstruction.

## Core Principle

Start from coordinate, dimension, and assembly logic. Visual similarity comes after the datum structure is correct.

## Drawing-Driven Reconstruction

When DWG/DXF/STEP/STP or dimensioned images are provided:

- confirm units and scale
- extract OD, AA, thickness, opening sizes, hole centers, R values, and mounting datums
- match front/top/side views before modeling
- build main OD and thickness first
- add AA, glass, metal frame, back shell, brackets, holes, and mounting features after the body is stable
- ignore tiny features only when the user permits it

## Scene / Installation Modeling

For scenes with multiple terminal groups:

- establish global axes and ground Z=0
- create a local origin for every scene group
- build each wall/table/cabinet/screen/support relative to its local origin
- arrange groups by moving local origins, not individual parts
- add realistic functional details: rails, handles, brackets, wire slots, inspection doors, supports
- add safe radii where people touch: table corners, island edges, guards, covers

## Electronics / Internal Layout

For electronics trays, back covers, board supports, and internal brackets:

- model PCB size, hole positions, connector sides, cable exits, heat sources, insulation, grounding, and service direction
- separate power, signal, backlight, and grounding zones when relevant
- express mounting and maintenance logic, not just board rectangles

## Geometry Preference

- Use Brep/Surface/Polysurface for regular shells and structures.
- Avoid Mesh unless the input is scan data or the user requests mesh.
- Keep auxiliary lines hidden or separate.
- Use object/layer names rather than in-model text.

## Output Expectations

Include a validation report with unit, object type counts, Mesh/Text counts, layer summary, key dimensions, and any assumptions.
