# Optional TRELLIS route

TRELLIS is an image-to-3D generator. It can supply an initial shape; Blender and the skill handle the inspected reconstruction and handoff.

## The tested runtime

The examples used a separately installed **trellis.cpp / TRELLIS.2** local runtime with GGUF model files. The binary SHA-256 recorded in both generation records is:

`6c0da69fbb1f4e853082bc5292a1099d501d42b61604362468fb85badf2790b0`

| Example base | Resolution | Seed | Steps |
|---|---:|---:|---:|
| Character base | 512 | 42 | 12 |
| Dragon base | 512 | 7 | 20 |

A dragon seed-42/12-step attempt was rejected before selecting the seed-7 base. Settings alone do not make the initial bad attempt a baseline of the finished asset.

The test machine used an RTX 3070 Ti with 8 GB VRAM and the local C++ runtime. This is evidence about those recorded jobs, not a general hardware requirement or support promise. Runtime binary, weights, dependency installers and paid-provider credentials are not included in this repository.

## Installation boundary

Use the chosen runtime's own documentation:

- [trellis.cpp source and installation](https://github.com/pwilkin/trellis.cpp)
- [Microsoft TRELLIS.2 reference implementation](https://github.com/microsoft/TRELLIS.2)

These are different implementations with different requirements. The Microsoft reference repository documents its own Linux/GPU setup; do not use the 8 GB local test as proof that this official installation will run on the same machine. Consult its current requirements rather than treating this skill as an installer.

No generic TRELLIS connector is shipped here. Codex must discover an actually available runtime/provider and record the exact executable or service version and returned asset. Do not invent a tool call from this document.

## What Blender changed

For the hybrid dragon: clean reconstructed skin materials, carved nostrils, independent optical eye components, an authored smaller horn, eight new chest shells, 215 fitted closed scale cells and corrected nail colors. The generated proxy remains unchanged in the source scene.

For the hybrid character: clean color ownership, face border, enlarged eyes, filled emissive crowns, headphone layers, sleeve/cuff boundaries, pocket details, belt and leg modules, on the cleaned base from its cleanup stage.

The skill does not simply apply a filter to a rendered image. It works on editable scene components and validates a real exported model.

## What is not established

Single-view generation cannot determine an unseen back exactly. Base texture lighting may be baked into color, symbols can blur, topology may be defective, and cleaner shading may hide a worse silhouette. All need separate inspection.

For a paid service, establish the actual price and spending permission before submitting. No paid service was used in these examples.
