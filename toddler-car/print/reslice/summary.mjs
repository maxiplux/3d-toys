// SPDX-FileCopyrightText: 2026 Juan (maxiplux)
// SPDX-License-Identifier: MIT
import fs from "fs";const j=JSON.parse(fs.readFileSync(process.argv[2]+"/result.json","utf8"));console.log(j.return_code,j.error_string);for(const p of j.sliced_plates||[]){console.log("plate",p.id,"time h",(p.total_predication/3600).toFixed(2),"changes",p.layer_filament_change,p.filament_change_times,p.warning_message,p.filaments.map(f=>f.id+":"+f.total_used_g.toFixed(0)+"/"+f.main_used_g.toFixed(0)).join(" "));for(const o of p.objects)console.log("  ",o.name,JSON.stringify(o.bbox))}
