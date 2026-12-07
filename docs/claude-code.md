# Claude Code setup

The same `SKILL.md`, references and Blender Python helpers can be loaded by Claude Code. This is a documented installation route; the gallery was executed through Codex and Blender CLI, not a Claude Code end-to-end session.

## Install the complete skill folder

Copy a reviewed checkout into one of these destinations, preserving its directory structure:

| Scope | Destination |
|---|---|
| One project | `<project>/.claude/skills/blender-master/SKILL.md` |
| Your account | `~/.claude/skills/blender-master/SKILL.md` |

These paths and slash invocation follow the [official Claude Code skills documentation](https://code.claude.com/docs/en/skills). The bundled `install_codex.ps1` installs to Codex locations; it does not configure Claude Code.

For a fresh project installation on Windows, run this from a separate source checkout. It refuses an existing destination:

```powershell
$SkillSource = (Get-Location).Path
$ProjectRoot = 'D:\Projects\MyGame'
$SkillDestination = Join-Path $ProjectRoot '.claude\skills\blender-master'
if (Test-Path -LiteralPath $SkillDestination) {
    throw 'Destination exists. Inspect and back up the installed skill before updating.'
}
New-Item -ItemType Directory -Path (Split-Path -Parent $SkillDestination) -Force | Out-Null
Copy-Item -LiteralPath $SkillSource -Destination $SkillDestination -Recurse
```

Use a separate destination outside the source checkout. Do not copy a source folder into its own descendants. The command is a documentation example; it has not been executed against a user's Claude installation.

## Give the agent Blender access

Provide the actual Blender executable and a separate output directory. A local Blender CLI is sufficient; an MCP bridge is optional. The feedback MCP server stores evidence and reviews, and does not itself control Blender.

```text
/blender-master Build a stylized tree from the attached reference.
Blender executable: C:\Tools\Blender\blender.exe
Output folder: D:\Projects\MyGame\asset-tests\tree
Use native Blender tools. Preserve the reference silhouette and colors.
Save editable .blend, static .glb, four views and technical QA.
Inspect the renders, repair the biggest differences and verify GLB reimport.
```

For an installed, available local generator:

```text
/blender-master Make a second model from the same reference with TRELLIS + Blender.
Keep the raw generated base unchanged. Record its runtime, seed and settings.
Repair the model in Blender, compare matching views, and deliver a 360-degree preview.
Do not treat a successful export as proof of likeness.
```

TRELLIS is optional and separately installed; [runtime boundaries](trellis.md) apply to both hosts. The skill supplies workflow and helpers, not a Blender executable, model weights or an account subscription. Host tool permissions remain controlled by Claude Code.

## First verification

Check that `/blender-master` is available, then use a new output folder and a small test asset. Run the repository's [validation commands](validation.md). Inspect the actual model renders before judging appearance; no Claude-specific execution claim is made by this guide.

[Codex installation](installation.md) · [Workflow](workflow.md) · [Examples](showcase.md)
