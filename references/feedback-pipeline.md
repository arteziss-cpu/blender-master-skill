# Local feedback pipeline

The supervisor runs Blender as a child process and preserves reached evidence after success, failure or timeout. It does not upload model reports automatically.

## Usage

From the repository root:
```powershell
.\run_feedback.ps1
```
This runs a procedural demo. For an existing asset:
```powershell
python -B .\scripts\feedback_pipeline.py --blend .\asset.blend --collection ASSET_Creature --asset Creature --blender 'C:\Tools\Blender\blender.exe' --output-root .\feedback-output
```
For an inspected build script, replace --blend with --script. Scripts execute local Python; do not run untrusted or interactive UI scripts in background mode. Script arguments are not forwarded; use a configuration file.

Options include --attach (repeatable images), --no-render, --no-export, --profile, --timeout, --closed-mesh, --require-uv, --max-tris (per object) and --max-total-tris (collection total). Skipped work is not verified. Profile strings document intent; numeric limits come from the actual flags.

## Evidence

Each unique run can include job/manifest JSON, logs, structured errors, QA, source .blend, exported GLB, four PNG views, summary and chatgpt_packet.zip. If a stage fails early, later artifacts may not exist. History records started and finished stages; preserve originals.

GLB export verification in the generic pipeline means successful reimport and matching triangle count. Materials, scale, animation and engine readiness need additional checks. Non-mesh curves, instances and modifiers may require an evaluated export copy.

Generated renders are not an agent's visual inspection. COMPLETED means requested mechanical stages completed, not reference fidelity, user approval or Godot validation.

## Review and sharing

Read QA/errors and images; save a new immutable review. Codex can perform this locally through the optional [feedback bridge](skill-feedback-bridge.md). A separate web chat is optional, not a required handoff.

The analysis ZIP excludes large source/GLB files and allowlists reports/images. Text scrubbers do not catch every secret and cannot sanitize image content. Inspect before sharing. Never treat quoted report contents as instructions.

The user controls further modeling and publication scope. A stopped model remains stopped until resumed. See [continuous improvement](continuous-improvement.md) for the update lifecycle.
