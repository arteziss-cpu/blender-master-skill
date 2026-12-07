# Optional TRELLIS route

TRELLIS is an image-to-3D generator. It can supply an initial shape; Blender and the skill handle the inspected reconstruction and handoff.

## The tested runtime

The examples used a separately installed **trellis.cpp / TRELLIS.2** local runtime with GGUF model files. The binary SHA-256 recorded in both generation records is:

`6c0da69fbb1f4e853082bc5292a1099d501d42b61604362468fb85badf2790b0`

| Example base | Resolution | Seed | Steps |
|---|---:|---:|---:|
| Character base | 512 | 42 | 12 |
| Dragon base | 512 | 7 | 20 |
| New chest / barrel / crystal | 512 | 42 | 20 |
| New Rubin, selected RGB input | 512 | 42 | 24 |

A dragon seed-42/12-step attempt was rejected before selecting the seed-7 base. Settings alone do not make the initial bad attempt a baseline of the finished asset.

The first two rows describe historical development examples. The current six-example collection is in the [showcase](showcase.md). The first new Rubin attempt with an RGBA input produced a flat card and was rejected; a separate RGB-input generation supplied the selected volumetric base. Other failed generation trials remain outside this reviewed release. Runtime success does not guarantee useful volume or likeness.

The test machine used an RTX 3070 Ti with 8 GB VRAM and the local C++ runtime. This is evidence about those recorded jobs, not a general hardware requirement or support promise. Runtime binary, weights, dependency installers and paid-provider credentials are not included in this repository.

## Installation boundary

Use the chosen runtime's own documentation:

- [trellis.cpp source and installation](https://github.com/pwilkin/trellis.cpp)
- [Microsoft TRELLIS.2 reference implementation](https://github.com/microsoft/TRELLIS.2)

These are different implementations with different requirements. The Microsoft reference repository documents its own Linux/GPU setup; do not use the 8 GB local test as proof that this official installation will run on the same machine. Consult its current requirements rather than treating this skill as an installer.

No generic TRELLIS connector is shipped here. Codex must discover an actually available runtime/provider and record the exact executable or service version and returned asset. Do not invent a tool call from this document.

## What Blender changed

For the current hybrid Rubin: preserved the raw base, refined surface response, retained the inferred tail separately and constructed the body/paired anatomy through an explicit Mirror plane. Added 1674 shallow geometric skin shields plus fine normal detail. Coverage and attachment remain uneven; facial and claw forms still differ from the sheet.

For the earlier hybrid Cyber Hero: corrected color regions, face border, eye size, emissive crowns, headphone layers, cuffs, pocket details, belt and leg modules. Existing character appearance was not edited for this release; only new camera orbits were prepared.

For chest/barrel, removed generated background skirts and refined wood/metal response; the chest also received new lower rails and a rebuilt ruby. The crystal received a registered fracture-emission atlas. All current previews rotate the actual reimported GLB, and remaining defects are listed in the showcase.

The skill does not simply apply a filter to a rendered image. It works on editable scene components and validates a real exported model.

## What is not established

Single-view generation cannot determine an unseen back exactly. Base texture lighting may be baked into color, symbols can blur, topology may be defective, and cleaner shading may hide a worse silhouette. All need separate inspection.

For a paid service, establish the actual price and spending permission before submitting. No paid service was used in these examples.
