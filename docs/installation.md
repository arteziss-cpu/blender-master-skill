# Installation and Codex setup

## Choose a local installation

From a reviewed checkout or source archive, copy the complete skill directory — including `SKILL.md`, `references` and `scripts` — as `blender-master`.

| Scope | Destination |
|---|---|
| One project | `<project>/.agents/skills/blender-master/SKILL.md` |
| Your user account | `~/.agents/skills/blender-master/SKILL.md` |

These are local skill locations documented by [OpenAI](https://learn.chatgpt.com/docs/build-skills). Codex discovers updates automatically; restart if a change does not appear. Avoid multiple installations of the same skill unless you intend to manage them separately. A GitHub source repository is not automatically a directory-listed plugin.

Windows PowerShell, from the reviewed repository root:

```powershell
.\install_codex.ps1 -Scope user
```

Or install only for a project:

```powershell
.\install_codex.ps1 -Scope project -ProjectPath 'D:\Projects\MyGame'
```

The installer refuses to replace an existing destination by default. Back it up and inspect its contents before using `-Force`; that option replaces a separate installed directory. It rejects overlapping source/destination paths and symbolic-link or junction paths before overwrite. Run updates from a separate source checkout.

On other systems, manually copy the complete folder to the chosen location. The Windows PowerShell installer was not tested as a cross-platform installer.

## Provide Blender execution

A local CLI route needs the actual Blender executable and permission to read/write your chosen asset output folder. The example assets used Blender 4.5.17 LTS, background mode and Cycles.

```powershell
blender --version
python -B .\tests\static_validate.py
blender -b --factory-startup --python-exit-code 1 --python .\tests\blender_smoke_test.py
```

If `blender` is not on PATH, use the full executable path with PowerShell's call operator `&`. Regular Python runs static tests; Blender runs scripts importing `bpy`.

A compatible interactive Blender MCP bridge is another route. Bridge availability and minimum Blender version depend on that implementation; the basic CLI route does not require one.

## Invoke the skill

```text
$blender-master Build an editable model from my references.
Use native Blender tools, work in a separate asset collection,
and save previews, a QA report and a static GLB.
```

The skill can also be selected automatically when the request matches its description. It does not provide Blender access by itself. Account access to Codex, the chosen model and its permissions are separate requirements.

## Optional feedback bridge

The repository includes a local feedback pipeline and an optional `blender_feedback` MCP server. **The feedback server stores evidence/reviews; it is not an interactive Blender modeling bridge.**

You can use the supervisor without installing Codex hooks:

```powershell
python -B .\scripts\feedback_pipeline.py --demo --blender 'C:\Tools\Blender\blender.exe' --output-root '.\feedback-output'
```

The optional bridge installer changes local Codex MCP/hook configuration. Inspect it first, then consult [bridge setup](../references/skill-feedback-bridge.md). Hook trust is reviewed in the client; do not assume installation has activated hooks. The local project's maintenance policy and publication authorization do not transfer to a fresh user's installation.

TRELLIS setup is separate and optional: [runtime boundaries](trellis.md).

## Verify the installation

Confirm that Codex can find `blender-master`, Blender can execute a smoke test, and outputs go to your intended folder. Do not use an existing production scene for the first trial. No GPU is required for every native operation; runtime and render costs depend on the task.
