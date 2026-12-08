# Makes the RedOne64VR Windows x64 package from a finished Release build (build\dist, configured with -DRS64_OPENXR=ON).
# Usage: .\tools\redone64vr\empaquetar.ps1 [-Version v1.0.2] [-OutDir build\packages]
# Everything is staged fresh, so ROMs, saves and settings in build\dist never ship.
param([string]$Version = "v1.0.2", [string]$OutDir = "")
$ErrorActionPreference = "Stop"
$repo = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
if (-not $OutDir) { $OutDir = Join-Path $repo "build\packages" }
$name = "RedOne64VR-$Version-windows-x64"
$stage = Join-Path $OutDir $name
if (Test-Path -LiteralPath $stage) { Remove-Item -Recurse -Force -LiteralPath $stage }
New-Item -ItemType Directory -Force -Path $stage | Out-Null
foreach ($f in "RogueSquadron64Recomp.exe", "SDL2.dll", "dxil.dll", "dxcompiler.dll") { Copy-Item "$repo\build\dist\$f" $stage }
Copy-Item -Recurse "$repo\build\dist\mods" "$stage\mods"
Copy-Item -Recurse "$repo\tools\redone64vr\paquete\*" $stage
Copy-Item "$repo\LICENSE" "$stage\LICENSE.txt"
Copy-Item "$repo\NOTICES.txt" "$stage\NOTICES.txt"
Copy-Item -Recurse "$repo\licenses" "$stage\licenses"
Copy-Item -Recurse "$repo\video-presets" "$stage\video-presets"
New-Item -ItemType File "$stage\portable.txt" -Force | Out-Null
$zip = Join-Path $OutDir "$name.zip"
if (Test-Path -LiteralPath $zip) { Remove-Item -Force -LiteralPath $zip }
Compress-Archive -Path $stage -DestinationPath $zip
$sum = (Get-FileHash -Algorithm SHA256 -LiteralPath $zip).Hash.ToLower()
[IO.File]::WriteAllText((Join-Path $OutDir "SHA256SUMS.txt"), "$sum  $name.zip`n")
Write-Output "$zip $([Math]::Round((Get-Item -LiteralPath $zip).Length / 1MB, 1)) MB $sum"
