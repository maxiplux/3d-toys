# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
# ranges.py LAYOUT.json OUT.3mf : build_3mf.py plus "ranges" (settings that change with height), then slice. Never prints
import json,sys,os,subprocess,zipfile,tempfile,shutil,glob
L,O,K=sys.argv[1:4]; l=json.load(open(L)); ST=os.environ.get('BAMBU_STUDIO',r'C:\Program Files\Bambu Studio\bambu-studio.exe')
raw=os.path.join(tempfile.mkdtemp(),'raw.3mf'); subprocess.run([sys.executable,K+'/build_3mf.py',L,raw],check=True,stdout=subprocess.DEVNULL)
x='<?xml version="1.0" encoding="utf-8"?>\n<objects>\n'
for i,o in enumerate(l['objects'],1):
    if o.get('ranges'):
        x+=f' <object id="{i}">\n'
        for r in o['ranges']:
            x+=f'  <range min_z="{r["from"]}" max_z="{r["to"]}">\n   <option opt_key="extruder">0</option>\n   <option opt_key="layer_height">{r["layer_height"]}</option>\n'+''.join(f'   <option opt_key="{k}">{v}</option>\n' for k,v in r['settings'].items())+'  </range>\n'
        x+=' </object>\n'
with zipfile.ZipFile(raw,'a',zipfile.ZIP_DEFLATED) as z: z.writestr('Metadata/layer_config_ranges.xml',x+'</objects>\n')
t=tempfile.mkdtemp(); r=subprocess.run([ST,'--debug','1','--slice','0','--export-3mf','out.3mf','--outputdir',t,os.path.abspath(raw)],cwd=t,capture_output=True,text=True,errors='replace')
if r.returncode or not os.path.isfile(t+'/out.3mf'): sys.exit('Slicing failed: '+(open(t+'/result.json').read() if os.path.isfile(t+'/result.json') else (r.stderr or r.stdout)[-600:]))
shutil.copy(t+'/out.3mf',O); print('sliced',O)
