param(
    [ValidateSet('user', 'project')]
    [string]$Scope = 'user',
    [string]$ProjectPath = (Get-Location).Path,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
$Source = Split-Path -Parent $MyInvocation.MyCommand.Path

if ($Scope -eq 'user') {
    $Destination = Join-Path $env:USERPROFILE '.agents\skills\blender-master'
} else {
    if (-not (Test-Path -LiteralPath $ProjectPath -PathType Container)) {
        throw "Project folder does not exist: $ProjectPath"
    }
    $Destination = Join-Path $ProjectPath '.agents\skills\blender-master'
}

# Verify absolute paths and every existing ancestor before any recursive removal.
$Source = [IO.Path]::GetFullPath($Source).TrimEnd([char[]]'\/')
$Destination = [IO.Path]::GetFullPath($Destination).TrimEnd([char[]]'\/')
$SourcePrefix = $Source + [IO.Path]::DirectorySeparatorChar
$DestinationPrefix = $Destination + [IO.Path]::DirectorySeparatorChar
if ($Source.Equals($Destination, [StringComparison]::OrdinalIgnoreCase) -or
    $Source.StartsWith($DestinationPrefix, [StringComparison]::OrdinalIgnoreCase) -or
    $Destination.StartsWith($SourcePrefix, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Source and destination must not overlap. Run the installer from a separate source checkout.'
}
foreach ($InstallPath in @($Source, $Destination)) {
    $ProbePath = $InstallPath
    while ($ProbePath) {
        if (Test-Path -LiteralPath $ProbePath) {
            $ProbeItem = Get-Item -LiteralPath $ProbePath -Force
            if (($ProbeItem.Attributes -band [IO.FileAttributes]::ReparsePoint) -ne 0) {
                throw "Installation through a symbolic link or junction is not supported: $ProbePath"
            }
        }
        $ProbeParent = Split-Path -Parent $ProbePath
        if (-not $ProbeParent -or $ProbeParent -eq $ProbePath) { break }
        $ProbePath = $ProbeParent
    }
}
if ((Test-Path -LiteralPath $Destination) -and -not $Force) {
    throw "Skill already exists at '$Destination'. Use -Force only if you intend to replace it."
}

$Parent = Split-Path -Parent $Destination
New-Item -ItemType Directory -Force -Path $Parent | Out-Null
if ((Test-Path -LiteralPath $Destination) -and $Force) {
    Remove-Item -LiteralPath $Destination -Recurse -Force
}
Copy-Item -LiteralPath $Source -Destination $Destination -Recurse -Force
Write-Host "Blender Master Skill installed: $Destination"
Write-Host 'Restart or refresh Codex skill discovery, then invoke $blender-master.'
