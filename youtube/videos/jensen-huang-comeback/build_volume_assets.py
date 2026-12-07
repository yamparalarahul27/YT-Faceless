"""Articulated human volumes authored with danielwh2/sprite-stacking."""
from pathlib import Path
import sys,importlib.util,json
import numpy as np
from PIL import Image
P=Path(__file__).resolve().parent
api_path=P.parents[1]/'local/sprite-stacking/skills/sprite-stacking/scripts/articulate.py'
sys.path.insert(0,str(api_path.parent));spec=importlib.util.spec_from_file_location('articulate',api_path)
a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)
V=a.VoxelVolume;parts={};meta=[]
navy=(30,39,57);edge=(55,64,81);skin=(201,142,100);light=(231,173,124);black=(22,25,31)
def ell(v,c,r,col):
 z,y,x=np.indices(v.occ.shape);mask=((x-c[0])/r[0])**2+((y-c[1])/r[1])**2+((z-c[2])/r[2])**2<=1
 v.occ[mask]=True;v.rgb[mask]=col

def save(name,v,origin):
 # The head is rebuilt at double density; the same world proportions are retained.
 density=2 if name=='head' else 1
 if name=='head':
  original=v
  v=V(original.W*2,original.L*2,original.H*2)
  z,y,x=np.indices(v.occ.shape)
  # Smooth skull/jaw silhouettes instead of enlarged coarse cells.
  skull=((x-25.5)/21.7)**2+((y-20.5)/17.5)**2+((z-27)/25.5)**2<=1
  jaw=((x-25.5)/18.5)**2+((y-22.5)/17)**2+((z-18)/17.5)**2<=1
  v.occ=skull|jaw;v.rgb[v.occ]=(219,158,112)
  # Project identity colors onto the actual volume; these colors rotate with its surfaces.
  tex=np.array(Image.open(P/'assets/sprites/jensen-return-front.png').convert('RGBA'))
  for zz,yy,xx in zip(*np.nonzero(v.occ)):
   row=min(48,max(0,round((53-zz)*48/53)))
   col=min(63,max(0,round(8+xx*47/51)))
   pixel=tex[row,col]
   hair=zz>44 or (zz>31 and (yy<17 or xx<8 or xx>43))
   color=(172,178,180) if hair else (219,158,112)
   if hair and (xx+yy+zz)%9<3:color=(212,216,212)
   if yy>=22 and pixel[3]>0:
    pr,pg,pb=map(int,pixel[:3])
    color=(pr,pg,pb)
   v.rgb[zz,yy,xx]=color
  # Frames follow the artwork's exact pixel landmarks and the curved front surface.
  for zz in range(54):
   row=min(48,max(0,round((53-zz)*48/53)))
   if not 20<=row<=31:continue
   for xx in range(52):
    pixel=tex[row,min(63,round(8+xx*47/51))]
    if pixel[3] and max(pixel[:3])<75:
     ys=np.flatnonzero(v.occ[zz,:,xx])
     if len(ys):v.box(xx,xx,int(ys.max()),min(43,int(ys.max())+2),zz,zz,tuple(int(c) for c in pixel[:3]))
  v.box(23,28,37,42,17,23,(221,160,113))
  v.box(4,9,20,37,23,27,(24,27,31));v.box(42,47,20,37,23,27,(24,27,31))
 meta.append(a.export_part(v,P/'assets/volume/stacks',name,origin=origin,export_normals=True))
 faces=[]
 # Greedy merge boundary voxels with equal material into axis-aligned surface quads.
 occ=v.occ.transpose(2,1,0);rgb=v.rgb.transpose(2,1,0,3);dims=occ.shape
 for axis in range(3):
  other=[d for d in range(3) if d!=axis]
  for sign in [-1,1]:
   for plane in range(dims[axis]):
    mask={}
    for u in range(dims[other[0]]):
     for w in range(dims[other[1]]):
      q=[0,0,0];q[axis]=plane;q[other[0]]=u;q[other[1]]=w
      if not occ[tuple(q)]:continue
      q2=q.copy();q2[axis]+=sign
      if 0<=q2[axis]<dims[axis] and occ[tuple(q2)]:continue
      mask[(u,w)]=tuple(int(c) for c in rgb[tuple(q)])
    while mask:
     u,w=min(mask);col=mask[(u,w)];du=1
     while mask.get((u+du,w))==col:du+=1
     dw=1
     while all(mask.get((uu,w+dw))==col for uu in range(u,u+du)):dw+=1
     verts=[]
     for uu,ww in [(u,w),(u+du,w),(u+du,w+dw),(u,w+dw)]:
      q=list(origin);q[axis]+=plane+(1 if sign>0 else 0);q[other[0]]+=uu;q[other[1]]+=ww;verts.append([origin[d]+(q[d]-origin[d])/density for d in range(3)])
     normal=[0,0,0];normal[axis]=sign;faces.append([verts,normal,list(col)])
     for uu in range(u,u+du):
      for ww in range(w,w+dw):del mask[(uu,ww)]
 if name=='head':
  for face in faces:
   for vertex in face[0]:vertex[0]*=1.10;vertex[1]*=1.04;vertex[2]*=1.04
 parts[name]=faces
# Head: sculpted cranium, jaw, nose, ears, silver hair and glasses are occupied voxels.
v=V(26,22,27);ell(v,(12.5,10,13),(10.7,8.5,12.5),skin)
ell(v,(12.5,11,9),(9,8.3,8.5),light)
v.box(11,14,18,21,10,14,(219,157,109))
ell(v,(2,10,12),(2,2,4),skin);ell(v,(23,10,12),(2,2,4),skin)
# Receding silver hair wraps sides/back; facial skin is never textured over the scalp.
z,y,x=np.indices(v.occ.shape);hair=v.occ & ((z>22)|((z>17)&(y<11))|((z>13)&((x<5)|(x>20))&(y<13)))
v.rgb[hair]=(159,164,169)
v.rgb[hair&((x+2*y+z)%7<2)]=(201,204,200)
v.rgb[hair&(z<19)]=(104,114,125)
# Eyebrows, whites and black frames on the front surface.
for x0 in [5,15]:
 v.box(x0,x0+5,18,19,15,18,black);v.box(x0+1,x0+4,19,19,16,17,(179,184,170));v.box(x0+3,x0+3,20,20,16,17,(32,34,31))
 v.box(x0,x0+5,17,18,20,20,(89,79,71))
v.box(10,15,19,19,17,17,black)
v.box(2,4,10,18,17,18,black);v.box(21,23,10,18,17,18,black)
v.box(9,16,19,19,7,7,(121,77,60));v.box(10,15,19,19,6,6,(231,166,116))
save('head',v,(-13,-11,0))
v=V(29,17,31)
for zz in range(31):
 for yy in range(17):
  for xx in range(29):
   if ((xx-14)/(11.5+2*zz/30))**2+((yy-8)/7.7)**2<=1:v.set(xx,yy,zz,navy)
v.box(10,18,14,16,3,25,(20,24,31));v.box(14,14,16,16,0,24,(159,165,165))
v.box(7,9,14,16,22,29,edge);v.box(19,21,14,16,22,29,edge)
for xx in [5,22]:v.box(xx,xx+1,15,16,4,11,edge)
v.box(3,25,2,14,0,2,(23,29,42));save('torso',v,(-14,-8,0))
v=V(23,15,10);v.rrect_prism(0,22,0,14,0,9,3,col=(35,38,46));save('pelvis',v,(-11,-7,-4))
for name,L,w,col in [('upperArm',15,9,navy),('forearm',14,8,navy),('thigh',23,10,(37,40,49)),('shin',23,9,(31,35,44))]:
 v=V(w,10,L)
 z,y,x=np.indices(v.occ.shape)
 r=min(w,9)/2-.4
 cap=np.maximum(np.maximum(3-z,z-(L-4)),0)
 mask=((x-(w-1)/2)**2+(y-4.5)**2+cap**2)<=r*r
 v.occ[mask]=True;v.rgb[mask]=col
 v.box(0,1,3,7,1,L-2,tuple(min(255,c+12) for c in col));save(name,v,(-w/2,-5,-L))
v=V(9,13,5);ell(v,(4,6,2),(4,6,2.2),skin);v.box(2,6,7,11,1,3,light);save('hand',v,(-4,-5,-3))
v=V(11,19,6);v.rrect_prism(0,10,0,18,0,5,3,col=(23,27,33));v.box(1,9,2,17,0,1,(67,71,76));save('shoe',v,(-5,-5,0))
v=V(9,9,9);ell(v,(4,4,4),(3.3,3.3,3.3),navy);save('joint',v,(-4,-4,-4))
# Furniture is authored in the same world units as joints and contact targets.
v=V(44,42,63)
v.rrect_prism(3,40,5,37,22,26,4,col=(52,66,69));v.box(4,39,3,7,26,60,(40,53,59))
for xx in [5,35]:v.box(xx,xx+3,5,35,0,22,(51,60,64));v.box(xx,xx+3,6,33,35,38,(77,86,86))
save('chair',v,(-22,-19,0))
v=V(112,48,47);v.rrect_prism(0,111,0,47,43,46,5,col=(136,99,65));v.rrect_prism(2,109,2,45,46,46,4,col=(172,131,88))
for xx in [9,98]:v.box(xx,xx+5,5,40,0,42,(43,53,56))
save('table',v,(-56,23,0))
a.write_rig_manifest(P/'assets/volume/stacks',meta,(112,100,100))
(P/'assets/volume-data.js').write_text('window.VOLUME_PARTS='+json.dumps(parts,separators=(',',':'))+';\n')
print({name:len(f) for name,f in parts.items()})
