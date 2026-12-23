"""GGS Beauty nail-art booth stickers: draws the two flat sticker artworks (top sign and
front panel) and a mockup that pastes them onto the owner's booth photo in perspective.
Usage: build_booth_nail_beauty.py OUT_DIR BOOTH_PHOTO  (env LOGO = round Beauty logo RGBA,
FONTS = folder with PlayfairDisplay-Italic.ttf and Nunito.ttf). Words are constants below."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import numpy as np, os, sys

OUT, PHOTO = sys.argv[1], sys.argv[2]
LOGO = os.environ.get('LOGO', 'src/assets/ggs-beauty-profil-logo-bulat.png')
FONTS = os.environ.get('FONTS', '/tmp/booth/fonts/')
os.makedirs(OUT, exist_ok=True)

TITLE = 'Nail Art'
BY = 'by GGS Beauty Salon & Spa'
SERVICES = ['Gel Polish', 'Nail Extension', 'Manicure', 'Pedicure']
TAGLINE = 'Cantik sampai ke ujung jari'
PAPER, ROSE, INK, GOLD, WHITE = (253, 240, 243), (196, 24, 92), (91, 55, 52), (177, 137, 91), (255, 254, 252)
# Panel corners in the photo (TL, TR, BR, BL), in photo pixels.
SIGN_QUAD = [(311.7, 85), (679.3, 117.3), (668.3, 199.3), (309.3, 176.7)]
FRONT_QUAD = [(315, 428.3), (621.7, 433.3), (606.7, 713.3), (298.3, 713.3)]
UP = 3  # mockup is the photo enlarged this many times


def font(name, size, weight):
    f = ImageFont.truetype(FONTS + name, size); f.set_variation_by_axes([weight]); return f


def scallops(d, w, y, r, fill):
    d.rectangle((0, y, w, y + 10 ** 5), fill=fill)
    n = round(w / (2 * r)); step = w / n
    for i in range(n):
        cx = step * (i + .5)
        d.ellipse((cx - step / 2, y - step / 2, cx + step / 2, y + step / 2), fill=fill)


def logo(size):
    l = Image.open(LOGO).convert('RGBA')
    return l.resize((size, round(size * l.height / l.width)), Image.LANCZOS)


def sign(w=4300, h=1000):
    im = Image.new('RGB', (w, h), PAPER); d = ImageDraw.Draw(im)
    scallops(d, w, h - 120, 60, ROSE)
    d.rectangle((0, 0, w, 46), fill=ROSE)
    lg = logo(700); im.paste(lg, (260, 95), lg)
    d.text((1120, 400), TITLE, font=font('PlayfairDisplay-Italic.ttf', 440, 700), fill=ROSE, anchor='lm')
    tw = d.textlength(TITLE, font=font('PlayfairDisplay-Italic.ttf', 440, 700))
    x = 1120 + tw + 150
    d.rounded_rectangle((x, 250, x + 10, 720), radius=5, fill=GOLD)
    f = font('Nunito.ttf', 140, 800)
    d.text((x + 120, 390), 'by GGS Beauty', font=f, fill=INK, anchor='lm')
    d.text((x + 120, 590), 'Salon & Spa', font=f, fill=GOLD, anchor='lm')
    return im


def front(w=3100, h=2830):
    im = Image.new('RGB', (w, h), PAPER); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w, 60), fill=ROSE)
    lg = logo(1050); im.paste(lg, ((w - lg.width) // 2, 190), lg)
    d.text((w / 2, 1500), TITLE, font=font('PlayfairDisplay-Italic.ttf', 430, 700), fill=ROSE, anchor='mm')
    d.rounded_rectangle((w / 2 - 110, 1770, w / 2 + 110, 1782), radius=6, fill=GOLD)
    d.text((w / 2, 1910), TAGLINE, font=font('Nunito.ttf', 120, 700), fill=INK, anchor='mm')
    scallops(d, w, 2130, 70, ROSE)
    f = font('Nunito.ttf', 112, 800)
    gap, pad, ph = 70, 85, 210
    rows = [SERVICES[:2], SERVICES[2:]]
    for r, row in enumerate(rows):
        ws = [d.textlength(t, font=f) + 2 * pad for t in row]
        x = (w - sum(ws) - gap * (len(row) - 1)) / 2; y = 2230 + r * (ph + 60)
        for t, tw in zip(row, ws):
            d.rounded_rectangle((x, y, x + tw, y + ph), radius=ph // 2, fill=WHITE)
            d.text((x + tw / 2, y + ph / 2 - 6), t, font=f, fill=ROSE, anchor='mm')
            x += tw + gap
    return im


def coeffs(dst, src):
    a = []
    for (x, y), (u, v) in zip(dst, src):
        a += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
    return np.linalg.solve(np.array(a, float), np.array(src, float).reshape(8))


def stick(photo, art, quad):
    q = [(x * UP, y * UP) for x, y in quad]
    w, h = art.size
    c = coeffs(q, [(0, 0), (w, 0), (w, h), (0, h)])
    a = art.convert('RGBA')
    layer = a.transform(photo.size, Image.PERSPECTIVE, c, Image.BICUBIC)
    mask = Image.new('L', (w, h), 255).transform(photo.size, Image.PERSPECTIVE, c, Image.BICUBIC)
    layer = layer.filter(ImageFilter.GaussianBlur(.8)).point(lambda v: round(v * .95))
    photo.paste(layer.convert('RGB'), (0, 0), mask.filter(ImageFilter.GaussianBlur(1)))


s, f = sign(), front()
s.save(f'{OUT}/ggs-booth-nail-art-stiker-papan-atas.png', optimize=True)
f.save(f'{OUT}/ggs-booth-nail-art-stiker-depan.png', optimize=True)
p = Image.open(PHOTO).convert('RGB')
p = p.resize((p.width * UP, p.height * UP), Image.LANCZOS)
stick(p, s, SIGN_QUAD); stick(p, f, FRONT_QUAD)
p.save(f'{OUT}/ggs-booth-nail-art-mockup.png', optimize=True)
print(p.size, s.size, f.size)
