"""Pack Blender's transparent PNG posters into WebP and 12-frame atlases."""
import sys
from pathlib import Path
from PIL import Image

out = Path(__file__).resolve().parents[1] / 'public' / 'assets' / 'models'
for model in (sys.argv[1:] or ('crane', 'platform', 'retail')):
    poster = out / (model + '.png')
    Image.open(poster).save(poster.with_suffix('.webp'), quality=88, method=6)
    poster.unlink()
    atlas = Image.new('RGBA', (420*4, 420*3))
    for frame in range(12):
        file = out / f'{model}-spin-{frame:02d}.png'
        with Image.open(file) as image:
            atlas.paste(image, ((frame%4)*420, (frame//4)*420))
        file.unlink()
    atlas.save(out / (model + '-spin.webp'), quality=78, method=6)
