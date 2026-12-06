# Blender Execution Backends and Safety

## Supported execution routes

### Blender MCP

A Blender MCP bridge connects an AI agent to a running local Blender session and exposes operations such as scene inspection, screenshots, and Python execution. Tool names vary by backend; discover the installed server's actual tools and schemas before use.

- Official Blender Lab MCP currently requires Blender 5.1 or newer.
- Community bridges may support other Blender versions and may expose asset search/import tools.
- Keep the same backend selected for an entire modeling task; do not switch tool semantics mid-build without rechecking the scene.

### Headless Blender

If the agent can run local commands, use Blender's own executable:

```powershell
blender -b input.blend --python build_asset.py
```

For a new scene:

```powershell
blender -b --python build_asset.py
```

Use Blender's bundled Python environment for scripts that import `bpy` or `bmesh`.

## Version compatibility

- Detect the actual version at runtime.
- Query operator RNA properties and node sockets before setting version-sensitive properties.
- Prefer direct `bpy.data` and `bmesh` operations for deterministic geometry.
- Use context-sensitive operators only after confirming mode, active object, selection, and editor context.
- Do not copy an old tutorial's exact shader node graph or removed API call without checking current Blender documentation.

## Security

Blender MCP can execute AI-generated Python inside the local Blender process. Treat this as code execution with access to the user's local environment. Use a dedicated project folder or virtual machine when practical, keep backups, inspect scripts before execution when they access files/network/processes, and do not expose confidential files to a bridge unnecessarily. Do not let an agent delete or overwrite unrelated project data.

## Honest completion status

Distinguish these states in reports:

- `SCRIPT_WRITTEN` — code exists, not executed.
- `BLENDER_EXECUTED` — script ran in Blender.
- `TECHNICAL_QA_PASSED` — automated checks passed.
- `VISUAL_REVIEWED` — actual renders were inspected.
- `GODOT_IMPORT_VERIFIED` — asset was imported and checked in Godot.

Never promote a task to a later state without evidence.
