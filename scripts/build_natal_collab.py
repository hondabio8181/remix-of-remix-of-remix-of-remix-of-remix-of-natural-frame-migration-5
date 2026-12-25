"""GGS Beauty x GGS Barber "Merry Christmas" greeting, 2160x2880 (env STORY=1: the Story, 2160x3840): a cartoon Santa leans out of an Instagram post,
his arm crossing the white caption bar into the cartoon salon below, where he pulls a customer's hair straight up with a flat iron.
The square picture (PHOTO, AI-made, with a blank white bar) fills the poster above the two-brand
footer, its red continued to the top edge with the brand row keyed straight onto it (no paper header band;
the footer comes from build_contact_center_collab.py above its "# --- content" marker); the title on the empty red side and the
Instagram icons and caption on the bar are drawn here, the caption only on the bar's white pixels so the arm
stays in front of it. Run with COLLAB_DIR holding collab.png, fonts/ (playfair, playfair-italic, dmsans) and the
PHOTO file (the 1024 picture enlarged by perbesar_foto.py with crop ratio 1); the output path is the first argument."""
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_contact_center_collab.py')).read().split('# --- content')[0])
PHOTO = os.environ.get('PHOTO', 'santa-feed.png')
KICKER, LEAD, TITLE = '2 5   D E S E M B E R   2 0 2 6', 'Merry', 'Christmas'
COWOK = os.environ.get('COWOK_FRAME')          # Barber-only version: path of the Cowok libur poster (src/assets/ggs-cowok-libur-latar-foto.png); its two logos and gold footer ribbon replace the two-brand header and footer
SIGN = ('dari keluarga', 'GGS Barber' if COWOK else 'GGS Beauty & GGS Barber')
if COWOK:
    base = Image.open(COWOK).convert('RGB'); med = Image.new('L', (W, H), 0); S = 2
    both = Image.new('L', (W * S, H * S), 0); ImageDraw.Draw(both).polygon([(x * S, y * S) for x, y in [(200, 2590), (1960, 2590), (2040, 2900), (120, 2900)]], fill=255)
    both = both.filter(ImageFilter.GaussianBlur(26 * S)).point(lambda v: 255 if v > 127 else 0).resize((W, H), Image.LANCZOS)
ACCOUNT, CAPTION = os.environ.get('ACCOUNT', 'ggsbeauty.hair.co'), tuple(os.environ.get('CAPTION', 'Ho ho ho!|Santa mampir nyatok dulu…').split('|'))   # two short lines that end left of Santa's arm
STORY = bool(os.environ.get('STORY'))          # STORY=1: the Story, 2160x3840: brand row at the top edge, footer at the bottom edge, the picture moved down and the title large in the red above Santa
TOP = 1440 if STORY else 560 if COWOK else 480                                      # the picture starts here; its top row of red is continued up to the poster's top edge, so the brand row sits on the same red (no paper band)
HDR = 580 if COWOK else 520                                      # the brand row (logos, wordmarks) sits above this line
BAR = (352 / 1024, 524 / 1024)                 # the white bar's rows in the picture, as fractions of its height
CREAM, YEL = (255, 244, 232), (255, 214, 120)
TX, TW = 110, (1940 if STORY else 740)                              # left edge and widest line of the title block (the empty red side)
if STORY:                                      # taller canvas: BASE's footer and its masks move down to the bottom edge
    FH, H = H, 3840
    def turun(m):
        n = Image.new(m.mode, (W, H), 0); n.paste(m.crop((0, 0, W, 600)), (0, 0)); n.paste(m.crop((0, 2300, W, FH)), (0, 2300 + H - FH)); return n
    base, both, med = turun(base), turun(both), turun(med)
# rows of the title block: kicker pill top, Merry, Christmas, rule, the two signature lines; then the sizes of kicker, Merry, Christmas (largest tried) and the signature lines
KY, LY, TY, RY, S1, S2 = (590, 870, 1180, 1500, 1580, 1670) if STORY else (TOP + 70, TOP + 255, TOP + 410, TOP + 520, TOP + 578, TOP + 640)
if STORY and COWOK: KY, LY, TY, RY, S1, S2 = (v + 60 for v in (KY, LY, TY, RY, S1, S2))   # clear of the taller Barber logo
KS, LS, TS, SS1, SS2 = (52, 270, 470, 60, 70) if STORY else (40, 150, 260, 44, 50)
p = Image.open(DIR + PHOTO).convert('RGB').resize((W, W), Image.LANCZOS)
pic = Image.new('RGB', (W, H)); pic.paste(p.crop((0, W - 1, W, W)).resize((W, H)), (0, 0)); pic.paste(p, (0, TOP))
pic.paste(p.crop((0, 0, W, 1)).filter(ImageFilter.GaussianBlur(40)).resize((W, TOP)), (0, 0))   # the picture must have plain red along its whole top edge (Santa's hat fully inside)
img2 = pic.copy()
# brand row keyed off BASE's paper header straight onto the red: the round Beauty badge as a disc, the rest by darkness and recoloured light
hdr = base.crop((0, 0, W, HDR - 10)); L = np.asarray(hdr.convert('L'), np.float32); key = np.clip((228 - L) / 130, 0, 1)
if COWOK: img2.paste(Image.new('RGB', (W, HDR - 10), CREAM), (0, 0), Image.fromarray((np.clip((222 - L) / 170, 0, 1) * 255).astype(np.uint8)))   # both Barber logos keyed by darkness, drawn light
if not COWOK:
  xs = np.arange(W)[None, :]; yy = np.arange(HDR - 10)[:, None]
  for x0, x1, y0, y1, col in ((560, 1045, 150, 386, BLUSH), (1045, 1110, 150, 400, YEL), (1110, 1620, 150, 372, CREAM),
                              (700, 1500, 386, 440, BLUSH), (1620, W, 100, HDR - 10, CREAM)):
      reg = key * ((xs >= x0) & (xs < x1) & (yy >= y0) & (yy < y1))
      img2.paste(Image.new('RGB', (W, HDR - 10), col), (0, 0), Image.fromarray((reg * 255).astype(np.uint8)))
  bx = np.where((key[:, :560] > .5).any(0))[0]; by = np.where((key[:, :560] > .5).any(1))[0]
  bc, br = ((bx[0] + bx[-1]) // 2, (by[0] + by[-1]) // 2), (bx[-1] - bx[0]) // 2 + 2
  disc = Image.new('L', (W * 2, (HDR - 10) * 2), 0)
  ImageDraw.Draw(disc).ellipse(((bc[0] - br) * 2, (bc[1] - br) * 2, (bc[0] + br) * 2, (bc[1] + br) * 2), fill=255)
  disc = disc.resize((W, HDR - 10), Image.LANCZOS); full = Image.new('L', (W, H), 0); full.paste(disc, (0, 0))
  shadow(img2, full, (0, 8), 26, .5, (40, 0, 8)); img2.paste(hdr, (0, 0), disc)
shadow(img2, both, (0, -10), 30, .4); shadow(img2, med, (0, 12), 22, .45)
img2.paste(base, (0, 0), Image.fromarray(np.maximum(np.asarray(both), np.asarray(med)))); img = img2
d = ImageDraw.Draw(img)
# title block on the empty red side
kf = F('dmsans', KS, 700); kh = round(KS * 2.1); kw = d.textlength(KICKER, font=kf)
d.rounded_rectangle((TX, KY, TX + kw + 100, KY + kh), radius=kh // 2, outline=YEL, width=4); d.text((TX + 50, KY + kh // 2), KICKER, font=kf, fill=YEL, anchor='lm')
d.text((TX, LY), LEAD, font=F('playfair-italic', LS, 500), fill=CREAM, anchor='lm')
s = TS
while d.textlength(TITLE, font=F('playfair', s, 700)) > TW: s -= 4
d.text((TX, TY), TITLE, font=F('playfair', s, 700), fill=YEL, anchor='lm')
d.line((TX, RY, TX + 300, RY), fill=CREAM, width=5)
d.text((TX, S1), SIGN[0], font=F('dmsans', SS1, 500), fill=CREAM, anchor='lm')
d.text((TX, S2), SIGN[1], font=F('dmsans', SS2, 700), fill=CREAM, anchor='lm')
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
