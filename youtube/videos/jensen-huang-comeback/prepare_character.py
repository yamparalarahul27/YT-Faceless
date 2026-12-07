"""Carve two aligned Jensen outfit states using the supplied sprite-stacking repo."""
from pathlib import Path
import importlib.util
import subprocess
import sys
import numpy as np
from PIL import Image
P=Path(__file__).resolve().parent
script=P.parents[1]/'local/sprite-stacking/skills/sprite-stacking/scripts/views_to_slices.py'
spec=importlib.util.spec_from_file_location('slicer',script);slicer=importlib.util.module_from_spec(spec);spec.loader.exec_module(slicer)
for name in sys.argv[1:] or ['jensen-leather','jensen-return']:
    original=Image.open(P/f'source/{name}-views.png').convert('RGBA')
    sheet=original.resize((400,round(original.height*400/original.width)),Image.Resampling.NEAREST)
    native=P/f'source/{name}-native.png';sheet.save(native)
    subprocess.run([sys.executable,str(script),str(native),str(P/f'assets/sprites/{name}.png'),
        '--slices','96','--order','reading','--top-nose','down','--dark-thresh','0',
        '--colours','32','--shade','0.08','--preview',str(P/f'source/{name}-check.png')],check=True)
    views=slicer.find_views(slicer.remove_background(np.array(sheet)),order='reading')
    # An aligned frontal face decal retains his glasses when a narrow face is voxel-carved.
    front=Image.fromarray(views[2]);front.save(P/f'assets/sprites/{name}-front.png')

    # The overhead scalp must not become a texture on horizontal jacket surfaces.
    # Keep the carved hull but project the matching body-row colors onto its surfaces.
    vol,display=slicer.views_to_slices(np.array(sheet),slices=96,order='reading',top_nose='down',dark_thresh=0,colours=32,shade=.08)
    Image.fromarray(np.concatenate(list(vol),axis=1)).save(P/f'source/{name}-carved.png')
    H,L,W=vol.shape[:3]
    for z in range(58):
        front=display[2][H-1-z]
        valid=np.flatnonzero(front[:,3]>0)
        if not len(valid):continue
        for x in range(W):
            color=front[valid[np.abs(valid-x).argmin()],:3]
            for y in range(L):
                if vol[z,y,x,3]:vol[z,y,x,:3]=(color.astype(float)*(.86+.14*y/max(1,L-1))).astype(np.uint8)
    Image.fromarray(np.concatenate(list(vol),axis=1)).save(P/f'assets/sprites/{name}.png')
