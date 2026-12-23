"""GGS Beauty nail-art booth stickers: draws the two flat sticker artworks (top sign and
front panel) and a mockup that pastes them onto the owner's booth photo in perspective.
Usage: build_booth_nail_beauty.py OUT_DIR BOOTH_PHOTO  (env LOGO = round Beauty logo RGBA,
FONTS = folder with PlayfairDisplay-Italic.ttf and Nunito.ttf; BG = room photo: the booth is
then cut out of the owner's photo along BOOTH_PARTS, without the side table, and stood on that
room's floor). Words are constants below."""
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
# Outline of the booth alone (sign, poles, side board, cabinet), in photo pixels.
BOOTH_PARTS = [
    [(310, 85), (679, 117), (668, 200), (308, 177)],
    [(306, 176), (314, 176), (312, 461), (304, 461)],
    [(656, 199), (664, 199), (657, 279), (647, 279)],
    [(623, 396), (633, 396), (633, 466), (623, 466)],
    [(608, 278), (699, 282), (679, 396), (593, 394)],
    [(320, 407), (584, 409), (589, 398), (599, 400), (619, 430), (599, 712), (301, 712), (299, 465), (303, 432), (317, 425)],
]
BG = os.environ.get('BG')
BG_UP, FLOOR_Y = 2, 2470   # room enlarged this many times; where the booth's feet stand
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


def stick(photo, art, quad, inset=.012):
    """Paste the artwork as a real sticker: inside the panel's black trim, with the photo's
    softness, grain, cool cast and the panel's own light falloff."""
    q = np.array([(x * UP, y * UP) for x, y in quad], float)
    q += (q.mean(0) - q) * inset * 2
    w, h = art.size
    c = coeffs(q, [(0, 0), (w, 0), (w, h), (0, h)])
    layer = art.convert('RGB').transform(photo.size, Image.PERSPECTIVE, c, Image.BICUBIC)
    mask = Image.new('L', (w, h), 255).transform(photo.size, Image.PERSPECTIVE, c, Image.BICUBIC)
    layer = layer.filter(ImageFilter.GaussianBlur(1.7))
    x = np.asarray(layer, np.float32) / 255
    m = np.asarray(mask, np.float32) / 255
    # Light falloff of the panel itself: its luminance blurred far past the stripe width.
    lum = np.asarray(photo.convert('L'), np.float32) / 255
    wide = np.asarray(Image.fromarray((lum * m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(70)), np.float32)
    norm = np.asarray(mask.filter(ImageFilter.GaussianBlur(70)), np.float32)
    light = wide / np.maximum(norm, 1)
    light = light / max(float((light * m).sum() / max(m.sum(), 1)), .001)
    light = 1 + (np.clip(light, .7, 1.3) - 1) * .55
    x = x * light[..., None] * np.array([.93, .95, .97], np.float32)
    x = .04 + x * .93   # the photo's lifted blacks and soft whites
    x += np.random.default_rng(7).normal(0, .012, x.shape[:2])[..., None]
    out = Image.fromarray((np.clip(x, 0, 1) * 255).astype(np.uint8))
    photo.paste(out, (0, 0), mask.filter(ImageFilter.GaussianBlur(1.6)))


s, f = sign(), front()
s.save(f'{OUT}/ggs-booth-nail-art-stiker-papan-atas.png', optimize=True)
f.save(f'{OUT}/ggs-booth-nail-art-stiker-depan.png', optimize=True)
p = Image.open(PHOTO).convert('RGB')
p = p.resize((p.width * UP, p.height * UP), Image.LANCZOS)
stick(p, s, SIGN_QUAD); stick(p, f, FRONT_QUAD)
p.save(f'{OUT}/ggs-booth-nail-art-mockup.png', optimize=True)
print(p.size, s.size, f.size)

if BG:
    S = 2
    m = Image.new('L', (p.width * S, p.height * S), 0); md = ImageDraw.Draw(m)
    for part in BOOTH_PARTS:
        md.polygon([(x * UP * S, y * UP * S) for x, y in part], fill=255)
    m = m.resize(p.size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
    box = m.getbbox()
    x = np.asarray(p, np.float32) / 255
    x = np.clip((x - .03) * 1.12 * np.array([1.05, 1.0, .96], np.float32), 0, 1)   # lift the dim, greenish room light
    cut = Image.fromarray((x * 255).astype(np.uint8)).crop(box); cm = m.crop(box)
    room = Image.open(BG).convert('RGB')
    room = room.resize((room.width * BG_UP, room.height * BG_UP), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2))
    pos = ((room.width - cut.width) // 2, FLOOR_Y - cut.height)
    # Contact shadow: the cabinet's footprint, squashed onto the floor and blurred.
    foot = Image.new('L', room.size, 0)
    fx0, fx1 = pos[0] + (301 * UP - box[0]), pos[0] + (599 * UP - box[0])
    ImageDraw.Draw(foot).polygon([(fx0 - 20, FLOOR_Y - 70), (fx1 + 40, FLOOR_Y - 70), (fx1 + 130, FLOOR_Y + 30), (fx0 + 20, FLOOR_Y + 30)], fill=255)
    soft = foot.filter(ImageFilter.GaussianBlur(45)).point(lambda v: round(v * .6))
    tight = foot.filter(ImageFilter.GaussianBlur(12)).point(lambda v: round(v * .55))
    for sh in (soft, tight):
        room.paste(Image.new('RGB', room.size, (60, 45, 40)), (0, 0), sh)
    room.paste(cut, pos, cm)
    room.save(f'{OUT}/ggs-booth-nail-art-mockup-salon.png', optimize=True)
    print(room.size, pos)
