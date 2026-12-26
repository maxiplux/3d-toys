// SPDX-FileCopyrightText: 2026 Juan (maxiplux)
// SPDX-License-Identifier: MIT
import fs from "fs";const j=JSON.parse(fs.readFileSync("../base-settings.config","utf8"));
if(!process.argv[2])console.log(j.filament_colour,j.print_sequence,j.filament_settings_id,j.printer_settings_id,j.print_settings_id,j.flush_volumes_matrix,j.filament_ids,j.enable_prime_tower,j.sparse_infill_pattern,j.wall_loops,j.outer_wall_speed,j.curr_bed_type,j.filament_map,j.timelapse_type,j.top_shell_layers,j.top_shell_thickness);
j.filament_colour=["#FFFFFF","#2FB5B5","#C8323C","#FFC400"];j.print_sequence=process.argv[2]||"by object";j.enable_prime_tower="0";j.curr_bed_type="Textured PEI Plate";
fs.writeFileSync("project.config",JSON.stringify(j,null,1));
