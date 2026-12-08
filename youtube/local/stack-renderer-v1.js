/* Deterministic sprite-stacking renderer. Slice layout follows Daniel White's repo.
   Each prop is a strip of 56 horizontal layers; it is NOT a flat animated image. */
window.initStackScene = async function(canvas, chapters, duration) {
  const ctx = canvas.getContext('2d');
  const names = ['chair', 'server', 'question'];
  const sprites = {};
  await Promise.all(names.map(async name => {
    const img = new Image();
    img.src = `assets/sprites/${name}.png`;
    await img.decode();
    const count = name === 'question' ? 12 : 56;
    if (img.width % count) throw new Error(`Invalid slice strip: ${name}`);
    sprites[name] = {img, count, w: img.width / count, h: img.height};
  }));
  const buffer = document.createElement('canvas');
  buffer.width = 160; buffer.height = 180;
  const b = buffer.getContext('2d', {willReadFrequently: true});
  const outlined = document.createElement('canvas');
  outlined.width = 160; outlined.height = 180;
  const o = outlined.getContext('2d');
  const clamp = x => Math.max(0, Math.min(1, x));
  const ease = x => 1 - Math.pow(1 - clamp(x), 3);
  function stack(name, x, y, scale, angle, spacing=1, bloom=1) {
    const {img, count, w, h} = sprites[name];
    b.clearRect(0, 0, 160, 180);
    b.imageSmoothingEnabled = false;
    for (let z=0; z<count; z++) {
      const rise = ease((bloom * (count + 8) - z) / 8);
      if (rise <= 0) continue;
      b.save();
      b.translate(80, 145 - z * spacing * rise);
      b.scale(1, 0.75); b.rotate(angle);
      b.drawImage(img, z*w, 0, w, h, -(w-1)/2, -(h-1)/2, w, h);
      b.restore();
    }
    // Trace the finished alpha once, rather than outlining individual layers.
    const source = b.getImageData(0, 0, 160, 180);
    const result = o.createImageData(160, 180);
    const p=source.data, q=result.data;
    for (let yy=1; yy<179; yy++) for (let xx=1; xx<159; xx++) {
      const i=(yy*160+xx)*4;
      if (p[i+3]) {q[i]=p[i];q[i+1]=p[i+1];q[i+2]=p[i+2];q[i+3]=p[i+3];}
      else if (p[i-4+3] || p[i+4+3] || p[i-640+3] || p[i+640+3]) {
        q[i]=12;q[i+1]=15;q[i+2]=14;q[i+3]=255;
      }
    }
    o.putImageData(result,0,0);
    ctx.imageSmoothingEnabled=false;
    ctx.drawImage(outlined,Math.round(x-80*scale),Math.round(y-145*scale),160*scale,180*scale);
  }
  function plinth(x,y,w=520) {
    ctx.fillStyle='#1C231F';
    ctx.beginPath();ctx.moveTo(x,y-65);ctx.lineTo(x+w/2,y);
    ctx.lineTo(x,y+65);ctx.lineTo(x-w/2,y);ctx.closePath();ctx.fill();
    ctx.fillStyle='#26302A';ctx.beginPath();ctx.moveTo(x-w/2,y);
    ctx.lineTo(x,y+65);ctx.lineTo(x,y+83);ctx.lineTo(x-w/2,y+18);ctx.closePath();ctx.fill();
    ctx.fillStyle='#303A33';ctx.beginPath();ctx.moveTo(x,y+65);
    ctx.lineTo(x+w/2,y);ctx.lineTo(x+w/2,y+18);ctx.lineTo(x,y+83);ctx.closePath();ctx.fill();
  }
  function connector(x,y,t) {
    ctx.strokeStyle='#657366';ctx.lineWidth=3;ctx.setLineDash([9,10]);
    ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(510+(x-510)*(1-ease(t)),970+(y-970)*(1-ease(t)));ctx.stroke();
    ctx.setLineDash([]);
  }
  function label(text,x,y,color='#F5F1E7') {
    ctx.fillStyle=color;ctx.font='600 31px Inter';ctx.textAlign='center';ctx.fillText(text,x,y);
  }
  function renderAt(time) {
    const t=Math.max(0,Math.min(time,duration));
    const index=Math.max(0,chapters.findIndex((s,i)=>t>=s.start && (i===chapters.length-1 || t<chapters[i+1].start)));
    const shot=chapters[index], u=t-shot.start;
    const spin=-0.45+u*0.10;
    ctx.clearRect(0,0,1080,1920);
    // The stage stays in contact across the cuts; props supply the narrative motion.
    if(index!==11) plinth(510,1010,index===4?650:540);
    if(index===0) {
      stack('chair',510-ease((u-0.65)/1.5)*1050,970,6,spin);
      if(u>1.4) {ctx.strokeStyle='#EF806C';ctx.lineWidth=8;ctx.beginPath();ctx.moveTo(355,920);ctx.lineTo(665,1040);ctx.stroke();}
    } else if(index===1) {
      stack('chair',510+(1-ease(u/0.8))*900,970,6,spin+0.8*(1-ease(u/1.2)));
    } else if(index===2) {
      stack('chair',510,970,6,-0.25+u*0.08);
    } else if(index===3) {
      stack('chair',510-ease((u-1.0)/2.3)*950,970,6,spin);
      if(u>2) label('THE DOOR CLOSES',510,1055,'#EF806C');
    } else if(index===4) {
      const locations=[[285,790,'INVESTORS'],[735,790,'INDUSTRY'],[510,1030,'TRUMP']];
      locations.forEach(([x,y,text],i)=>{
        const a=ease((u-i*1.05)/0.65);
        if(a>0) {connector(x,y-25,a);stack('server',x,y,3,-0.55+i*0.40,1,a);label(text,x,y+85);}
      });
    } else if(index===5) {
      stack('server',230,1010,3,-0.7,1,ease(u/0.8));
      stack('server',790,1010,3,0.7,1,ease(u/0.8));
      stack('chair',510,970,6,-0.7+u*0.10,1,ease((u-0.2)/0.9));
      if(u>2) label('BOARD CONFIDENCE',510,1085,'#FFBB59');
    } else if(index===6) {
      stack('server',360,1000,4,-0.6+u*0.05,1,ease(u/0.75));
      stack('server',650,945-ease(u/1.2)*35,4,0.4+u*0.05,1,ease((u-0.25)/0.75));
    } else if(index===7) {
      const half=u/(shot.end-shot.start);
      stack('chair',510,970,6,spin,half>0.5?1.2:1);
      label(half<0.5?'COMEBACK: YES':'CLEAN SLATE: NO',510,1065,half<0.5?'#8DCE49':'#EF806C');
    } else if(index===8) {
      stack('chair',510,1030,5,-0.5+u*0.12,1+ease(u/1.4)*0.8);
      label('INVESTIGATION CONTINUES',510,1090,'#FFBB59');
    } else if(index===9) {
      stack('server',290,1010,3,-0.6+u*0.04,1,ease(u/0.8));
      stack('chair',600,995,5,-0.2+u*0.07,1,ease((u-0.2)/0.8));
      label('DELIVERY',285,1090);label('TRUST',650,1090);
    } else if(index===10) {
      stack('chair',510,970,6,-0.35+u*0.15);
      ctx.fillStyle='#FFBB59';ctx.font='700 140px Archivo Black';ctx.textAlign='center';
      if(u>0.6)ctx.fillText('?',775,745+Math.sin(u)*8);
    } else {
      const settle=ease(u/0.85);
      stack('question',510,660,6,0.02*(1-settle),0.25+(1-settle)*2,Math.max(.08,settle));
    }
  }
  window.addEventListener('hf-seek',e=>renderAt(e.detail.time));
  renderAt(0);
  return renderAt;
};
