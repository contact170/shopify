# Planche de contrôle : python3 planche.py sortie.jpg img1 img2 ... (hauteur commune)
import sys
from PIL import Image
out, files = sys.argv[1], sys.argv[2:]
H = int(sys.argv[1].split('@')[1].split('.')[0]) if '@' in out else 900
ims = []
for f in files:
    im = Image.open(f).convert('RGB'); ims.append(im.resize((int(im.width * H / im.height), H)))
W = sum(i.width for i in ims) + 16 * (len(ims) - 1)
s = Image.new('RGB', (W, H), 'white'); x = 0
for i in ims: s.paste(i, (x, 0)); x += i.width + 16
s.save(out, quality=88)
