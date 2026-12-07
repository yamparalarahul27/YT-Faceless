/* Rigid articulated voxel parts; continuous 3D transforms and shared world-depth sorting. */
window.initVolumeTest=function(canvas){
 const ctx=canvas.getContext('2d'),parts=window.VOLUME_PARTS;
 const add=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]);
 const mul=(a,s)=>a.map(v=>v*s),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
 const norm=a=>mul(a,1/(Math.hypot(...a)||1));
 const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 const clamp=x=>Math.max(0,Math.min(1,x)),smooth=x=>{x=clamp(x);return x*x*(3-2*x);};
 const lerp=(a,b,t)=>a+(b-a)*t;
 const rot=(p,yaw)=>[p[0]*Math.cos(yaw)+p[1]*Math.sin(yaw),-p[0]*Math.sin(yaw)+p[1]*Math.cos(yaw),p[2]];
 const az=-.28,scale=7.2;
 const camera=[Math.sin(az)*.866,Math.cos(az)*.866,.5];
 const light=norm([-.6,.35,1]);
 const project=p=>[540+(p[0]*Math.cos(az)-p[1]*Math.sin(az))*scale,1230+(p[0]*Math.sin(az)+p[1]*Math.cos(az))*.5*scale-p[2]*.866*scale];
 let faces=[];
 function instance(name,position,yaw=0,basis=null){
  const transform=p=>basis?add(add(mul(basis[0],p[0]),mul(basis[1],p[1])),mul(basis[2],p[2])):rot(p,yaw);
  for(const [vertices,normal,color] of parts[name]){
   const n=transform(normal);if(dot(n,camera)<.01)continue;
   const world=vertices.map(p=>add(transform(p),position));
   const center=mul(world.reduce((a,p)=>add(a,p),[0,0,0]),.25);
   const brightness=.43+.57*Math.max(0,dot(n,light));
   faces.push({points:world.map(project),depth:dot(center,camera),color:`rgb(${color.map(c=>Math.round(c*brightness)).join(',')})`});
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
  ctx.fillStyle='#101e27';ctx.fillRect(0,0,1080,1920);
  const g=ctx.createLinearGradient(0,500,0,1700);g.addColorStop(0,'#263e45');g.addColorStop(1,'#10202a');
  ctx.fillStyle=g;ctx.fillRect(0,500,1080,1420);
  for(let x=-160;x<=160;x+=20){const a=project([x,-70,0]),b=project([x,130,0]);line(a,b,'#345057');}
  for(let y=-60;y<=120;y+=20)line(project([-170,y,0]),project([170,y,0]),'#345057');
  // Architectural fins keep the portrait set filled without clutter behind the actor.
  ctx.fillStyle='#1a303a';ctx.fillRect(35,390,1010,270);
  for(let x=65;x<1040;x+=70){ctx.fillStyle='#36505a';ctx.fillRect(x,410,8,225);}
 }
 function line(a,b,color){ctx.strokeStyle=color;ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(...a);ctx.lineTo(...b);ctx.stroke();}
 function shadow(position,rx,ry,alpha){
  const p=project(position);ctx.save();ctx.translate(...p);ctx.rotate(-.1);
  ctx.fillStyle=`rgba(0,6,10,${alpha})`;ctx.beginPath();ctx.ellipse(0,0,rx*scale,ry*scale,0,0,Math.PI*2);ctx.fill();ctx.restore();
 }
 function render(t){
  t=Math.max(0,Math.min(12,t));floor();faces=[];
  const walking=smooth((t-1.8)/3),travel=48*walking;
  const rootX=-48+travel;
  const sit=smooth((t-5.8)/1.65)*(1-smooth((t-8.7)/1.8));
  const yaw=Math.PI/2*smooth((t-.55)/1.05)*(1-smooth((t-4.9)/.75));
  const headYaw=Math.PI/2*smooth((t-.35)/1.05)*(1-smooth((t-4.72)/.75));
  const rootY=20*(1-sit),hipZ=46-15*sit;
  const root=[rootX,rootY,0],hip=add(root,[0,0,hipZ]);
  const world=p=>add(root,rot(p,yaw));
  const walkActive=t>1.8&&t<4.8;
  const phase=travel/12*2*Math.PI;
  shadow([rootX+5,rootY-2,0],17,5,.28);shadow([0,0,0],23,8,.22);shadow([0,45,0],58,14,.16);
  instance('chair',[0,0,0]);instance('table',[0,0,0]);
  instance('pelvis',hip,yaw);instance('torso',hip,yaw);
  // Neck and head are part of one hierarchy; head yaw anticipates the pelvis.
  instance('head',add(hip,[0,0,31]),headYaw);
  for(const side of [-1,1]){
   const offset=side<0?0:.5,cycle=travel/12+offset,frac=cycle-Math.floor(cycle);
   const anchor=(Math.floor(cycle)-offset)*12+6;
   const swing=smooth((frac-.6)/.4);
   const forward=walkActive?anchor+12*swing-travel:0;
   const lift=walkActive&&frac>.6?4*Math.sin((frac-.6)/.4*Math.PI):0;
   const foot=walkActive?world([side*6,forward,2+lift]):add([rootX,20,2],rot([side*6,0,0],yaw));
   const legHip=add(hip,rot([side*6,0,0],yaw));
   const knee=ik(legHip,foot,23,23,rot([0,1,0],yaw));
   limb('thigh',legHip,knee,yaw);limb('shin',knee,foot,yaw);
   instance('shoe',sub(foot,[0,0,2]),yaw);
   const shoulder=add(hip,rot([side*17,0,27],yaw));
   const contact=smooth((t-5.5)/.55)*(1-smooth((t-9.4)/.7));
   const armSwing=walkActive?Math.sin(phase+offset*Math.PI*2)*5:0;
   const free=add(shoulder,rot([0,armSwing,-27],yaw));
   const target=[side*18,27,50];
   const hand=free.map((v,i)=>lerp(v,target[i],contact));
   const elbow=ik(shoulder,hand,15,14,rot([0,-1,-.3],yaw));
   instance('joint',shoulder,yaw);instance('joint',elbow,yaw);
   limb('upperArm',shoulder,elbow,yaw);limb('forearm',elbow,hand,yaw);
   const wrist=-(1-contact)*Math.PI/2;
   instance('hand',hand,0,[rot([1,0,0],yaw),rot([0,Math.cos(wrist),Math.sin(wrist)],yaw),rot([0,-Math.sin(wrist),Math.cos(wrist)],yaw)]);
  }
  faces.sort((a,b)=>a.depth-b.depth);
  for(const f of faces){ctx.fillStyle=f.color;ctx.beginPath();f.points.forEach((p,i)=>i?ctx.lineTo(...p):ctx.moveTo(...p));ctx.closePath();ctx.fill();ctx.strokeStyle=f.color;ctx.lineWidth=.45;ctx.stroke();}
  ctx.fillStyle='#e8eee5';ctx.font='600 25px Arial';ctx.textAlign='center';
  ctx.fillText('ARTICULATED VOLUME • MOTION TEST',540,170);
  ctx.font='48px Archivo Black';ctx.fillText(t<1.8?'TURN':t<4.9?'WALK':t<5.8?'ALIGN':t<7.6?'SIT':t<8.7?'CONTACT':t<10.6?'STAND':'SETTLE',540,255);
  ctx.font='26px Arial';ctx.fillStyle='#a8c0bc';
  ctx.fillText('Continuous 3D yaw · Jointed limbs · Shared world depth',540,1590);
  const labels=['TURN','WALK','SIT','STAND'];
  labels.forEach((label,i)=>{ctx.fillStyle='#28454b';ctx.fillRect(145+i*210,1690,175,4);ctx.fillStyle='#b6c9c3';ctx.font='22px Arial';ctx.fillText(label,232+i*210,1735);});
  ctx.fillStyle='#a3d171';ctx.fillRect(145,1690,805*t/12,4);
 }
 window.addEventListener('hf-seek',e=>render(e.detail.time));render(0);return render;
};
