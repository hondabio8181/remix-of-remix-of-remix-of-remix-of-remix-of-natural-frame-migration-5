"""GGS Beauty x GGS Barber "Akustik Malam Natal" event feed, 2160x2880 (env STORY=1: the Story, 2160x3840, same parts spread over the full height): one dark stage photo fills the whole poster;
the brand row is keyed off the collab paper header and recoloured for the dark photo, and the two-brand footer comes
from build_contact_center_collab.py (above its "# --- content" marker). On top: a big yellow title, the date, the
hours and the performer. Run with COLLAB_DIR holding collab.png, fonts/ (dmsans, anton, yellowtail TTFs) and the
PHOTO file; the output path is the first argument."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'build_contact_center_collab.py')).read().split('# --- content')[0])
sys.path.insert(0, HERE)
from pertajam_foto import tajam
from harga_promo import harga_promo
# promo shown on the event poster: two cards beside the performer's head (set PROMO_KICKER = '' to leave them out)
PROMO_KICKER, PROMO_UNTIL = 'PROMO AKHIR TAHUN', 's.d. 31 Desember 2026'
ALL_PCT, ALL_WHAT = 30, 'ALL TREATMENT'
ITEM, ITEM_WHO, ITEM_NORMAL, ITEM_DISKON = 'KERATIN SMOOTHING', 'Khusus Cewek', '750.000', .5
CARD_Y, CARD_H, CARD_W, CARD_M = 1500, 480, 640, 60          # top row, height, width and side margin of the promo cards
TITLE, SCRIPT = 'AKUSTIK', 'Malam Natal'
DATE, TIME = 'Jumat, 25 Desember 2026', '17.00 – selesai'
WITH = os.environ.get('WITH', 'Bersama Simatakaca')           # the page version passes WITH='Bersama Simatakaca & DJ HEALZ' (the owner writes the name as one word)
BONUS, BONUS_POS, BONUS_ROT = ('Bagi-bagi', 'ANGPAU'), (1908, 770), 9   # tilted red-envelope badge right of the title (BONUS = None leaves it out)
OPEN = 'Terbuka untuk Umum'                                 # pill beside the performer's name ('' leaves it out)
PHOTO = 'bg.png'
P_FACE = (.12, .30)                                         # share of the cut-out's height that holds the face, used to centre the head
PERSON2 = os.environ.get('PERSON2')                         # optional second cut-out (the DJ, src/assets/ggs-dj-potongan.png): both then stand side by side under one row of wide promo cards
STORY = bool(os.environ.get('STORY'))                       # STORY=1: the same poster drawn natively at 2160x3840, brand row at the top edge, footer at the bottom edge, people larger
P2_W, P2_TOP, P2_FACE, P2_CX, P1_CX = (1437, 1960, (.03, .13), 1530, 620) if STORY else (1150, 1716, (.03, .13), 1540, 640)
PERSON, P_W, P_TOP = os.environ.get('PERSON'), ((1350 if STORY else 1080) if PERSON2 else 1260), ((1940 if STORY else 1700) if PERSON2 else 1430)     # optional cut-out performer (RGBA): width and top row; the pills then sit under the title, above the head (TATA_ORANG=1 gives that layout without the cut-out)
YELLOW, NIGHT = (255, 205, 40), (14, 12, 12)
ART = os.environ.get('JUDUL_ART', os.path.join(HERE, '../src/assets/ggs-judul-akustik-malam-natal.png'))   # AI lettering of both title lines (transparent PNG); set JUDUL_ART='' for the font title
ART_W, ART_Y, ART_CX = (1500, 600, 940) if STORY else (1180, 545, CX)
SHADE = [0, 520, 2100, 2600] if STORY else [0, 520, 1900, 2300]   # rows where the photo's darkening changes strength
if STORY:                                    # taller canvas: BASE's header rows stay on top, its footer (and the footer masks) move down to the bottom edge
    FH, H = H, 3840; BONUS_POS = (1908, 890)
    BG_DX = int(os.environ.get('BG_DX', -360))  # the taller crop is wider than the canvas: slide the photo left so its stage microphone stands between the two heads (centred it sat on the DJ's head, slid right the guitar ran behind Simatakaca's head)
    def turun(m):
        n = Image.new(m.mode, (W, H), 0); n.paste(m.crop((0, 0, W, 600)), (0, 0)); n.paste(m.crop((0, 2300, W, FH)), (0, 2300 + H - FH)); return n
    base, both, med = turun(base), turun(both), turun(med); ys = np.arange(H, dtype=np.float32); img = Image.new('RGB', (W, H), NIGHT)
HDR = 520                                    # the brand row (logos, wordmarks) sits above this line, straight on the photo
p = Image.open(DIR + PHOTO).convert('RGB'); k = max(W / p.width, H / p.height)
p = tajam(p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS), 1.0, 60, 2)
bx0 = (p.width - W) // 2 - (BG_DX if STORY else 0); p = p.crop((bx0, p.height - H, bx0 + W, p.height))
# darken behind the brand row and the words so they read on any photo
sh = np.interp(ys, SHADE + [H], [.78, .62, .5, 0, 0])[:, None, None]
p = Image.fromarray((np.asarray(p, np.float32) * (1 - sh) + np.array(NIGHT, np.float32) * sh).astype(np.uint8))
hdr = base.crop((0, 0, W, HDR - 10)); img.paste(p, (0, 0))
def orang(path, w, top, face, cx):
    m = Image.open(path).convert('RGBA'); m = m.resize((w, round(m.height * w / m.width)), Image.LANCZOS)
    a = m.getchannel('A'); A = np.asarray(a) > 128
    # centre the head, not the cut-out's box: the middle of the face rows (hair top to chin) goes on the poster's centre line
    rows = [np.where(r)[0] for r in A[round(A.shape[0] * face[0]):round(A.shape[0] * face[1])]]
    head = float(np.median([(r[0] + r[-1]) / 2 for r in rows if len(r)])); print('head centre in cut-out:', round(head), 'of', w)
    pos = (round(cx - head), top)
    shadow(img, a, pos, 60, .75, (0, 0, 0)); img.paste(tajam(m.convert('RGB'), 1.2, 50, 2), pos, a.filter(ImageFilter.GaussianBlur(1)))
if PERSON2: orang(PERSON2, P2_W, P2_TOP, P2_FACE, P2_CX)
if PERSON: orang(PERSON, P_W, P_TOP, P_FACE, P1_CX if PERSON2 else CX)
# brand row keyed off BASE's paper header: the round Beauty badge as a disc, the rest by darkness and recoloured for the dark photo
L = np.asarray(hdr.convert('L'), np.float32); key = np.clip((228 - L) / 130, 0, 1)
xs = np.arange(W)[None, :]; yy = np.arange(HDR - 10)[:, None]
for x0, x1, y0, y1, col in ((560, 1045, 150, 386, (240, 62, 128)), (1045, 1110, 150, 400, GL), (1110, 1620, 150, 372, (255, 250, 244)),
                            (700, 1500, 386, 440, (255, 226, 234)), (1620, W, 100, HDR - 10, (255, 250, 244))):
    reg = key * ((xs >= x0) & (xs < x1) & (yy >= y0) & (yy < y1))
    img.paste(Image.new('RGB', (W, HDR - 10), col), (0, 0), Image.fromarray((reg * 255).astype(np.uint8)))
bx = np.where((key[:, :560] > .5).any(0))[0]; by = np.where((key[:, :560] > .5).any(1))[0]
bc, br = ((bx[0] + bx[-1]) // 2, (by[0] + by[-1]) // 2), (bx[-1] - bx[0]) // 2 + 2
disc = Image.new('L', (W * 2, (HDR - 10) * 2), 0)
ImageDraw.Draw(disc).ellipse(((bc[0] - br) * 2, (bc[1] - br) * 2, (bc[0] + br) * 2, (bc[1] + br) * 2), fill=255)
disc = disc.resize((W, HDR - 10), Image.LANCZOS); full = Image.new('L', (W, H), 0); full.paste(disc, (0, 0))
shadow(img, full, (0, 8), 26, .7, (0, 0, 0)); img.paste(hdr, (0, 0), disc)
shadow(img, both, (0, -10), 30, .5, (0, 0, 0)); shadow(img, med, (0, 12), 22, .5, (0, 0, 0))
img.paste(base, (0, 0), Image.fromarray(np.maximum(np.asarray(both), np.asarray(med))))
d = ImageDraw.Draw(img)
def F2(name, s): return ImageFont.truetype(FONTS + name + '.ttf', s)
def glow(draw_fn, off, blur, strength):
    m = Image.new('L', (W, H), 0); draw_fn(ImageDraw.Draw(m)); shadow(img, m, off, blur, strength, (0, 0, 0)); return m
ts = 620
while d.textlength(TITLE, font=F2('anton', ts)) > 1860: ts -= 6
tf = F2('anton', ts)
TY, SY, PY, WY = (930, 1235, 1350, 1540) if STORY else (930, 1235, 1135, 1305) if PERSON or os.environ.get('TATA_ORANG') else (1010, 1370, 1650, 1830)
if PERSON: ts = 540; tf = F2('anton', ts)
if ART and os.path.exists(ART):
    art = Image.open(ART).convert('RGBA'); art = art.resize((ART_W, round(art.height * ART_W / art.width)), Image.LANCZOS)
    am = Image.new('L', (W, H), 0); am.paste(art.getchannel('A'), (ART_CX - ART_W // 2, ART_Y))
    shadow(img, am, (12, 16), 12, .9, (0, 0, 0)); img.paste(art, (ART_CX - ART_W // 2, ART_Y), art); d = ImageDraw.Draw(img)
else:
    glow(lambda g: g.text((CX, TY), TITLE, font=tf, fill=255, anchor='mm'), (14, 18), 10, .9)
    ImageDraw.Draw(img).text((CX, TY), TITLE, font=tf, fill=YELLOW, anchor='mm')
    sf = F2('yellowtail', 330)
    glow(lambda g: g.text((CX, SY), SCRIPT, font=sf, fill=255, anchor='mm', stroke_width=14), (8, 12), 8, .95)
    d = ImageDraw.Draw(img); d.text((CX, SY), SCRIPT, font=sf, fill=(255, 250, 244), anchor='mm', stroke_width=14, stroke_fill=NIGHT)
    d.text((CX, SY), SCRIPT, font=sf, fill=(255, 250, 244), anchor='mm')
if BONUS:
    RED, bw_, bh_ = (200, 22, 36), 400, 300
    lay = Image.new('RGBA', (bw_ + 40, bh_ + 40), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((20, 20, 20 + bw_, 20 + bh_), radius=46, fill=RED, outline=YELLOW, width=8)
    ld.text((20 + bw_ / 2, 20 + 84), BONUS[0], font=F('dmsans', 62, 800), fill=(255, 250, 244), anchor='mm')
    ld.text((20 + bw_ / 2, 20 + 194), BONUS[1], font=F2('anton', 108), fill=YELLOW, anchor='mm')
    lay = lay.rotate(BONUS_ROT, Image.BICUBIC, expand=True); bp = (BONUS_POS[0] - lay.width // 2, BONUS_POS[1] - lay.height // 2)
    shadow(img, lay.getchannel('A'), (bp[0] + 10, bp[1] + 16), 14, .85, (0, 0, 0)); img.paste(lay, bp, lay); d = ImageDraw.Draw(img)
# date and hours side by side, performer underneath
pf = F('dmsans', 62, 700); dw, tw = d.textlength(DATE, font=pf), d.textlength(TIME, font=pf); gap, pad, y = 40, 64, PY
x = CX - (dw + tw + 4 * pad + gap) / 2
for text, w_, fill, ink in ((DATE, dw, YELLOW, NIGHT), (TIME, tw, ROSE, (255, 255, 255))):
    box = (x, y - 68, x + w_ + 2 * pad, y + 68)
    glow(lambda g: g.rounded_rectangle(box, radius=68, fill=255), (0, 10), 14, .6)
    d = ImageDraw.Draw(img); d.rounded_rectangle(box, radius=68, fill=fill); d.text((x + pad + w_ / 2, y), text, font=pf, fill=ink, anchor='mm')
    x += w_ + 2 * pad + gap
wf = F('dmsans', 66, 700)
ww = d.textlength(WITH, font=wf); ow = d.textlength(OPEN, font=wf) if OPEN else 0
x = CX - (ww + 120 + (ow + 120 + 40 if OPEN else 0)) / 2      # the name pill, with the OPEN pill beside it when set
for text, w_, ink, line in ((WITH, ww, (255, 250, 244), ROSE), (OPEN, ow, YELLOW, YELLOW)):
    if not text: continue
    wb = (x, WY - 62, x + w_ + 120, WY + 62)
    glow(lambda g: g.rounded_rectangle(wb, radius=62, fill=255), (0, 10), 14, .6)
    ImageDraw.Draw(img).rounded_rectangle(wb, radius=62, fill=NIGHT, outline=line, width=5)
    ImageDraw.Draw(img).text((x + 60 + w_ / 2, WY), text, font=wf, fill=ink, anchor='mm'); x += w_ + 160
def kartu(i, box):
    glow(lambda g: g.rounded_rectangle(box, radius=56, fill=255), (0, 14), 22, .7)
    cm = Image.new('L', (W, H), 0); ImageDraw.Draw(cm).rounded_rectangle(box, radius=56, fill=236)
    img.paste(Image.new('RGB', (W, H), NIGHT), (0, 0), cm); d = ImageDraw.Draw(img)
    d.rounded_rectangle(box, radius=56, outline=YELLOW if i == 0 else ROSE, width=6); return d
if PROMO_KICKER and PERSON2:                                   # two people: wide cards in one row under the pills, above the heads
    y0, hh, ww = WY + 108, 270, 990
    for i in (0, 1):
        x0 = 60 if i == 0 else W - 60 - ww; d = kartu(i, (x0, y0, x0 + ww, y0 + hh))
        if i == 0:
            d.text((x0 + 230, y0 + 128), f'{ALL_PCT}%', font=F2('anton', 190), fill=YELLOW, anchor='mm')
            d.text((x0 + 450, y0 + 66), ' '.join(PROMO_KICKER.replace(' ', '  ')), font=F('dmsans', 30, 700), fill=GL, anchor='lm')
            d.text((x0 + 450, y0 + 138), ALL_WHAT, font=F('dmsans', 62, 800), fill=(255, 250, 244), anchor='lm')
            d.text((x0 + 450, y0 + 208), PROMO_UNTIL, font=F('dmsans', 36, 600), fill=GL, anchor='lm')
        else:
            lx, rx = x0 + 262, x0 + 752
            d.text((lx, y0 + 70), ITEM, font=F('dmsans', 44, 800), fill=(255, 250, 244), anchor='mm')
            d.text((lx, y0 + 128), ITEM_WHO, font=F('dmsans', 36, 600), fill=GL, anchor='mm')
            nf = F('dmsans', 46, 600); nt = f'Rp {ITEM_NORMAL}'; nw = d.textlength(nt, font=nf)
            d.text((lx, y0 + 200), nt, font=nf, fill=(190, 180, 176), anchor='mm'); d.line((lx - nw / 2 - 12, y0 + 203, lx + nw / 2 + 12, y0 + 203), fill=ROSE, width=6)
            d.text((rx, y0 + 104), f'Rp {harga_promo(ITEM_NORMAL, ITEM_DISKON)}', font=F('dmsans', 76, 800), fill=YELLOW, anchor='mm')
            bt = f'DISKON {round(ITEM_DISKON * 100)}%'; bf = F('dmsans', 38, 800); bw = d.textlength(bt, font=bf)
            d.rounded_rectangle((rx - bw / 2 - 40, y0 + 172, rx + bw / 2 + 40, y0 + 232), radius=30, fill=ROSE); d.text((rx, y0 + 202), bt, font=bf, fill=(255, 255, 255), anchor='mm')
elif PROMO_KICKER:
    for i in (0, 1):
        x0 = CARD_M if i == 0 else W - CARD_M - CARD_W; box = (x0, CARD_Y, x0 + CARD_W, CARD_Y + CARD_H); cx = x0 + CARD_W // 2
        d = kartu(i, box)
        if i == 0:
            d.text((cx, CARD_Y + 70), ' '.join(PROMO_KICKER.replace(' ', '  ')), font=F('dmsans', 34, 700), fill=GL, anchor='mm')
            d.text((cx, CARD_Y + 218), f'{ALL_PCT}%', font=F2('anton', 230), fill=YELLOW, anchor='mm')
            d.text((cx, CARD_Y + 368), ALL_WHAT, font=F('dmsans', 62, 800), fill=(255, 250, 244), anchor='mm')
            d.text((cx, CARD_Y + 430), PROMO_UNTIL, font=F('dmsans', 36, 600), fill=GL, anchor='mm')
        else:
            d.text((cx, CARD_Y + 74), ITEM, font=F('dmsans', 52, 800), fill=(255, 250, 244), anchor='mm')
            d.text((cx, CARD_Y + 138), ITEM_WHO, font=F('dmsans', 42, 600), fill=GL, anchor='mm')
            nf = F('dmsans', 50, 600); nt = f'Rp {ITEM_NORMAL}'; nw = d.textlength(nt, font=nf)
            d.text((cx, CARD_Y + 218), nt, font=nf, fill=(190, 180, 176), anchor='mm'); d.line((cx - nw / 2 - 12, CARD_Y + 221, cx + nw / 2 + 12, CARD_Y + 221), fill=ROSE, width=6)
            d.text((cx, CARD_Y + 318), f'Rp {harga_promo(ITEM_NORMAL, ITEM_DISKON)}', font=F('dmsans', 104, 800), fill=YELLOW, anchor='mm')
            bt = f'DISKON {round(ITEM_DISKON * 100)}%'; bf = F('dmsans', 40, 800); bw = d.textlength(bt, font=bf)
            d.rounded_rectangle((cx - bw / 2 - 40, CARD_Y + 390, cx + bw / 2 + 40, CARD_Y + 450), radius=30, fill=ROSE); d.text((cx, CARD_Y + 420), bt, font=bf, fill=(255, 255, 255), anchor='mm')
img.save(sys.argv[1] if len(sys.argv) > 1 else DIR + 'akustik-natal.png', optimize=True)
