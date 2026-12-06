"""Host-independent package validation; run with regular Python."""
from pathlib import Path
import ast
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
required = [
    'references/reference-fidelity.md', 'references/surface-reconstruction.md',
    'references/specialization-atlas.md', 'references/architecture-assets.md',
    'references/advanced-organic-and-nature.md', 'references/procedural-and-detail.md',
    'references/rig-cloth-hair-and-simulation.md', 'references/external-generation.md',
    'references/toolbox-adoption.md', 'scripts/reference_compare.py',
    'scripts/surface_toolkit.py', 'examples/surface_lab.py',
    'tests/test_reference_compare.py', 'tests/blender_appearance_test.py',
    'SKILL.md', 'README.md', 'SOURCES.md',
    'references/continuous-improvement.md', 'scripts/bridge_admin.py',
    'scripts/skill_bridge/improvement.py', 'scripts/skill_bridge/publishing.py',
    'tests/test_improvement_loop.py',
    'scripts/bridge_server.py', 'scripts/bridge_hook.py', 'scripts/skill_bridge/store.py',
    'scripts/skill_bridge/updates.py', 'references/skill-feedback-bridge.md',
    'tests/test_skill_bridge.py', 'scripts/feedback_pipeline.py',
    'references/modeling-method-selector.md',
    'references/organic-characters.md',
    'references/nature-environments.md',
    'references/hard-surface.md',
    'references/materials-and-lighting.md',
    'references/game-ready-godot.md',
    'references/quality-gates.md',
    'references/mcp-and-safety.md',
    'scripts/asset_helpers.py', 'scripts/qa_check.py', 'scripts/export_glb.py',
    'examples/procedural_tree.py', 'tests/blender_smoke_test.py',
]
missing = [p for p in required if not (ROOT / p).is_file()]
if missing:
    raise SystemExit('Missing package files: ' + ', '.join(missing))

skill = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
if not skill.startswith('---\nname: blender-master\n'):
    raise SystemExit('SKILL.md frontmatter is invalid')
match = re.search(r'^description:\s*"(.*)"$', skill, flags=re.M)
if not match or len(match.group(1)) > 1024:
    raise SystemExit('Skill description missing or too long')

python_files = list((ROOT / 'scripts').rglob('*.py')) + list((ROOT / 'examples').rglob('*.py')) + list((ROOT / 'tests').rglob('*.py'))
for path in python_files:
    ast.parse(path.read_text(encoding='utf-8'), filename=str(path))

for relative in required:
    if (ROOT / relative).stat().st_size == 0:
        raise SystemExit('Empty required file: ' + relative)

print('STATIC_VALIDATION: PASS')
print('Required files:', len(required))
print('Python files syntax-checked:', len(python_files))
print('Skill description characters:', len(match.group(1)))
print('Note: this check does not execute bpy; run blender_smoke_test.py inside Blender.')
