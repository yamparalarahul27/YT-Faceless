/* Sprite-stacked character short. All props are horizontal layer strips.
   Four-view carving and VoxelVolume generation use danielwh2/sprite-stacking. */
window.initStackScene = async function(canvas, chapters, duration) {
  const ctx=canvas.getContext('2d');
  const manifest={
    server:{count:56,file:'server.png'}, chair:{count:56,file:'chair.png'},
    question:{count:12,file:'question.png'},
    'jensen-leather':{count:96,file:'jensen-leather.png'},
    'jensen-return':{count:96,file:'jensen-return.png'}, ...window.ENV_STACKS
  };
  const sprites={};
  await Promise.all(Object.entries(manifest).map(async ([name,data])=>{
    const img=new Image(); img.src=`assets/sprites/${data.file}`; await img.decode();
    if(img.width%data.count)throw new Error(`Invalid slice count: ${name}`);
    sprites[name]={...data,img,w:img.width/data.count,h:img.height};
  }));
  const logo=new Image();logo.src='assets/brand/nvidia.svg';await logo.decode();
  const faces={};
  await Promise.all(['leather','return'].map(async outfit=>{
    const image=new Image();image.src=`assets/sprites/jensen-${outfit}-front.png`;await image.decode();faces[outfit]=image;
  }));
  const clamp=x=>Math.max(0,Math.min(1,x));
  const ease=x=>1-Math.pow(1-clamp(x),3);
  const mix=(a,b,t)=>a+(b-a)*t;
  const cache=new Map();
  const native=document.createElement('canvas');native.width=256;native.height=256;
  const b=native.getContext('2d',{willReadFrequently:true});
  function makeStack(name,angle,spacing,bloom,walk=0,lean=0) {
    const {img,w,h,count}=sprites[name];
    const key=[name,angle.toFixed(3),spacing.toFixed(2),bloom.toFixed(3),walk.toFixed(2),lean.toFixed(2)].join(':');
    if(cache.has(key))return cache.get(key);
    b.clearRect(0,0,256,256);b.imageSmoothingEnabled=false;
    for(let z=0;z<count;z++) {
      if(name.startsWith('jensen')&&z>=27)continue;
      const reveal=ease((bloom*(count+8)-z)/8);if(!reveal)continue;
      const sway=lean*Math.pow(z/count,2);
      b.save();b.translate(128+sway,210-z*spacing*reveal);
      b.scale(1,.75);b.rotate(angle);
      if(name.startsWith('jensen')&&z<25&&walk) {
        const step=Math.sin(walk)*1.3*(1-z/32);
        b.drawImage(img,z*w,0,w/2,h,-(w-1)/2-step,-(h-1)/2,w/2,h);
        b.drawImage(img,z*w+w/2,0,w/2,h,.5+step,-(h-1)/2,w/2,h);
      } else b.drawImage(img,z*w,0,w,h,-(w-1)/2,-(h-1)/2,w,h);
      b.restore();
    }
    const source=b.getImageData(0,0,256,256), p=source.data;
    const out=document.createElement('canvas');out.width=256;out.height=256;
    const o=out.getContext('2d'), result=o.createImageData(256,256),q=result.data;
    for(let y=1;y<255;y++)for(let x=1;x<255;x++) {
      const i=(y*256+x)*4;
      if(p[i+3]){q[i]=p[i];q[i+1]=p[i+1];q[i+2]=p[i+2];q[i+3]=p[i+3];}
      else if(p[i-1]||p[i+7]||p[i-1021]||p[i+1027]){
        q[i]=10;q[i+1]=17;q[i+2]=20;q[i+3]=255;
      }
    }
    o.putImageData(result,0,0);
    if(cache.size>180)cache.clear();cache.set(key,out);return out;
  }
  function stack(name,x,y,scale,angle=0,spacing=1,bloom=1,walk=0,lean=0) {
    const image=makeStack(name,angle,spacing,bloom,walk,lean);
    ctx.imageSmoothingEnabled=false;
    ctx.drawImage(image,Math.round(x-128*scale),Math.round(y-210*scale),256*scale,256*scale);
  }
  function poly(points,color) {
    ctx.fillStyle=color;ctx.beginPath();points.forEach(([x,y],i)=>i?ctx.lineTo(x,y):ctx.moveTo(x,y));ctx.closePath();ctx.fill();
  }
  function line(x1,y1,x2,y2,color,width=2) {
    ctx.strokeStyle=color;ctx.lineWidth=width;ctx.beginPath();ctx.moveTo(x1,y1);ctx.lineTo(x2,y2);ctx.stroke();
  }
  function text(value,x,y,size=30,color='#F5F1E7',weight=600) {
    ctx.fillStyle=color;ctx.font=`${weight} ${size}px Inter`;ctx.textAlign='center';ctx.fillText(value,x,y);
  }
  function shadow(x,y,w=150) {
    ctx.fillStyle='rgba(3,9,12,.45)';ctx.beginPath();ctx.ellipse(x,y,w,24,0,0,Math.PI*2);ctx.fill();
  }
  function ground(kind,pan=0) {
    const horizon=kind==='campus'?825:735;
    const sky=ctx.createLinearGradient(0,0,0,horizon);
    sky.addColorStop(0,'#0B1C24');sky.addColorStop(1,'#28494D');
    ctx.fillStyle=sky;ctx.fillRect(0,0,1080,horizon);
    const glow=ctx.createLinearGradient(0,580,0,1920);
    glow.addColorStop(0,'#142329');glow.addColorStop(1,kind==='campus'?'#253A3A':'#10222B');
    ctx.fillStyle=glow;ctx.fillRect(0,horizon,1080,1920-horizon);
    const vanish=510+pan;
    for(let x=-1800;x<2600;x+=280)line(vanish+(x-vanish)*.08,horizon,x,1920,'#324949',1);
    [850,940,1060,1220,1450,1770].forEach(y=>{
      if(y>horizon)line(0,y,1080,y,kind==='campus'?'#3C5150':'#2B4247',1);
    });
  }
  function campus(u,bright=true,pan=0) {
    ground('campus',pan);
    // Tall peripheral architecture makes the set portrait-native, beyond the pavilion.
    [[-80,120,210,870],[930,70,230,940]].forEach(([x,y,w,h])=>{
      ctx.fillStyle='#173038';ctx.fillRect(x,y,w,h);
      for(let yy=y+35;yy<y+h;yy+=62)for(let xx=x+22;xx<x+w-18;xx+=48){
        ctx.fillStyle='#355A5D';ctx.fillRect(xx,yy,14,28);
      }
    });
    // A layered architectural pavilion, not a photo reconstruction of an office.
    ctx.save();ctx.translate(pan,0);
    shadow(510,1025,450);stack('campus',510,1000,5.4,-.06);
    // Official mark mounted as a decal, kept separate from voxel sampling.
    ctx.drawImage(logo,315,700,180,132);
    if(bright) {
      line(110,929,917,929,'#77B43B',4);
      for(let i=0;i<4;i++){
        ctx.fillStyle='#76B900';ctx.fillRect(170+i*190,977,40,4);
      }
    }
    stack('planter',105,1120,3.7,-.4);stack('planter',925,1145,4,.35);
    ctx.restore();
  }
  function room(kind,u) {
    ground(kind);
    // Receding walls and ceiling define one consistent room, with a usable aisle.
    poly([[0,0],[150,680],[150,1090],[0,1600]],'#182D36');
    poly([[1080,0],[880,680],[880,1090],[1080,1600]],'#142832');
    poly([[0,0],[1080,0],[880,680],[150,680]],'#152B34');
    [180,365,715,900].forEach(x=>line(x,0,mix(x,540,.7),600,'#436668',5));
    for(let y=0;y<3;y++){
      line(32,640+y*90,148,706+y*70,'#53746D',3);
      line(1048,640+y*90,882,706+y*70,'#3E635B',3);
    }
    ctx.fillStyle='#1D383E';ctx.fillRect(150,680,730,290);
    ctx.fillStyle='#0D2025';ctx.fillRect(235,706,560,205);
    ctx.drawImage(logo,445,695,130,96);
    if(kind==='factory') {
      for(let row=0;row<3;row++) {
        const scale=2.2+row*.55, y=830+row*120;
        const offset=28*Math.sin(.2*u);
        stack('server',220-row*38+offset,y,scale,-.2);
        stack('server',800+row*38-offset,y,scale,.2);
        line(300-row*30,y+20,360-row*10,y+80,'#5F9A32',3);
        line(720+row*30,y+20,660+row*10,y+80,'#5F9A32',3);
      }
      // Status light pulse is deterministic, subtle and tied to the room.
      ctx.fillStyle=`rgba(118,185,0,${.05+.025*Math.sin(u*1.6)})`;ctx.fillRect(0,680,1080,550);
    } else {
      stack('chair',210,930,2.3,-.7);stack('chair',810,930,2.3,.7);
      shadow(510,1095,300);stack('table',510,1050,5.8,-.03);
    }
  }
  function actor(outfit,x,y,scale,u,walking=false,lean=0) {
    shadow(x,y+40,scale*22);
    const step=walking?u*9:0;
    const breath=walking?Math.abs(Math.sin(step))*.5:Math.sin(u*1.3)*.25;
    const baseY=y-breath*scale;
    stack(`jensen-${outfit}`,x,baseY,scale,.04+Math.sin(u*.45)*.045,1,1,step,lean);
    // Frontal identity/wardrobe decal: face, collar and zipper remain crisp over the carved hull.
    // It shares the actor's origin, breathing and lean; no detached screen-space motion.
    const face=faces[outfit], ratio=96/face.height;
    const headH=Math.round(face.height*.72), dw=face.width*ratio*scale, dh=headH*ratio*scale;
    ctx.save();ctx.translate(x+lean*scale,baseY-95*scale);ctx.rotate(lean*.012);
    ctx.imageSmoothingEnabled=false;
    ctx.drawImage(face,0,0,face.width,headH,Math.round(-dw/2),0,Math.round(dw),Math.round(dh));ctx.restore();
  }
  function stamp(value,x,y,color) {
    ctx.save();ctx.translate(x,y);ctx.rotate(-.08);
    ctx.strokeStyle=color;ctx.lineWidth=4;ctx.strokeRect(-175,-33,350,66);
    text(value,0,13,34,color,700);ctx.restore();
  }
  function renderAt(time) {
    const t=Math.max(0,Math.min(time,duration));
    const i=Math.max(0,chapters.findIndex((s,j)=>t>=s.start&&(j===chapters.length-1||t<chapters[j+1].start)));
    const shot=chapters[i],u=t-shot.start;
    ctx.clearRect(0,0,1080,1920);
    ctx.save();
    if(i!==11){
      const base=i===4?1.08:i===6||i===9?1.53:1.68;
      const push=i===3?1.72-.10*ease(u/4):base+.065*ease(u/Math.max(1,shot.end-shot.start));
      ctx.translate(540,1100);ctx.scale(push,push);ctx.translate(-540,-1100);
    }
    if(i===0) {
      campus(u,false,-10*ease(u/3));
      const leave=ease((u-.7)/2.0);
      actor('leather',mix(590,65,leave),1210,6.0,u,leave>0,leave*-1.8);

    } else if(i===1) {
      campus(u,true,16*ease(u/2));
      const enter=ease(u/.9);
      actor('return',mix(900,550,enter),1220,6.3,u,u<1,1-enter);

    } else if(i===2) {
      room('boardroom',u);actor('return',680,1210,6.0,u);
      stack('folder',350,1020,3.4,-.5);
    } else if(i===3) {
      campus(u,false);
      const exit=ease((u-1.2)/2.4);
      actor('leather',mix(610,-180,exit),1210,6.0,u,exit>0,-exit*2);
      const close=ease((u-2.2)/1.3);
      ctx.fillStyle='#293F44';ctx.fillRect(430,838,close*75,150);ctx.fillRect(590-close*75,838,close*75,150);
      if(u>3)stamp('NO RETURN',510,1030,'#EF806C');
    } else if(i===4) {
      room('boardroom',u);
      const items=[['coins',390,780,'INVESTORS',710],['chip',650,1015,'INDUSTRY',315],['civic',420,1240,'TRUMP',735]];
      line(390,800,650,1015,'#5A826F',4);line(650,1015,420,1240,'#5A826F',4);
      items.forEach(([name,x,y,label,lx],j)=>{
        const cue=shot.pressureCues?shot.pressureCues[j]:j*1.1;
        const build=ease((u-cue)/.45);
        if(build>0){stack(name,x,y,4,-.25+j*.25,1,build);text(label,lx,y-35,40,'#D8E2CE');}
      });
    } else if(i===5) {
      room('boardroom',u);
      actor('return',660,1210,6.0,u);
      const govAt=shot.govAt||4.7;
      if(u<govAt){
        stack('folder',310,1005,3.5,-.4);
      }else{
        stack('civic',325,980,3.7,-.2,1,ease((u-govAt)/.45));
      }
    } else if(i===6) {
      room('factory',u);
      actor('return',550,1265,6.0+ease(u/3)*.15,u);
    } else if(i===7) {
      room('boardroom',u);actor('return',660,1210,6.0,u);
      // The headline asks the question; narration and captions answer without a competing overlay.
    } else if(i===8) {
      room('boardroom',u);actor('return',680,1220,5.9,u);
      stack('folder',325,1025,5,-.15+u*.05,1+ease(u/1.4)*.3);

    } else if(i===9) {
      room('factory',u);
      actor('return',mix(600,530,ease(u/3)),1240,6.0+ease(u/4)*.25,u,u<2,.3);
    } else if(i===10) {
      campus(u,true);
      actor('return',510,1210,6.1,u);
      ctx.fillStyle='#FFBB59';ctx.font='700 150px Archivo Black';ctx.textAlign='center';
      if(u>.4)ctx.fillText('?',800,785);
    } else {
      const settle=ease(u/.85);
      // The last scene resolves to the original series identity.
      stack('question',510,660,6,.02*(1-settle),.25+(1-settle)*2,Math.max(.08,settle));
    }
    ctx.restore();
    // Ground illumination continues below the platform's UI, where no essential copy lives.
    if(i!==11){
      const upper=ctx.createLinearGradient(0,0,0,390);
      upper.addColorStop(0,'rgba(5,15,21,.6)');upper.addColorStop(1,'rgba(5,15,21,0)');
      ctx.fillStyle=upper;ctx.fillRect(0,0,1080,390);
      const shade=ctx.createLinearGradient(0,1140,0,1430);
      shade.addColorStop(0,'rgba(12,23,28,0)');shade.addColorStop(1,'rgba(12,23,28,.85)');
      ctx.fillStyle=shade;ctx.fillRect(0,1140,1080,780);
    }
  }
  window.addEventListener('hf-seek',e=>renderAt(e.detail.time));renderAt(0);return renderAt;
};
