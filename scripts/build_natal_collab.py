"""GGS Beauty x GGS Barber "Merry Christmas" greeting, 2160x2880: a cartoon Santa leans out of an Instagram post,
his arm crossing the white caption bar into the cartoon salon below, where he pulls a customer's hair straight up with a flat iron.
The square picture (PHOTO, AI-made, with a blank white bar) sits between the lifted paper header and the two-brand
footer (build_contact_center_collab.py above its "# --- content" marker); the title on the empty red side and the
Instagram icons and caption on the bar are drawn here, the caption only on the bar's white pixels so the arm
stays in front of it. Run with COLLAB_DIR holding collab.png, fonts/ (playfair, playfair-italic, dmsans) and the
PHOTO file (the 1024 picture enlarged by perbesar_foto.py with crop ratio 1); the output path is the first argument."""
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_contact_center_collab.py')).read().split('# --- content')[0])
PHOTO = os.environ.get('PHOTO', 'santa-feed.png')
KICKER, LEAD, TITLE = '2 5   D E S E M B E R   2 0 2 6', 'Merry', 'Christmas'
SIGN = ('dari keluarga', 'GGS Beauty & GGS Barber')
ACCOUNT, CAPTION = 'ggsbeauty.hair.co', ('Ho ho ho!', 'Santa mampir nyatok dulu…')   # two short lines that end left of Santa's arm
TOP = 470                                      # the picture starts under the header
BAR = (352 / 1024, 524 / 1024)                 # the white bar's rows in the picture, as fractions of its height
TX, TW = 110, 740                              # left edge and widest line of the title block (the empty red side)
CREAM, YEL = (255, 244, 232), (255, 214, 120)
p = Image.open(DIR + PHOTO).convert('RGB').resize((W, W), Image.LANCZOS)
pic = Image.new('RGB', (W, H)); pic.paste(p.crop((0, W - 1, W, W)).resize((W, H)), (0, 0)); pic.paste(p, (0, TOP))
pic.paste(p.crop((0, 0, W, 1)).resize((W, TOP)), (0, 0))
melt = np.clip((ys - TOP) / 70, 0, 1)[:, None, None]                     # paper header melts into the red
foot = np.asarray(Image.fromarray(np.maximum(np.asarray(both), np.asarray(med))), np.float32)[:, :, None] / 255
out = np.asarray(img, np.float32) * (1 - melt) + np.asarray(pic, np.float32) * melt
img2 = Image.fromarray(out.astype(np.uint8))
shadow(img2, both, (0, -10), 30, .4); shadow(img2, med, (0, 12), 22, .45)
img2.paste(base, (0, 0), Image.fromarray(np.maximum(np.asarray(both), np.asarray(med)))); img = img2
d = ImageDraw.Draw(img)
# title block on the empty red side
kf = F('dmsans', 40, 700); kw = d.textlength(KICKER, font=kf)
d.rounded_rectangle((TX, 540, TX + kw + 100, 624), radius=42, outline=YEL, width=4); d.text((TX + 50, 582), KICKER, font=kf, fill=YEL, anchor='lm')
d.text((TX, 725), LEAD, font=F('playfair-italic', 150, 500), fill=CREAM, anchor='lm')
s = 260
while d.textlength(TITLE, font=F('playfair', s, 700)) > TW: s -= 4
d.text((TX, 880), TITLE, font=F('playfair', s, 700), fill=YEL, anchor='lm')
d.line((TX, 990, TX + 300, 990), fill=CREAM, width=5)
d.text((TX, 1048), SIGN[0], font=F('dmsans', 44, 500), fill=CREAM, anchor='lm')
d.text((TX, 1110), SIGN[1], font=F('dmsans', 50, 700), fill=CREAM, anchor='lm')
# Instagram bar: icons and caption only where the bar is white, so Santa's arm and glove stay in front
y0, y1 = TOP + round(BAR[0] * W), TOP + round(BAR[1] * W)
S = 3; ic = Image.new('L', (W * S, H * S), 0); q = ImageDraw.Draw(ic); lw = 9 * S
def P(pts): return [(x * S, y * S) for x, y in pts]
iy = y0 + 82; r = 36
hx = 150                                        # heart
import math
heart = [(hx + r * 1.05 * 16 * math.sin(t) ** 3 / 16, iy - 4 - r * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16) for t in np.linspace(0, 2 * math.pi, 80)]
q.line(P(heart + heart[:2]), fill=255, width=lw, joint='curve')
cx = 270                                        # comment bubble
q.ellipse(((cx - r) * S, (iy - r) * S, (cx + r) * S, (iy + r) * S), outline=255, width=lw)
q.line(P([(cx + r * .55, iy + r * .75), (cx + r * 1.05, iy + r * 1.05), (cx + r * .9, iy + r * .4)]), fill=255, width=lw, joint='curve')
sx = 390                                        # share plane
q.line(P([(sx - r, iy - r), (sx + r * 1.1, iy - r), (sx - r * .1, iy + r), (sx - r * .35, iy - r * .1), (sx - r, iy - r)]), fill=255, width=lw, joint='curve')
q.line(P([(sx - r * .35, iy - r * .1), (sx + r * 1.1, iy - r)]), fill=255, width=lw)
bx = W - 130                                    # bookmark
q.line(P([(bx - r * .7, iy - r), (bx + r * .7, iy - r), (bx + r * .7, iy + r), (bx, iy + r * .4), (bx - r * .7, iy + r), (bx - r * .7, iy - r), (bx + r * .7, iy - r)]), fill=255, width=lw, joint='curve')
ic = ic.resize((W, H), Image.LANCZOS); q = ImageDraw.Draw(ic)
af, cf = F('dmsans', 52, 800), F('dmsans', 52, 500); ty = y0 + 196
q.text((TX, ty), ACCOUNT, font=af, fill=255, anchor='lm'); q.text((TX + q.textlength(ACCOUNT + ' ', font=af), ty), CAPTION[0], font=cf, fill=255, anchor='lm')
q.text((TX, ty + 78), CAPTION[1], font=cf, fill=255, anchor='lm')
white = (np.asarray(pic).min(2) > 236).astype(np.uint8) * 255
white[:y0 + 6] = 0; white[y1 - 6:] = 0
m = Image.fromarray(np.minimum(np.asarray(ic), np.asarray(Image.fromarray(white).filter(ImageFilter.MinFilter(5)))))
img.paste(Image.new('RGB', (W, H), INK), (0, 0), m)
img.save(sys.argv[1] if len(sys.argv) > 1 else DIR + 'natal.png', optimize=True)
