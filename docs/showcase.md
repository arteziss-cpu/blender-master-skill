# Reference, native Blender and TRELLIS + Blender

Six owner-reviewed examples, each with a reference and two actual 3D versions. The four new reference tests are chest, barrel, crystal and Rubin. Cyber Hero and Cyber Shadow are earlier saved models, presented with new camera orbits without appearance edits.

## How to read the comparisons

- Left: original artwork crop. Center: native Blender construction. Right: TRELLIS base refined in Blender.
- Each GIF uses 48 actual camera poses around a reimported GLB, a full circle in 4 seconds. Every model is framed to fit its full orbit; framing is not a calibrated pixel-size/proportion benchmark.
- Reference sheets are illustrated and their camera/projection differs from the render. No per-part deformation or image warping was used to conceal model differences.
- TRELLIS received one isolated view, not a multiview reconstruction. Hidden surfaces are inferred. Other reference views informed review.
- The new batch used 1.4.3 helper code and staged 1.4.5 guidance. Earlier character variants come from earlier development; this is not a controlled before/after benchmark of release 1.4.5.

The owner reviewed the collection and authorized public presentation on 7 December 2026. That approval permits publishing these prototypes; it does not imply perfect likeness or engine certification.

## Chest

![Chest: reference, native Blender, TRELLIS plus Blender, actual 360-degree camera orbit](media/reviewed/chest_comparison_360.gif)

Native wood grain and ornament are simplified. Hybrid lock edges remain lumpy with small unwanted holes and baked surface damage; lower rails and the ruby were rebuilt.

[Full reference](media/reviewed/chest_reference.png) · [Still comparison](media/reviewed/chest_comparison.png) · [Downloads](downloads.md#chest)

## Barrel

![Barrel: reference, native Blender, TRELLIS plus Blender, actual 360-degree camera orbit](media/reviewed/barrel_comparison_360.gif)

Both routes have exactly two hoops. Native grain/knots and rivets are regular; hybrid grain is blurred and the trimmed bottom edge is jagged.

[Full reference](media/reviewed/barrel_reference.png) · [Still comparison](media/reviewed/barrel_comparison.png) · [Downloads](downloads.md#barrel)

## Crystal

![Crystal: reference, native Blender, TRELLIS plus Blender, actual 360-degree camera orbit](media/reviewed/crystal_comparison_360.gif)

Native branching glow is a surface color/normal/emission effect, not internal fracture geometry. Hybrid facets remain dented/dark with baked highlights; moss is simplified in both.

[Full reference](media/reviewed/crystal_reference.png) · [Still comparison](media/reviewed/crystal_comparison.png) · [Downloads](downloads.md#crystal)

## Rubin dragon

![Rubin dragon: reference, native Blender, TRELLIS plus Blender, actual 360-degree camera orbit](media/reviewed/rubin_comparison_360.gif)

Both versions are volumetric with two wings. Native scale shields are dense and angular; hybrid coverage/attachment is uneven. The face, eyes, claws and some ornament differ from the sheet. Skin shields are real mesh detail, not just red pigment.

[Full reference](media/reviewed/rubin_reference.png) · [Still comparison](media/reviewed/rubin_comparison.png) · [Downloads](downloads.md#rubin)

## Cyber Hero

![Cyber Hero: reference, native Blender, TRELLIS plus Blender, actual 360-degree camera orbit](media/reviewed/cyber_hero_comparison_360.gif)

Earlier saved variants are shown without appearance edits. The hybrid has repaired face framing, eyes, nested neon details and clothing regions, with inferred surfaces still imperfect.

[Full reference](media/reviewed/cyber_hero_reference.png) · [Still comparison](media/reviewed/cyber_hero_comparison.png) · [Downloads](downloads.md#cyber-hero)

## Cyber Shadow

![Cyber Shadow: reference, native Blender, TRELLIS plus Blender, actual 360-degree camera orbit](media/reviewed/cyber_shadow_comparison_360.gif)

Earlier saved variants are shown without appearance edits. Hood/cape/leg shapes and learned markings differ; the hybrid retains noisy texture and topology.

[Full reference](media/reviewed/cyber_shadow_reference.png) · [Still comparison](media/reviewed/cyber_shadow_comparison.png) · [Downloads](downloads.md#cyber-shadow)

## Technical scope

The eight new exports were audited and reimported: no non-finite coordinates, zero-area mesh errors or missing textures remained in those checks. Native evaluated export copies passed closed-surface QA. Hybrid meshes retain open/nonmanifold topology; separate seam-weld diagnostics are not a certification of production topology. GLB splits vertices at UV/normal seams. Numerical QA does not judge artistic fidelity.

All examples are static prototypes. No rig, collision, LOD, mobile optimization or Godot runtime verification is provided. The remaining differences are kept visible rather than replaced with a percentage of resemblance.

[Machine-readable provenance and counts](media/reviewed/manifest.json) · [Download formats](downloads.md) · [Media rights](../THIRD_PARTY_NOTICES.md)
