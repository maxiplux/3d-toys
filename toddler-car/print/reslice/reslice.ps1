# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
# Rebuilds both Bambu Studio projects from models/stl. Writes to ./out and touches nothing else.
# It only slices. It never contacts the printer.
# Needs: PowerShell 7, Node.js, Bambu Studio in C:\Program Files\Bambu Studio
$ErrorActionPreference = 'Stop'
$here = $PSScriptRoot
$out = Join-Path $here 'out'
New-Item -ItemType Directory -Force $out | Out-Null
Push-Location $out
try {
  node "$here/plates.mjs"
  foreach ($job in @(@('two', 'by object'), @('four', 'by layer'))) {
    $name, $order = $job
    node "$here/settings.mjs" $order
    node "$here/make-3mf.mjs" 'unused' "$name.json"
    if ($LASTEXITCODE) { throw "make-3mf failed for $name" }
    & "$here/pack.ps1" "$out/tmp3mf" "$out/$name.3mf"
    & "$here/slice-one.ps1" $out "$name.3mf" "sliced-$name"
    node "$here/summary.mjs" "sliced-$name"
  }
  # Head clearance numbers for the two-plate, by-object project
  1, 2 | ForEach-Object { Copy-Item "sliced-two/plate_$_.gcode" "sliced-two/p$_.gcode" }
  node "$here/check-gcode.mjs" 'sliced-two'
} finally { Pop-Location }
