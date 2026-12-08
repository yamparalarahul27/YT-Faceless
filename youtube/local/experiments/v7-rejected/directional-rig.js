/* Continuous cylindrical reprojection of the original orthographic artwork.
   This remains a texture rig, not a full human voxel mesh. No opacity crossfade. */
window.createDirectionalRig=function(front,side){
  function pixels(image,flip=false){
    const c=document.createElement('canvas');c.width=image.width;c.height=129;
    const x=c.getContext('2d');x.imageSmoothingEnabled=false;
    if(flip){x.translate(c.width,0);x.scale(-1,1);}
    x.drawImage(image,0,0,image.width,129);return x.getImageData(0,0,c.width,129);
  }
  const a=pixels(front),b=pixels(side,true),cache=new Map();
  const clamp=x=>Math.max(0,Math.min(1,x));
  function sample(im,x,y){
    const col=Math.max(0,Math.min(im.width-1,Math.round(x)));
    return (y*im.width+col)*4;
  }
  return function(yaw){
    const key=Math.round(clamp(yaw)*60);if(cache.has(key))return cache.get(key);
    const turn=key/60,angle=turn*Math.PI/2;
    const c=document.createElement('canvas');c.width=80;c.height=129;
    const ctx=c.getContext('2d'),out=ctx.createImageData(80,129),d=out.data;
    for(let y=0;y<129;y++){
      // Head leads the shoulders, then the hips; each part follows one continuous arc.
      const lead=y<49?.10:y<94?0:-.06;
      const p=clamp((turn+lead)/(1+lead)),theta=p*Math.PI/2;
      const weight=p*p*(3-2*p);
      const radius=Math.sqrt((a.width/2*Math.cos(theta))**2+(b.width/2*Math.sin(theta))**2);
      for(let x=Math.ceil(40-radius);x<40+radius;x++){
        const phi=Math.asin(Math.max(-1,Math.min(1,(x-40)/radius)))-theta;
        const ia=sample(a,(a.width-1)/2+(a.width-1)/2*Math.sin(phi),y);
        const ib=sample(b,(b.width-1)/2+(b.width-1)/2*Math.cos(phi),y);
        const wa=(1-weight)*a.data[ia+3]/255,wb=weight*b.data[ib+3]/255,total=wa+wb;
        if(total<.48)continue;
        const at=(y*80+x)*4;
        for(let q=0;q<3;q++)d[at+q]=(a.data[ia+q]*wa+b.data[ib+q]*wb)/total;
        d[at+3]=255;
      }
    }
    ctx.putImageData(out,0,0);cache.set(key,c);return c;
  };
};
