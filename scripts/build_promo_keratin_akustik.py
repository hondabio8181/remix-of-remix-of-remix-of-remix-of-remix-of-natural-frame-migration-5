"""GGS Beauty x GGS Barber "Promo Keratin 50% + Akustik Malam Natal & DJ" feed poster, 2160x2880: the offer (treatment,
big percentage, normal price struck through, promo price from harga_promo()) on a paper veil that melts into the
owner's salon photo, and the event (title, date, hours, performers) in a dark card on the photo above the footer.
Frame: build_contact_center_collab.py above its "# --- content" marker. Run with COLLAB_DIR holding collab.png,
fonts/ (playfair, playfair-italic, dmsans, anton TTFs) and the PHOTO file (rows 520-1340 of
src/assets/ggs-keratin-foto-pemilik.jpg enlarged by perbesar_foto.py with crop ratio 1.3171); the output path is the first argument."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'build_contact_center_collab.py')).read().split('# --- content')[0])
sys.path.insert(0, HERE)
from harga_promo import harga_promo
from pertajam_foto import tajam
KICKER, UNTIL = 'P R O M O   H A R I   I N I', 'Hanya 25 Desember 2026'          # the owner runs this offer on the event day only: no "until year end" line here
ITEM, ITEM_WHO, ITEM_NORMAL, ITEM_DISKON = 'Keratin Smoothing', 'Khusus Cewek', '750.000', .5
EVENT, EVENT_SCRIPT = 'AKUSTIK & DJ', 'Malam Natal'
DATE, TIME = 'Jumat, 25 Desember 2026', '17.00 – selesai'
WITH, OPEN = 'Bersama Simatakaca & DJ HEALZ', 'Terbuka untuk Umum'
PHOTO, PHOTO_Y = os.environ.get('PHOTO', 'keratin.png'), 960     # photo file in COLLAB_DIR and the poster row of its top edge
VEIL, VEIL_A = [0, 990, 1050, 1150, H], [1, 1, .6, 0, 0]          # paper strength down the poster (row, opacity)
YELLOW, NIGHT = (255, 205, 40), (14, 12, 12)
# performers shown as round portraits on the wall right of the owner: name, cut-out, share of its height holding the face, ring colour, centre
ASSETS = os.path.join(HERE, '../src/assets/')
PEOPLE = [('Simatakaca', 'ggs-si-mata-kaca-potongan.png', (.12, .30), ROSE, (1500, 1300)), ('DJ HEALZ', 'ggs-dj-potongan.png', (.03, .13), YELLOW, (1890, 1300))]
PR = 170                                        # portrait radius
p = Image.open(DIR + PHOTO).convert('RGB'); p = tajam(p.resize((W, round(p.height * W / p.width)), Image.LANCZOS), .6, 50, 2)
bg = p.crop((0, 0, W, 60)).resize((W, H)).filter(ImageFilter.GaussianBlur(40)); bg.paste(p, (0, PHOTO_Y))
veil = np.interp(ys, VEIL, VEIL_A)[:, None, None]
img = Image.fromarray((np.asarray(img, np.float32) * veil + np.asarray(bg, np.float32) * (1 - veil)).astype(np.uint8))
shadow(img, both, (0, -10), 30, .4); shadow(img, med, (0, 12), 22, .45)
img.paste(base, (0, 0), Image.fromarray(np.maximum(np.asarray(both), np.asarray(med))))
d = ImageDraw.Draw(img)
# --- offer on the paper
kf = F('dmsans', 42, 700); kw = d.textlength(KICKER, font=kf)
d.rounded_rectangle((CX - kw / 2 - 58, 522, CX + kw / 2 + 58, 604), radius=41, fill=INK); d.text((CX, 563), KICKER, font=kf, fill=BLUSH, anchor='mm')
d.text((CX, 690), ITEM, font=F('playfair-italic', 132, 600), fill=WINE, anchor='mm')
lf = F('playfair', 270, 700); pt = f'{round(ITEM_DISKON * 100)}%'; lw = d.textlength(pt, font=lf); lx = 590
tl = Image.new('L', (W, H), 0); ImageDraw.Draw(tl).text((lx, 895), pt, font=lf, fill=255, anchor='mm')
shadow(img, tl, (8, 12), 10, .18); img.paste(hgrad([ROSE, (190, 70, 70), GOLD], [0, .5, 1], lx - lw / 2, lx + lw / 2), (0, 0), tl)
df = F('dmsans', 46, 800); dt = 'D I S K O N'; dw = round(ImageDraw.Draw(img).textlength(dt, font=df))     # "DISKON" reads up the left side of the percentage
dl = Image.new('L', (dw + 8, 70), 0); ImageDraw.Draw(dl).text((4, 35), dt, font=df, fill=255, anchor='lm'); dl = dl.rotate(90, expand=True)
img.paste(Image.new('RGB', dl.size, INK), (round(lx - lw / 2 - 30 - dl.width), 905 - dl.height // 2), dl); d = ImageDraw.Draw(img)
rx = 1480
nf = F('dmsans', 58, 600); nt = f'Rp {ITEM_NORMAL}'; nw = d.textlength(nt, font=nf)
d.text((rx, 800), nt, font=nf, fill=(120, 100, 104), anchor='mm'); d.line((rx - nw / 2 - 14, 804, rx + nw / 2 + 14, 804), fill=ROSE, width=7)
d.text((rx, 900), f'Rp {harga_promo(ITEM_NORMAL, ITEM_DISKON)}', font=F('dmsans', 136, 800), fill=WINE, anchor='mm')
wt = f'{ITEM_WHO}   ·   {UNTIL}'; wf = F('dmsans', 42, 700); ww = d.textlength(wt, font=wf)
wm = Image.new('L', (W, H), 0); ImageDraw.Draw(wm).rounded_rectangle((rx - ww / 2 - 44, 984, rx + ww / 2 + 44, 1060), radius=38, fill=255)
shadow(img, wm, (0, 8), 12, .3); img.paste(Image.new('RGB', (W, H), ROSE), (0, 0), wm); d = ImageDraw.Draw(img); d.text((rx, 1022), wt, font=wf, fill=(255, 255, 255), anchor='mm')
# --- performers: round portraits cut from the event poster's cut-outs, name pill under each
for name, file, face, ring, (px, py) in PEOPLE:
    m = Image.open(ASSETS + file).convert('RGBA'); A = np.asarray(m.getchannel('A')) > 128
    r0, r1 = round(m.height * face[0]), round(m.height * face[1])
    rows = [np.where(r)[0] for r in A[r0:r1]]; hx = float(np.median([(r[0] + r[-1]) / 2 for r in rows if len(r)]))
    side = round((r1 - r0) * 1.75); bx, by = round(hx - side / 2), round(r0 - (r1 - r0) * .3)
    sq = Image.new('RGBA', (side, side), (0, 0, 0, 0)); sq.paste(m.crop((bx, by, bx + side, by + side)), (0, 0)); sq = sq.resize((2 * PR, 2 * PR), Image.LANCZOS)
    disc = Image.new('L', (W, H), 0); ImageDraw.Draw(disc).ellipse((px - PR - 10, py - PR - 10, px + PR + 10, py + PR + 10), fill=255)
    shadow(img, disc, (0, 16), 24, .55, (0, 0, 0)); img.paste(Image.new('RGB', (W, H), ring), (0, 0), disc)
    inner = Image.new('L', (4 * PR, 4 * PR), 0); ImageDraw.Draw(inner).ellipse((0, 0, 4 * PR - 1, 4 * PR - 1), fill=255); inner = inner.resize((2 * PR, 2 * PR), Image.LANCZOS)
    face_img = Image.new('RGB', (2 * PR, 2 * PR), (44, 30, 36)); face_img.paste(sq, (0, 0), sq); img.paste(face_img, (px - PR, py - PR), inner)
    d = ImageDraw.Draw(img); nf = F('dmsans', 46, 800); nw = d.textlength(name, font=nf); ny = py + PR + 22
    nm = Image.new('L', (W, H), 0); ImageDraw.Draw(nm).rounded_rectangle((px - nw / 2 - 38, ny - 38, px + nw / 2 + 38, ny + 38), radius=38, fill=255)
    shadow(img, nm, (0, 8), 12, .5, (0, 0, 0)); img.paste(Image.new('RGB', (W, H), NIGHT), (0, 0), nm); d = ImageDraw.Draw(img)
    d.rounded_rectangle((px - nw / 2 - 38, ny - 38, px + nw / 2 + 38, ny + 38), radius=38, outline=ring, width=4); d.text((px, ny), name, font=nf, fill=(255, 250, 244), anchor='mm')
# --- event card on the photo, above the footer: title row, then date, hours and performers
x0, y0, x1, y1 = 70, 2262, W - 70, 2466
cm = Image.new('L', (W, H), 0); ImageDraw.Draw(cm).rounded_rectangle((x0, y0, x1, y1), radius=58, fill=255)
shadow(img, cm, (0, 18), 30, .6, (0, 0, 0)); img.paste(Image.new('RGB', (W, H), NIGHT), (0, 0), cm.point(lambda v: v * .94))
d = ImageDraw.Draw(img); d.rounded_rectangle((x0, y0, x1, y1), radius=58, outline=YELLOW, width=6)
x = x0 + 60; ef = F('anton', 96); d.text((x, y0 + 62), EVENT, font=ef, fill=YELLOW, anchor='lm'); x += d.textlength(EVENT, font=ef) + 34
sf = F('playfair-italic', 78, 600); d.text((x, y0 + 60), EVENT_SCRIPT, font=sf, fill=(255, 250, 244), anchor='lm')
of = F('dmsans', 40, 700); ow = d.textlength(OPEN, font=of)
d.rounded_rectangle((x1 - 60 - ow - 60, y0 + 28, x1 - 60, y0 + 98), radius=35, outline=YELLOW, width=4); d.text((x1 - 90 - ow / 2, y0 + 63), OPEN, font=of, fill=YELLOW, anchor='mm')
pf = F('dmsans', 42, 700); x = x0 + 60
for text, fill, ink in ((DATE, YELLOW, NIGHT), (TIME, ROSE, (255, 255, 255))):
    w_ = d.textlength(text, font=pf); d.rounded_rectangle((x, y0 + 114, x + w_ + 56, y0 + 182), radius=34, fill=fill)
    d.text((x + 28 + w_ / 2, y0 + 148), text, font=pf, fill=ink, anchor='mm'); x += w_ + 56 + 18
d.text((x1 - 60, y0 + 148), WITH, font=F('dmsans', 50, 800), fill=(255, 250, 244), anchor='rm')
img.save(sys.argv[1] if len(sys.argv) > 1 else DIR + 'promo-keratin-akustik.png', optimize=True)
