# Renders scripts/og.html to og.png (1280x640) with headless Edge.
$root = Split-Path $PSScriptRoot -Parent
$edge = "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe"
$src = (Resolve-Path "$PSScriptRoot\og.html").Path -replace '\\', '/'
$profileDir = Join-Path ([IO.Path]::GetTempPath()) "og-render-profile"
$out = Join-Path $root "og.png"
$edgeArgs = @("--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
  "--user-data-dir=`"$profileDir`"", "--window-size=1280,640", "--virtual-time-budget=6000",
  "--screenshot=`"$out`"", "`"file:///$src`"")
Start-Process -FilePath $edge -ArgumentList $edgeArgs -Wait -WindowStyle Hidden
Get-Item $out | Select-Object Name, Length
