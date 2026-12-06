# Validation

## Host checks

From the repository root, using regular Python:

```powershell
python -B .\tests\static_validate.py
python -B -m unittest discover -s tests -p 'test_*.py'
```

The static check validates required files, frontmatter and Python syntax. Unit tests use isolated temporary fixtures for geometry/registration/feedback logic; they do not certify artistic results. Some bridge tests depend on local Codex sandbox capabilities and can skip or fail when unavailable. Record the actual result.

## Blender checks

Use Blender's Python for `bpy`:

```powershell
blender -b --factory-startup --python-exit-code 1 --python .\tests\blender_smoke_test.py
blender -b --factory-startup --python-exit-code 1 --python .\tests\blender_contour_test.py
blender -b --factory-startup --python-exit-code 1 --python .\tests\blender_appearance_test.py
blender -b --factory-startup --python-exit-code 1 --python .\tests\blender_feedback_test.py
```

A smoke test creates its own temporary demo, so it is not evidence that an existing game asset is correct. CLI availability and Blender version must be recorded separately.

## Audit and export an asset

```powershell
blender -b .\asset.blend --python-exit-code 1 --python .\scripts\qa_check.py -- --collection ASSET_Creature --closed-mesh --require-uv --max-tris 30000
blender -b .\asset.blend --python-exit-code 1 --python .\scripts\export_glb.py -- --collection ASSET_Creature --output .\exports\creature.glb
```

The 30,000 limit is illustrative, not a project budget. `--max-tris` is per object. The supervisor also offers `--max-total-tris` for a collection budget. Remove closed-solid constraints for intentional open surfaces and choose UV requirements based on actual material delivery.

```powershell
python -B .\scripts\feedback_pipeline.py --blend .\asset.blend --collection ASSET_Creature --blender 'C:\Tools\Blender\blender.exe' --output-root .\feedback-output --asset Creature --closed-mesh --max-total-tris 100000
```

The supervisor preserves reached evidence, errors, render images and source/export copies. COMPLETED means its requested mechanical stages completed. The generic export verification checks reimport and triangle count; it does not automatically verify materials, rigging or a target engine.

## Visual checks

Inspect at least front, side, back and three-quarter views, plus face/detail close-ups. Compare silhouette, volume, landmarks, color ownership, relief, gloss, emission and occlusion. Use matched cameras for raw/finished comparisons. A successful mask metric is only a diagnostic.

Keep these statuses separate: technical QA, reference similarity, user acceptance and runtime verification. Include skipped checks and remaining defects in delivery notes.

## Documentation checks

Run tests/documentation_validate.py to check repository-local documentation links. These checks do not replace Blender execution or visual inspection.

## Release 1.4.4 checks

On Windows with Python 3.14, the complete host suite ran 94 tests: 93 passed and one environment-dependent case was skipped. This includes six installer regressions covering safe installation, overwrite, source/destination overlap and junction protection. Static package validation and 60 repository-local documentation links passed.

The isolated base validation also passed the Blender feedback regression and smoke checks with Blender 5.3. Blender modeling helpers did not change afterward; the subsequent code change was limited to the Windows installer and its regression tests. The illustrated model work described in the examples was previously performed with Blender 4.5.17 LTS.

Host tests of the sandbox bridge require a configured Codex user environment. Running them from an unrelated offline sandbox without a home directory produced environment failures; the full run above was repeated successfully in the configured host environment. Skipped checks are not treated as passed tests.
