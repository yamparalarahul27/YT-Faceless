"""Author environment props with the upstream sprite-stacking VoxelVolume API."""
from pathlib import Path
import importlib.util
import json
import sys
P=Path(__file__).resolve().parent
module=P.parents[1]/'local/sprite-stacking/skills/sprite-stacking/scripts/articulate.py'
sys.path.insert(0,str(module.parent))
spec=importlib.util.spec_from_file_location('articulate',module);api=importlib.util.module_from_spec(spec);spec.loader.exec_module(api)
V=api.VoxelVolume
OUT=P/'assets/sprites'
meta={}
def save(name,v):
    data=api.export_part(v,OUT,name,export_normals=False,export_emissive=False,export_materials=False)
    meta[name]={'count':data['h'],'w':data['w'],'h':data['l'],'file':data['slices']}
# An imagined campus pavilion: luminous glass front, finned roof and stone sidewalls.
v=V(150,70,54)
v.box(0,149,0,69,0,3,(45,59,60))
v.box(5,144,5,64,4,43,(42,64,67))
v.box(7,142,64,65,7,42,(29,61,63))
for x in range(9,143,14):
    v.box(x,x+1,64,66,6,44,(112,141,135))
    v.box(x+3,x+11,64,66,12,37,(39,78,76))
    v.box(x+4,x+5,66,66,17,35,(66,112,98))
for z in [8,23,42]:v.box(5,144,64,67,z,z+1,(137,159,147))
v.box(60,90,65,67,5,33,(17,35,39))
v.box(74,76,67,68,6,32,(93,145,109))
for x in range(150):
    top=46+int(7*(1-abs(x-75)/75))
    v.box(x,x,0,69,44,top,(89,112,102))
    if x%14<2:v.box(x,x,0,69,top,top+1,(164,183,158))
v.box(20,130,62,68,38,42,(110,179,44))
save('campus',v)
# Board table with a lighter top, legs and restrained brass rim.
v=V(104,48,25)
v.rrect_prism(1,102,1,46,20,24,6,col=(105,76,54))
v.rrect_prism(3,100,3,44,23,24,5,col=(153,115,74))
for x in [15,85]:v.box(x,x+4,8,39,0,19,(39,48,49))
save('table',v)
# Investor coins, an industry chip and a civic building are distinct symbolic props.
v=V(42,36,32)
for cx,cy,zmax in [(12,15,18),(28,20,29)]:
    for z in range(0,zmax,5):
        v.cyl_z(cx,cy,10,z,z+3,col=(169,110,39))
        v.cyl_z(cx,cy,8,z+3,z+4,col=(245,185,77))
save('coins',v)
v=V(48,48,14)
v.box(6,41,6,41,2,9,(29,59,50));v.box(12,35,12,35,10,13,(119,184,43))
for x in range(9,40,6):
    v.box(x,x+2,0,5,3,5,(187,195,153));v.box(x,x+2,42,47,3,5,(187,195,153))
    v.box(0,5,x,x+2,3,5,(187,195,153));v.box(42,47,x,x+2,3,5,(187,195,153))
save('chip',v)
v=V(60,36,42)
v.box(0,59,0,35,0,3,(103,126,134));v.box(3,56,3,32,4,6,(158,178,181))
for x in [8,21,34,47]:
    v.box(x,x+4,8,28,7,29,(182,199,192));v.box(x,x+1,29,29,8,28,(233,235,211))
v.box(2,57,3,32,30,33,(190,206,195))
for z in range(34,42):
    inset=(z-34)*3
    v.box(2+inset,57-inset,5,30,z,z,(143,168,158))
save('civic',v)
# File folder / continuing investigation, no fabricated document text.
v=V(52,38,11)
v.box(3,48,3,34,0,2,(135,91,38));v.box(8,23,0,9,0,3,(177,125,54))
v.box(5,46,5,32,3,6,(222,219,185))
for y in [12,18,24]:v.box(12,38, y,y+1,7,7,(72,88,82))
save('folder',v)
# Planter makes campus foregrounds feel inhabited without noise.
v=V(36,36,43)
v.rrect_prism(5,30,5,30,0,16,3,col=(78,87,77),taper_bottom=3)
v.box(15,19,15,19,17,28,(85,73,46))
for z in range(24,43):
    radius=13-abs(z-32)*.65
    v.cyl_z(17,17,max(5,radius),z,z,col=(52+z//3,83+z//2,51+z//4))
save('planter',v)
(P/'assets/environment-meta.json').write_text(json.dumps(meta,indent=2))
(P/'assets/environment-meta.js').write_text('window.ENV_STACKS='+json.dumps(meta)+';\n')
print(meta)
