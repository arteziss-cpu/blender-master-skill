param(
    [switch]$Demo,
    [string]$Blend,
    [string]$Script,
    [string]$Collection,
    [string]$Asset = 'Asset',
    [string]$OutputRoot,
    [int]$Timeout = 600,
    [switch]$NoRender
)
$ErrorActionPreference = 'Stop'
$runner = Join-Path $PSScriptRoot 'scripts\feedback_pipeline.py'
$python = Get-Command python -ErrorAction Stop
$arguments = @('-B', $runner, '--timeout', $Timeout.ToString())
if ($OutputRoot) { $arguments += @('--output-root', $OutputRoot) }
if ($NoRender) { $arguments += '--no-render' }
if ($Demo -or (-not $Blend -and -not $Script)) {
    if ($Blend -or $Script) { throw 'Demo cannot be combined with Blend or Script' }
    $arguments += '--demo'
} else {
    if (-not $Collection) { throw 'Specify -Collection for the asset' }
    $arguments += @('--collection', $Collection, '--asset', $Asset)
    if ($Blend) { $arguments += @('--blend', $Blend) }
    if ($Script) { $arguments += @('--script', $Script) }
}
& $python.Source @arguments
exit $LASTEXITCODE
