# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
param($dir,$out)
Add-Type -A System.IO.Compression; Add-Type -A System.IO.Compression.FileSystem
if(Test-Path $out){Remove-Item $out}
$z=[IO.Compression.ZipFile]::Open($out,'Create'); $root=(Resolve-Path $dir).Path
Get-ChildItem $dir -Recurse -File | % { $n=$_.FullName.Substring($root.Length+1).Replace('\','/'); [void][IO.Compression.ZipFileExtensions]::CreateEntryFromFile($z,$_.FullName,$n) }; $z.Dispose()
