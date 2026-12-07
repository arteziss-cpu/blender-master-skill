# Blender Master Skill

[English](README.md) · [Русский](README.ru.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md)

**Create and refine 3D assets in Blender with Codex or Claude Code.**

[Русский](README.ru.md) · [Codex setup](docs/installation.md) · [Claude Code setup](docs/claude-code.md) · [Examples and 360°](docs/showcase.md) · [Download models](docs/downloads.md) · [Latest release](https://github.com/arteziss-cpu/blender-master-skill/releases/latest)

Blender Master Skill combines reference-based modeling guidance, specialist references and Python tools. It supports geometry, materials, fine detail, lighting, visual review, mesh audits and GLB export. Blender and optional image-to-3D engines are installed separately.

## Two ways to build

| | Native Blender | TRELLIS + Blender |
|---|---|---|
| Starting point | Geometry authored in Blender from the reference | A separately generated 3D base |
| Work | Sections, meshes, curves, sculpting and procedural detail | Keep useful shape; repair geometry, surfaces and markings |
| Checks | Multi-view critique, details, export and reimport | The same checks, plus raw-base preservation and volume checks |

The skill is the modeling/finishing workflow. TRELLIS is an optional external shape generator, not a bundled engine or a requirement.

## Reviewed examples

![Six actual model comparisons, native Blender and TRELLIS plus Blender,360-degree rotation](docs/media/reviewed/all_six_360.gif)

Each panel rotates an actual exported GLB. In the comparisons below: **reference → native Blender → TRELLIS + Blender**. The owner reviewed this collection and authorized publication on 7 December 2026. Model geometry and appearance were kept as shown during that review.

### Chest

![Chest: reference, native Blender, TRELLIS plus Blender](docs/media/reviewed/chest_comparison.png)

[Watch 360°](docs/media/reviewed/chest_comparison_360.gif) · [GLB download and editable sources](docs/downloads.md#chest)

### Barrel

![Barrel: reference, native Blender, TRELLIS plus Blender](docs/media/reviewed/barrel_comparison.png)

[Watch 360°](docs/media/reviewed/barrel_comparison_360.gif) · [GLB download and editable sources](docs/downloads.md#barrel)

### Crystal

![Crystal: reference, native Blender, TRELLIS plus Blender](docs/media/reviewed/crystal_comparison.png)

[Watch 360°](docs/media/reviewed/crystal_comparison_360.gif) · [GLB download and editable sources](docs/downloads.md#crystal)

### Rubin dragon

![Rubin dragon: reference, native Blender, TRELLIS plus Blender](docs/media/reviewed/rubin_comparison.png)

[Watch 360°](docs/media/reviewed/rubin_comparison_360.gif) · [GLB download and editable sources](docs/downloads.md#rubin)

### Cyber Hero

![Cyber Hero: reference, native Blender, TRELLIS plus Blender](docs/media/reviewed/cyber_hero_comparison.png)

[Watch 360°](docs/media/reviewed/cyber_hero_comparison_360.gif) · [GLB download and editable sources](docs/downloads.md#cyber-hero)

### Cyber Shadow

![Cyber Shadow: reference, native Blender, TRELLIS plus Blender](docs/media/reviewed/cyber_shadow_comparison.png)

[Watch 360°](docs/media/reviewed/cyber_shadow_comparison_360.gif) · [GLB download and editable sources](docs/downloads.md#cyber-shadow)

These are static visual prototypes with visible differences: Rubin's face and scale coverage, learned surface irregularities, simplified wood grain and moss. They are not a controlled benchmark or a claim of 95–100% likeness. [Comparison conditions and limitations](docs/showcase.md) separate visual review, technical QA and target-engine readiness.

## Use with Codex

Install the complete skill as `blender-master` in your user or project `.agents/skills` folder. From this checkout on Windows:

```powershell
.\install_codex.ps1 -Scope user
```

Give Codex a Blender executable and an output folder, then ask:

```text
$blender-master Reconstruct this reference in Blender.
Before modeling, list the proportions, paired parts, colors and small details.
Preserve intentional asymmetry. Build geometry and materials, inspect multiple views,
repair the main differences, and deliver .blend, GLB, close-ups and 360-degree previews.
Check the actual GLB after reimport; list remaining differences.
```

For a hybrid test, explicitly request an available TRELLIS runtime for the initial base, preserve its raw output, then use Blender for repairs and finishing. Verify real body depth before accepting a generated result.

## Use with Claude Code

Copy the complete skill folder into `<project>/.claude/skills/blender-master` or `~/.claude/skills/blender-master`, and invoke `/blender-master`. See the [Claude Code guide](docs/claude-code.md). This is a documented setup route; the illustrated examples were executed through Codex and Blender CLI, not an end-to-end Claude session.

## Details are part of the brief

Version 1.4.5 adds an early detail ledger: reference crop, target part, coverage, scale/density, relief versus color/emission, implementation and export evidence. Scales need coherent overlap and attachment; wood needs directed grain; crystals need clear facets and defined fracture glow. Close-ups and reimport checks must show that these survive finishing. Merely having a red material or a texture node is insufficient.

Paired anatomy uses an explicit mirror plane when the design calls for symmetry. Keep approved asymmetrical tails/poses separate, and verify the pairs in unobscured views and the exported geometry.

## Requirements and limits

- Install Blender separately and provide a permitted CLI or compatible bridge route. Gallery renders used Blender 4.5.17 LTS.
- TRELLIS.2 / trellis.cpp, their runtime and model weights are optional external components with their own requirements and terms; see [TRELLIS](docs/trellis.md).
- Run host utilities with regular Python and Blender scripts with Blender's `bpy` environment.
- Static examples are not rigged or certified for collision, LODs, mobile budgets or Godot. Hybrid meshes retain topology/texture issues requiring further work.
- MIT covers project code/documentation. Demonstration art, model files and renders have [separate rights](THIRD_PARTY_NOTICES.md).

## Documentation

[Installation](docs/installation.md) · [Workflow](docs/workflow.md) · [Examples](docs/showcase.md) · [Downloads](docs/downloads.md) · [Validation](docs/validation.md) · [Troubleshooting](docs/troubleshooting.md) · [Contributing](CONTRIBUTING.md) · [Release notes](docs/release-notes.md)

This independent project is not affiliated with OpenAI, the Blender Foundation or Microsoft.
