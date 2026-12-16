from PIL import Image, ImageDraw, ImageFilter
import os
N = 32
def rect(d, x, y, w, h, c):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=c)
bg = Image.new('RGBA', (N, N), '#8fd3ff')
b = ImageDraw.Draw(bg)
rect(b, 25, 2, 4, 4, '#ffe36b')
rect(b, 0, 24, N, 8, '#6bb04a')
rect(b, 3, 4, 5, 2, '#ffffff')
rect(b, 4, 3, 3, 1, '#ffffff')
ch = Image.new('RGBA', (N, N), (0, 0, 0, 0))
d = ImageDraw.Draw(ch)
kx, ky = 6, 10
def K(x, y, w, h, c): rect(d, kx + x, ky + y, w, h, c)
K(1, 0, 6, 2, '#2b2b6b'); K(2, 2, 4, 3, '#f2c9a0')
K(3, 3, 1, 1, '#000000'); K(5, 3, 1, 1, '#000000')
K(2, 5, 4, 1, '#ee3333'); K(1, 6, 6, 5, '#3b5bdb')
K(0, 7, 1, 4, '#3b5bdb'); K(0, 11, 1, 1, '#f2c9a0')
K(2, 11, 2, 3, '#1a1a40'); K(4, 11, 2, 3, '#1a1a40')
ex, ey = 18, 10
def E(x, y, w, h, c): rect(d, ex + x, ey + y, w, h, c)
E(1, 0, 6, 2, '#6b3a1e'); E(1, 2, 1, 3, '#6b3a1e'); E(6, 2, 1, 3, '#6b3a1e')
E(2, 2, 4, 3, '#f2c9a0'); E(3, 3, 1, 1, '#000000'); E(5, 3, 1, 1, '#000000')
E(1, 5, 6, 5, '#e86aa8'); E(0, 10, 8, 2, '#e86aa8')
E(2, 12, 1, 2, '#f2c9a0'); E(5, 12, 1, 2, '#f2c9a0')
E(7, 7, 1, 4, '#e86aa8'); E(7, 11, 1, 1, '#f2c9a0')
rect(d, 13, 17, 2, 1, '#3b5bdb'); rect(d, 15, 17, 2, 1, '#f2c9a0'); rect(d, 17, 17, 2, 1, '#e86aa8')
heart = ['.X.X.', 'XXXXX', '.XXX.', '..X..']
for j, row in enumerate(heart):
    for i, cc in enumerate(row):
        if cc == 'X': rect(d, 14 + i, 4 + j, 1, 1, '#ff2222')
dil = ch.split()[3].filter(ImageFilter.MaxFilter(3))
ol = Image.new('RGBA', (N, N), (0, 0, 0, 255)); ol.putalpha(dil)
img = Image.alpha_composite(Image.alpha_composite(bg, ol), ch)
base = img.resize((192, 192), Image.NEAREST)
res = os.environ.get('RES', 'android/app/src/main/res')
for k, s in {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}.items():
    dr = os.path.join(res, 'mipmap-' + k); os.makedirs(dr, exist_ok=True)
    im = base.resize((s, s), Image.LANCZOS)
    im.save(os.path.join(dr, 'ic_launcher.png'))
    m = Image.new('L', (s, s), 0); ImageDraw.Draw(m).ellipse([0, 0, s - 1, s - 1], fill=255)
    r = im.copy(); r.putalpha(m); r.save(os.path.join(dr, 'ic_launcher_round.png'))
print('ok')
