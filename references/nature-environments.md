# Procedural Nature and Environment Assets

## Trees

Use a hierarchical branching model:

1. Define trunk path, height, base radius, crown width, and style (broadleaf, conifer, twisted fantasy tree, dead tree, mushroom tree).
2. Generate a tapered trunk from a sequence of centerline points and radii.
3. Generate primary branches from trunk attachment points; secondary branches from primary branches; twigs from secondary branches.
4. Vary branch angle, length, taper, curvature, and radial orientation with a deterministic seed.
5. Ensure branch roots penetrate the parent volume enough to avoid visible gaps. Use junction meshes or a controlled remesh for organic joins when needed.
6. Place leaf clusters as instanced low-poly meshes/cards. Vary scale, rotation, hue, and density within a defined palette.
7. Create a low-detail LOD with fewer branches and larger leaf clusters. Consider billboard/impostor approaches only for distant assets.

Do not model every leaf uniquely. Use Geometry Nodes or linked instances for repetition. Preserve a few distinct leaf silhouettes so the crown does not look like a uniform ball.

## Grass, flowers, and small plants

- Use crossed or camera-oriented cards for distant grass; use small mesh clumps for foreground.
- Build flowers from a small set of petal meshes instanced around a center.
- Use vertex colors or atlases to reduce material slots.
- Keep alpha clipping/dithering settings compatible with the target renderer and inspect sorting/shadow behavior in Godot.

## Rocks and cliffs

- Start from an icosphere or custom low-poly volume.
- Apply controlled deformation at multiple scales: broad planes, medium chips, small noise.
- Preserve a few deliberate planes and asymmetry; avoid uniform noise that makes the object look like crumpled paper.
- Use weighted normals or flat shading depending on art direction.
- Put small pits, cracks, and grains in normal/roughness maps unless they affect silhouette or gameplay interaction.
- Generate a small family of variants from fixed seeds and store them as separate assets or instances.

## Terrain and modular environments

- Use modular kits for walls, floors, stairs, pillars, fences, bridges, doors, and trims.
- Define a grid unit and snapping contract before building modules.
- Keep pivots/origins consistent for snapping and placement.
- Separate collision geometry from decorative geometry.
- Scatter assets through Geometry Nodes or the game engine when possible; keep a source seed and density settings.
- Use trim sheets and tileable textures for repeated architectural detail.

## Environment art direction

For each biome/location, define a small visual language:

- primary/secondary/accent colors;
- material families;
- silhouette language (round, jagged, tall, bulbous, crystalline);
- scale references (character height, door height, tree height);
- density and spacing rules;
- unique landmark assets;
- lighting/time-of-day profile.

The same tree or rock family should have controlled variation, not arbitrary unrelated styles. Check the scene from the actual gameplay camera, not only from a beauty-render camera.
