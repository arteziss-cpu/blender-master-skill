# Blender Master Skill

**Create and refine 3D assets in Blender with Codex.**

[Русский](README.ru.md) · [Installation](docs/installation.md) · [Examples](docs/showcase.md) · [Workflow](docs/workflow.md) · [Latest release](https://github.com/arteziss-cpu/blender-master-skill/releases/latest)

Blender Master Skill combines modeling guidance, specialist references and Python tools for reference-based asset creation. It helps Codex build geometry, reconstruct materials and details, inspect multiple views, check meshes and export GLB files.

**MIT-licensed code and documentation · Blender CLI or a compatible bridge**

## Native modeling and generated bases

Use the skill on its own to build directly in Blender, or combine it with an optional TRELLIS-generated starting mesh.

| | Native Blender workflow | TRELLIS + Blender workflow |
|---|---|---|
| Starting point | Geometry authored from reference measurements | A generated 3D base imported into Blender |
| Construction | Meshes, sections, curves, sculpting and procedural tools | Preserve useful volumes and rebuild incorrect parts |
| Finishing | Materials, detail, lighting and visual review | Clean geometry, recreate materials and restore details |
| Delivery | Editable source, previews, technical report and GLB | The same checks, plus preserved generator provenance |

TRELLIS is optional and installed separately. The skill does not include Blender, a generator runtime or model weights.

## Examples

### Cyber Hero

![Cyber Hero: reference, skill only, and TRELLIS plus skill](docs/media/cyber_hero_comparison.jpg)

The native version is built directly in Blender. The hybrid version preserves generated volume and reconstructs the face frame, eyes, color boundaries, clothing details and emissive symbols.

### Cyber Shadow

![Cyber Shadow: reference, skill only, and TRELLIS plus skill](docs/media/cyber_shadow_comparison.jpg)

This second character compares the two original routes under matching model camera and lighting. The TRELLIS route includes Blender repairs; its generated textures and inferred details still need refinement.

These are real saved model renders, not image mockups. The examples show successive development work rather than a universal quality ranking. [Comparison conditions and limitations](docs/showcase.md) are documented separately. The project owner supplied the character references and authorized their publication.

## Get started with Codex

Install the skill as `blender-master` in your user or project `.agents/skills` directory. From the repository root on Windows:

```powershell
.\install_codex.ps1 -Scope user
```

Provide Codex with access to an installed Blender executable, then invoke:

```text
$blender-master Create a stylized creature from this reference using native Blender tools.
Preserve the proportions and palette. Deliver an editable .blend, a static GLB,
four preview views and a technical QA report.
```

For a generated base:

```text
$blender-master Use the available local TRELLIS runtime for the initial shape.
Preserve the raw output, then refine geometry, materials and details in Blender.
Compare raw and finished models under matching camera and lighting conditions.
```

The [installation guide](docs/installation.md) covers project scope, manual installation, Blender access and the optional feedback bridge. Skill locations and invocation follow [OpenAI's documentation](https://learn.chatgpt.com/docs/build-skills).

## What the workflow covers

- Reference measurements, silhouettes, landmarks and component relationships.
- Organic, character, hard-surface, environment and procedural modeling.
- PBR materials, gloss, surface relief, layered colors and emission.
- Multiple-view inspection and focused repair passes.
- Mesh audits, separate export copies and GLB reimport checks.
- Optional local evidence collection and reviewed skill maintenance.

## Requirements and limits

The illustrated assets were created with **Blender 4.5.17 LTS** through its background CLI. The agent needs local execution permissions or a compatible Blender bridge. Regular Python runs host utilities; Blender runs scripts that import `bpy`.

The optional generated bases used **trellis.cpp / TRELLIS.2**. Its installation and hardware requirements are separate from the Microsoft reference implementation; see [TRELLIS setup boundaries](docs/trellis.md).

The examples are static visual prototypes. Rigging, animation, collision, LODs, mobile budgets and target-engine behavior require additional work and validation. Technical QA does not certify exact likeness or game readiness.

## Documentation

| Guide | Contents |
|---|---|
| [Installation](docs/installation.md) | Codex setup, execution routes and first checks |
| [Workflow](docs/workflow.md) | Reference → construction → finishing → review → export |
| [Examples](docs/showcase.md) | Comparison images, provenance and remaining differences |
| [TRELLIS](docs/trellis.md) | Optional generated-base route |
| [Validation](docs/validation.md) | Test, audit and export commands |
| [Troubleshooting](docs/troubleshooting.md) | Common setup, material and export problems |
| [Contributing](CONTRIBUTING.md) | Reproducible issues and focused changes |
| [Security](SECURITY.md) · [Support](SUPPORT.md) | Reporting and assistance |

[Changelog](CHANGELOG.md) · [Release notes](docs/release-notes.md) · [Sources](SOURCES.md) · [License](LICENSE)

This independent project is not affiliated with OpenAI, the Blender Foundation or Microsoft. External applications, weights and demonstration media retain their own terms.
