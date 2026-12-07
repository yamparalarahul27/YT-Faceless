"""Prepare generated orthographic sheets, then carve with the pinned upstream slicer."""
from pathlib import Path
import subprocess
import sys
from PIL import Image

project = Path(__file__).resolve().parent
upstream = project.parents[1] / 'local/sprite-stacking/skills/sprite-stacking/scripts/views_to_slices.py'
for name in sys.argv[1:] or ['server', 'chair']:
    source = project / ('source/chair-views-v2.png' if name == 'chair' else f'source/{name}-views.png')
    image = Image.open(source).convert('RGB')
    target = project / f'source/{name}-native.png'
    image.resize((320, round(image.height * 320 / image.width)), Image.Resampling.NEAREST).save(target)
    subprocess.run([sys.executable, str(upstream), str(target),
                    str(project / f'assets/sprites/{name}.png'),
                    '--slices', '56', '--order', 'reading', '--top-nose', 'down',
                    '--dark-thresh', '0', '--colours', '24', '--shade', '0.12',
                    '--preview', str(project / f'source/{name}-check.png'),
                    '--html', str(project / f'source/{name}-viewer.html')], check=True)
