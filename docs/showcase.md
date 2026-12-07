# Character gallery

Each comparison shows the owner's reference artwork, a model authored directly in Blender using the skill, and a TRELLIS-generated base refined with the skill. All model images are actual saved Blender renders.

## Cyber Hero

![Cyber Hero: reference, skill only, and TRELLIS plus skill](media/cyber_hero_comparison.jpg)

The native result uses authored meshes, sections and separate details. The hybrid finish restores face framing, eye size, color boundaries, headphone layers, clothing details and emissive symbols while preserving useful generated volumes.

The native example used skill 1.4.1; the later hybrid finish used 1.4.3 and received additional cleanup and detail passes. Cameras and studio presentation differ. This is a historical comparison, not an isolated test of generator quality.

The reference sheet includes several views. The generator received a single front-three-quarter crop; the other views guided Blender review rather than multiview generation. Hair, clothing folds and shoes remain approximate.

## Cyber Shadow

![Cyber Shadow: reference, skill only, and TRELLIS plus skill](media/cyber_shadow_comparison.jpg)

These original A/B results both used skill 1.4.1. The two exported models were rendered at matching model height, camera and lighting. The reference illustration has an approximate drawn perspective.

The TRELLIS route already includes local Blender material/marking repairs. It is not raw output. Generated textures, extra ornaments, cape details and lower-leg colors still differ from the reference. The native version has simpler, more controlled details but also differs in proportions and garment forms.

The generated Shadow mesh retains documented topology defects after spatial welding; it is not certified as a closed solid or deformation-ready asset. Neither route has a tested rig, animation, LODs or target-engine validation.

## Comparison scope

The gallery illustrates two real workflows and their remaining limitations. It does not assign a numerical likeness score or claim that one method always produces a better result. Images use cropping, captions and uniform resizing only; no individual body part was deformed to improve the comparison.

Character references are the project owner's personal artwork. The owner confirmed rights and authorized public display. This does not automatically grant the gallery images the project's MIT code license.

No dragon source artwork is included in this gallery.

[Technical evidence](evidence/results.json) · [Media provenance](media/README.md) · [Third-party notices](../THIRD_PARTY_NOTICES.md)
