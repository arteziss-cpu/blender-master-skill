param([string[]]$Scope = @())
$ErrorActionPreference='Stop'
$arguments=@('-B',(Join-Path $PSScriptRoot 'scripts\bridge_install.py'))
foreach($folder in $Scope){$arguments+=@('--scope',$folder)}
& python @arguments
exit $LASTEXITCODE
