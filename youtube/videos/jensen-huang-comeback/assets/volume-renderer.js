/* Rigid articulated voxel parts; continuous 3D transforms and shared world-depth sorting. */
window.createVolumeScene=function(canvas){
 const ctx=canvas.getContext('2d'),parts=window.VOLUME_PARTS;
 const add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]);
 const mul=(a,s)=>a.map(v=>v*s),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
 const norm=a=>mul(a,1/(Math.hypot(...a)||1));
 const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 const clamp=x=>Math.max(0,Math.min(1,x)),smooth=x=>{x=clamp(x);return x*x*(3-2*x);};
 const lerp=(a,b,t)=>a+(b-a)*t;
 const rot=(p,yaw)=>[p[0]*Math.cos(yaw)+p[1]*Math.sin(yaw),-p[0]*Math.sin(yaw)+p[1]*Math.cos(yaw),p[2]];
 let az=-.28,scale=8.1,originY=1290,outfit="return";
 let camera=[Math.sin(az)*.866,Math.cos(az)*.866,.5];
 const light=norm([-.6,.35,1]);
 const project=p=>[540+(p[0]*Math.cos(az)-p[1]*Math.sin(az))*scale,originY+(p[0]*Math.sin(az)+p[1]*Math.cos(az))*.5*scale-p[2]*.866*scale];
 let faces=[];
 function instance(name,position,yaw=0,basis=null){
  const transform=p=>basis?add(add(mul(basis[0],p[0]),mul(basis[1],p[1])),mul(basis[2],p[2])):rot(p,yaw);
  for(const [vertices,normal,color] of parts[name]){
   const n=transform(normal);if(dot(n,camera)<.01)continue;
   const world=vertices.map(p=>add(transform(p),position));
   const center=mul(world.reduce((a,p)=>add(a,p),[0,0,0]),.25);
   const brightness=.57+.43*Math.max(0,dot(norm(n),light));
   let paint=color;
   if(outfit==='leather'&&['torso','upperArm','forearm','joint'].includes(name)){const l=(color[0]+color[1]+color[2])/3;paint=[l*.8,l*.82,l*.87];}
   faces.push({points:world.map(project),depth:dot(center,camera),color:`rgb(${paint.map(c=>Math.round(c*brightness)).join(',')})`});
  }
 }
 function limb(name,from,to,yaw){
  const z=norm(sub(from,to));let x=rot([1,0,0],yaw);
  x=norm(sub(x,mul(z,dot(x,z))));const y=norm(cross(z,x));
  const length=Math.hypot(...sub(to,from));
  const original=name==='upperArm'?15:name==='forearm'?14:23;
  instance(name,from,0,[x,y,mul(z,length/original)]);
 }
 function ik(a,b,l1,l2,bend){
  const delta=sub(b,a),distance=Math.min(l1+l2-.001,Math.hypot(...delta));
  const direction=norm(delta),along=(l1*l1-l2*l2+distance*distance)/(2*distance);
  const h=Math.sqrt(Math.max(0,l1*l1-along*along));
  const perpendicular=norm(sub(bend,mul(direction,dot(bend,direction))));
  return add(add(a,mul(direction,along)),mul(perpendicular,h));
 }
 function floor(){
  ctx.save();ctx.beginPath();ctx.rect(0,925,1080,995);ctx.clip();
  for(let x=-160;x<=160;x+=24)line(project([x,-100,0]),project([x,170,0]),'#2c454a');
  for(let y=-90;y<=170;y+=24)line(project([-170,y,0]),project([170,y,0]),'#2c454a');
  ctx.restore();
 }
 function line(a,b,color){ctx.strokeStyle=color;ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(...a);ctx.lineTo(...b);ctx.stroke();}
 function shadow(position,rx,ry,alpha){
  const p=project(position);ctx.save();ctx.translate(...p);ctx.rotate(-.1);
  ctx.fillStyle=`rgba(0,6,10,${alpha})`;ctx.beginPath();ctx.ellipse(0,0,rx*scale,ry*scale,0,0,Math.PI*2);ctx.fill();ctx.restore();
 }
 function render(i,u){
  const board=[2,5,7,8,9].includes(i);
  az=board?-.28:-.12;scale=board?8.1:9.0;originY=board?1290:1280;
  camera=[Math.sin(az)*.866,Math.cos(az)*.866,.5];outfit=[0,3].includes(i)?'leather':'return';
  floor();faces=[];
  let rootX=0,yaw=0,headYaw=0,sit=0,contact=0,travel=0,walkActive=false;
  if(i===0)headYaw=-.08*smooth(u/.7);
  if(i===1){
   travel=55*smooth(u/1.45);rootX=55-travel;walkActive=u<1.45;
   yaw=-Math.PI/2*(1-smooth((u-.95)/.7));headYaw=-Math.PI/2*(1-smooth((u-.75)/.7));
  }
  if(i===3){
   yaw=Math.PI/2*smooth((u-.65)/.8);headYaw=Math.PI/2*smooth((u-.45)/.8);
   travel=125*smooth((u-1.45)/3);rootX=travel;walkActive=u>1.45&&u<4.45;
  }
  if(i===5){sit=smooth((u-.4)/1.4);contact=smooth((u-.15)/.5);}
  if([7,8].includes(i)){sit=1;contact=1;}
  if(i===9){sit=1-smooth(u/1.25);contact=1-smooth((u-.7)/.55);}
  const rootY=20*(1-sit),hipZ=46-15*sit,root=[rootX,rootY,0],hip=add(root,[0,0,hipZ]);
  const world=p=>add(root,rot(p,yaw));
  const phase=travel/12*2*Math.PI;
  shadow([rootX+5,rootY-2,0],17,5,.28);
  if(board){
   shadow([0,0,0],23,8,.22);shadow([0,45,0],50,14,.16);
   instance('chair',[0,0,0]);instance('table',[0,0,0],0,[[.85,0,0],[0,1,0],[0,0,1]]);
  }
  instance('pelvis',hip,yaw);instance('torso',hip,yaw);
  instance('head',add(hip,[0,0,31]),headYaw);
  for(const side of [-1,1]){
   const offset=side<0?0:.5,cycle=travel/12+offset,frac=cycle-Math.floor(cycle);
   const anchor=(Math.floor(cycle)-offset)*12+6,swing=smooth((frac-.6)/.4);
   const forward=walkActive?anchor+12*swing-travel:0;
   const lift=walkActive&&frac>.6?4*Math.sin((frac-.6)/.4*Math.PI):0;
   const foot=walkActive?world([side*6,forward,2+lift]):add([rootX,20,2],rot([side*6,0,0],yaw));
   const legHip=add(hip,rot([side*6,0,0],yaw));
   const knee=ik(legHip,foot,23,23,rot([0,1,0],yaw));
   limb('thigh',legHip,knee,yaw);limb('shin',knee,foot,yaw);instance('shoe',sub(foot,[0,0,2]),yaw);
   const shoulder=add(hip,rot([side*16,0,27],yaw));
   const armSwing=walkActive?Math.sin(phase+offset*Math.PI*2)*5:0;
   const free=add(shoulder,rot([0,armSwing,-27],yaw));
   const target=[side*18,27,50],hand=free.map((v,j)=>lerp(v,target[j],contact));
   const elbow=ik(shoulder,hand,15,14,rot([0,-1,-.3],yaw));
   instance('joint',shoulder,yaw);instance('joint',elbow,yaw);
   limb('upperArm',shoulder,elbow,yaw);limb('forearm',elbow,hand,yaw);
   const wrist=-(1-contact)*Math.PI/2;
   instance('hand',hand,0,[rot([1,0,0],yaw),rot([0,Math.cos(wrist),Math.sin(wrist)],yaw),rot([0,-Math.sin(wrist),Math.cos(wrist)],yaw)]);
  }
  faces.sort((a,b)=>a.depth-b.depth);
  for(const f of faces){ctx.fillStyle=f.color;ctx.beginPath();f.points.forEach((p,i)=>i?ctx.lineTo(...p):ctx.moveTo(...p));ctx.closePath();ctx.fill();ctx.strokeStyle=f.color;ctx.lineWidth=.45;ctx.stroke();}
 }
 return render;
};
