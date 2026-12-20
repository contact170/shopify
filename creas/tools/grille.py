# Planche en grille : python3 grille.py sortie.jpg colonnes largeur img1 img2 ...
import sys
from PIL import Image, ImageDraw
out, cols, w, files = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
ims = [Image.open(f).convert('RGB') for f in files]
h = int(ims[0].height * w / ims[0].width)
rows = (len(ims) + cols - 1) // cols
s = Image.new('RGB', (cols * w + (cols - 1) * 8, rows * h + (rows - 1) * 8), 'white')
d = ImageDraw.Draw(s)
for i, (im, f) in enumerate(zip(ims, files)):
    x, y = (i % cols) * (w + 8), (i // cols) * (h + 8)
    s.paste(im.resize((w, h), Image.LANCZOS), (x, y))
    d.text((x + 6, y + 4), f.rsplit('_', 1)[-1].replace('.png', ''), fill='#ff0')
s.save(out, quality=87)
