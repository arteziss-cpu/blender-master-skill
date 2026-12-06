# Example example documentation

The examples below describe saved Blender work. Reference-art comparison images are not distributed in this release; their public redistribution rights have not been established.

## Red dragon


The native version uses anatomical sections, sculpted transitions and procedural relief. The hybrid starts from a generated volume and reconstructs optical eyes, nostrils, chest plates, scale cells, claws and clean surface materials.

The hybrid improves the overall likeness, while the muzzle expression, scale density/coverage and horn color remain approximate. Hidden anatomy is inferred from a single illustrated view.


The locally inspected raw/finished pair uses matching camera, lighting, framing and exposure. It shows the actual Blender finishing stage; it is not a speed or quality guarantee for every input.

## Stylized character


The hybrid finish restores the face border, eye size, white neck, shoulder/sleeve division, dark cuffs, headphone layers, shirt crown, belt and pockets. Hair, clothing folds and shoe details remain simplified.

The source sheet contains several views. The generator received one front-three-quarter crop; other source views were reviewed during Blender work, not supplied as multiview conditioning.

Glow in the finished render combines exported emissive materials with Blender compositor glow. Target-engine glow was not verified.

## How to read the comparisons

Native examples were authored using skill **1.4.1**; the later hybrid finishes used **1.4.3**. Skill **1.4.4** packages the documentation and portable guidance; it did not generate new example models.

The main example documentation compares historical iterations with different finishing effort, cameras and lighting. Images use cropping and uniform whole-image scaling, without per-part deformation. No percentage of artistic similarity is inferred.

## Saved technical results

| Model | Evaluated triangles | Errors | Warnings |
|---|---:|---:|---:|
| Native dragon | 267,080 | 0 | 2 |
| Native character | 72,280 | 0 | Reviewed source warnings |
| Hybrid character | 277,254 | 0 | 0 |
| Hybrid dragon | 317,096 | 0 | 0 |

The final hybrid character and dragon GLBs were imported back into Blender. Triangle counts and bounds matched their export sources. Same-camera linear RGBA render differences were approximately 0.00000114 and 0.00014150 respectively.

These are static visual prototypes, not optimized mobile-game assets. Rigging, animation, collision, LODs and target-engine checks remain separate tasks. The technical summaries are preserved in [evidence](evidence/results.json); they are historical results rather than tests rerun for this release.

[Media provenance](media/README.md) · [Third-party notices](../THIRD_PARTY_NOTICES.md)
