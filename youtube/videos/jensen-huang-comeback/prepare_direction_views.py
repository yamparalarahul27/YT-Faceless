"""Extract matching profile/back artwork from the existing orthographic sheets."""
from pathlib import Path
import importlib.util
import numpy as np
from PIL import Image
P=Path(__file__).resolve().parent
script=P.parents[1]/'local/sprite-stacking/skills/sprite-stacking/scripts/views_to_slices.py'
spec=importlib.util.spec_from_file_location('slicer',script)
slicer=importlib.util.module_from_spec(spec);spec.loader.exec_module(slicer)
for name in ['leather','return']:
 sheet=np.array(Image.open(P/f'source/jensen-{name}-native.png').convert('RGBA'))
 views=slicer.find_views(slicer.remove_background(sheet),order='reading')
 for label,index in [('side',1),('back',3)]:
  im=Image.fromarray(views[index]);im.save(P/f'assets/sprites/jensen-{name}-{label}.png')
  print(name,label,im.size)
