# Troubleshooting

| Symptom | Check |
|---|---|
| Codex does not see the skill | Folder contains SKILL.md with valid name/description; install in a documented .agents/skills scope; restart if necessary. |
| Codex can read the skill but cannot build | It needs an actual executable route and allowed output directory. Instructions alone do not install or control Blender. |
| Python reports No module named bpy | Run the script through Blender, not system Python. Use system Python only for host utilities/tests. |
| Blender command is missing | Use the installed executable's full path; verify its version before using it. |
| Existing skill installation is refused | Installer protects an existing destination. Inspect and back up before deliberately replacing it. |
| Model looks dark or flat | Inspect color management, material slots, roughness and reflection sources; compare under broad diagnostic lighting. |
| Export is green but model differs from reference | Technical QA cannot test likeness; inspect same-camera references, details and alternate views. |
| Imported GLB reports split vertices | glTF may split for UV/hard-normal seams. Audit a welded copy where appropriate; do not erase intentional seams on the delivered mesh blindly. |
| Glow disappears in an engine | Emission and bloom are separate. Blender compositor glow is presentation-only; configure and test the target engine. |
| TRELLIS command/model is missing | Optional runtime is not bundled. Use native Blender or configure a real provider; never invent a job result. |
| TRELLIS texture has baked shadows or blurred symbols | Preserve the useful base; reconstruct material regions/markings and real relief in Blender. |
| Feedback tool names are stale | Use the documented local bridge_admin.py JSON fallback for that installation; do not bypass policy or assume a hidden connector. |
| Bridge update applies and pushes unexpectedly | Inspect local operator policy before apply. Auto-publication may be enabled in an existing maintainer setup; do not apply while a publication hold is active. |
| Test claims target-game readiness | Check actual rig, LOD, collision, triangle budget and target-engine evidence; otherwise report those as unverified. |

For help, include versions, the exact command and a minimal scrubbed example as described in [support](../SUPPORT.md). Do not attach private logs, credentials or unlicensed source art.
