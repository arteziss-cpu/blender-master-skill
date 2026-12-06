# Surface appearance: gloss, layers, contrast and shadows
Read when the reference depends on shine, texture layers, wetness, glass, translucent surfaces, complex reflections or exact color.

## Diagnose before tuning
For each material region record likely family, base color, roughness pattern, metallic/transmission/coat, microstructure scale, light direction/size, contact shadows and uncertainty. Track camera/view transform/exposure with the reference comparison.
Separate four causes: wrong shape/normals; wrong shader; wrong illumination/environment; wrong color encoding/display. Never compensate incorrect geometry with a shiny shader or paint a cast shadow permanently into albedo.
A single photograph cannot uniquely identify these parameters. Obtain the closest supported reconstruction across available views, and state remaining ambiguity.

## Working surface families
Starting values below are independent test presets, not measured reconstructions or fixed art rules. Tune through controlled swatches on the actual curved geometry.
| Observed surface | Construction | Inspection |
|---|---|---|
| Glossy plastic / polished creature tail | Nonmetallic base, roughness initially 0.15–0.30; optional coat 0.3–0.7, coat roughness 0.08–0.20 | Broad stripe reflections follow the tail; saturated base remains visible outside highlights |
| Wet stone / glazed surface | Separate spatial wetness mask; darker base where justified, lower roughness and optional coat | Dry and wet regions remain legible; no uniform metallic stone |
| Brushed metal | Metallic material, anisotropic response where supported, directional normal/tangent detail | Reflection direction follows brush orientation; verify exporter/runtime support |
| Skin / wax / petals | Scale-aware subsurface/transmission when supported, subtle roughness variation | Backlit thickness and silhouette; avoid opaque painted patches or waxy over-scattering |
| Fabric / fur | Appropriate roughness/sheen, geometry/cards for visible fibers | Grazing response, alpha sorting and contact; never replace body shape with noise |
| Glass / resin | Transmission, IOR and physically meaningful thickness, controlled environment | Refraction, absorption where needed, thin/thick distinction and target engine limitations |
| Painted marks / layered dirt | UV/decal masks with separate color and roughness effects | Exact outline and placement; conform without floating or z-fighting |

For glossy red scales, keep dielectric scales nonmetallic unless the reference supports metal. Make scale curvature and overlap shallow enough for the intended highlight flow. A smooth tail and raised scales have different normal fields; tune their roughness independently. Micro-bump must not break a broad continuous highlight into glitter unless shown in the reference.

## Controlled light experiments
Use the same pose/camera and neutral exposure for every A/B pair.
1. A broad rectangular light reveals overall curvature; a narrow strip reveals waviness, bad joins and pinching.
2. Move the reflection source rather than increasing emission. A dark world without reflected light can make polished material look black.
3. Compare roughness while keeping base color/light fixed; compare coat while keeping base roughness fixed.
4. Judge color away from clipped highlights and deep shadows. If the region is too dark, inspect linear color, exposure and light before choosing a new hue.
5. Vary light size to distinguish soft shadows from blurred texture. Ground contact, ambient occlusion, cast shadow and pigment are separate effects.
6. Once diagnostics pass, reproduce the reference's lighting direction, size and contrast. A dramatic beauty setup is not the neutral validation setup.

Sampled sRGB image colors must be converted to scene-linear before direct numeric BSDF assignment; preserve color spaces when loading images. Color maps normally use color management; roughness/metallic/normal/AO/height data normally use Non-Color. Check tangent-space normal convention and UVs; avoid applying gamma twice.
AgX, Standard and Khronos PBR Neutral serve different display needs. Record the selected transform; do not prescribe one for all tasks. Do not bake highlight/shadow into base color merely to match one camera when the asset must rotate.

## Emissive identity features and visible glow

Use when the reference depends on luminous eyes, symbols, rims or insets. Compare three separate properties: the emitter's footprint/fill/stroke thickness, its HDR color/intensity, and the visible glow around it. A thin emissive outline is not equivalent to a broad filled luminous mark. A cyan base color or connected Emission socket is not evidence that the rendered feature glows.

Keep individual color regions in nested accents: luminous core/mark, colored disk, luminous rim and dark housing may need distinct masks/materials. Match their measured relative widths before increasing strength. Inspect close-ups at fixed exposure and a representative viewing distance, with glow disabled for emitter boundaries and with the supported compositor/runtime glow enabled for the final appearance. Preserve readable core color and adjacent dark/white parts rather than clipping the whole feature white.

Blender presentation glow and target-engine glow are separate results. Retain export-compatible emitter data; verify glow in the actual target renderer before claiming runtime parity. Do not bake a camera-dependent glow halo or light spill permanently into base color to imitate one image. Record untested runtime glow as unverified.

## Tools
- scripts/surface_toolkit.py: new Principled materials with independent coat roughness; refuses to overwrite existing materials. Numeric base_color is linear RGBA.
- `blender -b asset.blend --python-exit-code 1 --python scripts/surface_toolkit.py -- --collection ASSET_Name --output appearance_audit.json`: read-only inventory of shader inputs, upstream images/color spaces and scene display settings. Linked socket defaults are not evaluated shader outputs. Warnings require graph review; disconnected and nested nodes are included. Data flow across group interfaces is not evaluated and is explicitly flagged for review.
- `blender -b --factory-startup --python-exit-code 1 --python examples/surface_lab.py -- --output-dir <new-directory>`: reproducible matte/gloss/coat samples on curved tubes. Diagnostic example only; it does not reconstruct the user's asset.
The audit never declares artistic PASS. Inspect neutral, strip-light and reference-matched views.

## Export
Use glTF-compatible maps/nodes and validate supported material extensions in the actual engine. Procedural layers, anisotropy, coat, transmission and subsurface may not round-trip identically. Bake supported appearance components to UV maps; preserve a richer editable Blender source. Re-import GLB and compare under comparable light, then check the game engine separately. Do not describe beauty-render parity as verified without that comparison.
