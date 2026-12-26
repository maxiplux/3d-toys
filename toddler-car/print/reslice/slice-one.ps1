# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
param($wd,$in,$o,$extra="")
New-Item -ItemType Directory -Force "$wd/$o" | Out-Null
$p=Start-Process -FilePath 'C:\Program Files\Bambu Studio\bambu-studio.exe' -ArgumentList "--debug 3 $extra --slice 0 --export-3mf out.3mf --outputdir `"$wd/$o`" `"$wd/$in`"" -WorkingDirectory "$wd/$o" -Wait -PassThru -NoNewWindow -RedirectStandardOutput "$wd/$o/out.txt" -RedirectStandardError "$wd/$o/err.txt"
"exit "+$p.ExitCode
