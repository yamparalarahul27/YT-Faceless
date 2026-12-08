from pathlib import Path
p=Path('/Users/yamparalarahul/Desktop/YRahulYT/youtube/videos/jensen-huang-comeback/assets/stack-renderer.js');s=p.read_text();a=s.index('  function actor(');b=s.index('  function renderAt(',a)
s=s[:a]+'''  // Jointed identity-texture rig over the sprite-stacked environment.
  function actor(outfit,x,floor,scale,u,pose={}) {
    const image=faces[outfit],k=scale*96/image.height;
    const sit=pose.sit||0,walk=pose.walk||0,phase=pose.phase||0;
    const stride=Math.sin(phase)*walk;
    const hipY=floor-35*k+sit*13*k-Math.max(0,Math.sin(phase*2))*walk*k;
    shadow(x,floor+6,scale*17);
    ctx.save();ctx.translate(x,hipY);ctx.scale(k,k);ctx.imageSmoothingEnabled=false;
    function part(sx,sy,w,h,px,py,angle=0,pivotX=0,pivotY=0) {
      ctx.save();ctx.translate(px,py);ctx.rotate(angle);
      ctx.drawImage(image,sx,sy,w,h,-pivotX,-pivotY,w,h);ctx.restore();
    }
    [-1,1].forEach(side=>{
      const swing=Math.sin(phase+(side<0?0:Math.PI))*walk,hipX=side*8;
      const footX=hipX+swing*9+sit*side*7,footY=(floor-hipY)/k-Math.max(0,swing)*7;
      const kneeX=hipX+sit*side*12+swing*3,kneeY=16-sit*8,sx=side<0?15:32;
      const limb=(sy,h,ax,ay,bx,by)=>{
        const length=Math.hypot(bx-ax,by-ay);
        ctx.save();ctx.translate(ax,ay);ctx.rotate(-Math.atan2(bx-ax,by-ay));
        ctx.drawImage(image,sx,sy,17,h,-8,0,17,length+1);ctx.restore();
      };
      limb(93,17,hipX,0,kneeX,kneeY);limb(110,19,kneeX,kneeY,footX,footY);
    });
    ctx.save();ctx.rotate((pose.lean||0)+stride*.018);
    part(0,51,15,43,-17,-41,-stride*.16-sit*.28,10,2);
    part(49,51,15,43,17,-41,stride*.16+sit*.28,4,2);
    part(14,46,36,48,-18,-46);
    part(0,0,64,49,-32,-93+(pose.nod||0));
    ctx.restore();ctx.restore();
  }
''' +s[b:]
s=s.replace("        actor([0,3].includes(i)?'leather':'return',540,1345,9.0,t,false,0);",'''        let x=540,size=9.0,floor=1345,pose={};
        if(i===0)pose={lean:-.025*ease(u/.5),nod:Math.sin(Math.min(u,1)*Math.PI)*1.2};
        if(i===1){
          const arrival=ease(u/1.65);
          x=mix(760,540,arrival);size=mix(7.7,9,arrival);floor=mix(1220,1345,arrival);
          pose={walk:1-ease((u-1.1)/.55),phase:u*9};
        }
        if(i===3){
          const leaving=clamp((u-1.5)/3.1);
          x=mix(540,1330,leaving);pose={walk:leaving>0&&leaving<1?1:0,phase:(u-1.5)*10,lean:.04};
        }
        if([2,5,7,8].includes(i)){
          const sitting=i===5?ease((u-.35)/1.1):1;
          stack('chair',540,1335,6.5,0);pose={sit:sitting,lean:.045*Math.sin(sitting*Math.PI)};
        }
        if(i===9){
          const standing=ease(u/1.1);stack('chair',540,1335,6.5,0);
          pose={sit:1-standing,lean:.08*Math.sin(standing*Math.PI)};
        }
        if(i===10)pose={lean:-.025*ease(u/.7),nod:ease(u/.7)};
        actor([0,3].includes(i)?'leather':'return',x,floor,size,u,pose);''')
p.write_text(s)
