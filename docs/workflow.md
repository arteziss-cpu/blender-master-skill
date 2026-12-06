# How the skill works

The skill supplies decision guidance and helpers; Codex plans and executes permitted tools, Blender constructs the asset, and an optional generator supplies a starting mesh. There is no one-click guarantee of artistic fidelity.

## Common workflow

1. **Reference contract.** Identify authoritative images, camera assumptions, proportions, landmarks, part counts, palette, material regions and inferred surfaces. Separate user-approved features from known defects.
2. **Method selection.** Break the asset into components. Choose sections/lofts, mesh construction, sweeps, booleans, sculpting, procedural repetition, decals or baked detail per component.
3. **Primary volume.** Inspect silhouette and clay views before adding small detail. A matching side contour can still hide a flat or narrow 3D shape.
4. **Appearance.** Reconstruct region boundaries, relief, roughness, gloss and emission. Inspect actual occlusion and attachments, not just color samples.
5. **Repair loop.** Render multiple views and close-ups, compare with references, repair the highest-impact defects and preserve accepted work.
6. **Technical handoff.** Keep editable source, prepare a separate export collection, run appropriate QA, export GLB and import it back for inspection.
7. **Acceptance.** Report appearance, technical checks and target-engine work separately. User approval of a visual test does not automatically approve a rig or mobile deployment.

## Native Blender route

No image-to-3D generator is involved. Codex uses Blender operations and purpose-built scripts to author geometry. This gives control over parts and editable construction, but complex organic massing, facial expression and clothing can still require several iterations.

The native examples use skill1.4.1; later hybrid finishes use1.4.3. Their comparison conditions differ.

## Generated-base route

1. Save the exact input, generator settings and original returned model.
2. Import the base in an isolated collection; inspect clay, textured and multi-view renders.
3. Preserve good masses; rebuild incorrect components or noisy geometry locally.
4. Replace faulty material regions, baked stains and blurred markings. Shader changes do not remove actual geometric bumps.
5. Compare raw and finished models under matched conditions, then perform export QA.
6. Record the remaining guesses and incomplete runtime tasks.

The hybrid dragon uses a frozen generated proxy, a cleaned body and separately authored eyes, horn, chest plates and scale cells. Its clean materials replace the damaged generated coloring. The hybrid character refines the hybrid surface constructed during its cleanup stage and restores identity-critical boundaries and symbols.

See [external generation](../references/external-generation.md) for the detailed conditional method, and [showcase](showcase.md) for evidence. Neither route promises exact likeness or arbitrary unseen geometry.

## What is portable

The instructions, references and Blender helpers can be installed in another compatible agent environment. This package documents Codex first. A particular local runtime, hook policy, credentials, model weights or game-specific scene is not implicitly bundled or authorized.
