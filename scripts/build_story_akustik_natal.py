"""Story 9:16 (2160x3840) of the Akustik Malam Natal event feed. The finished feed poster (argv[2], built by
build_akustik_natal_collab.py) sits untouched in the centred 3:4 crop (rows 480-3360), so nothing lands under
Instagram's Story interface: above it the dark stage photo is continued by its own mirrored top rows fading to
night, below it the two-brand footer's last row runs to the bottom edge with the gold ribbon keeping its slant
(same continuation as build_reels_collab.py). Run with COLLAB_DIR holding collab.png and bg.png; argv[1] is the output."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'build_contact_center_collab.py')).read().split('# --- content')[0])
sys.path.insert(0, HERE)
from pertajam_foto import tajam
OUT, FEED = sys.argv[1], Image.open(sys.argv[2]).convert('RGB')
assert FEED.size == (W, H), FEED.size
TOP, SH, NIGHT, HDR = 480, 3840, (14, 12, 12), 520
story = Image.new('RGB', (W, SH), NIGHT); story.paste(FEED, (0, TOP))
# top margin: the backdrop exactly as the feed script darkens it, mirrored upward, softened and sunk into night
p = Image.open(DIR + 'bg.png').convert('RGB'); k = max(W / p.width, H / p.height)
p = tajam(p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS), 1.0, 60, 2)
p = p.crop(((p.width - W) // 2, p.height - H, (p.width - W) // 2 + W, p.height))
sh = np.interp(ys, [0, HDR, 1900, 2300, H], [.78, .62, .5, 0, 0])[:, None, None]
p = Image.fromarray((np.asarray(p, np.float32) * (1 - sh) + np.array(NIGHT, np.float32) * sh).astype(np.uint8))
cap = p.crop((0, 0, W, TOP)).transpose(Image.FLIP_TOP_BOTTOM)
fade = np.interp(np.arange(TOP), [0, TOP], [.75, 0])[:, None, None]       # darkest at the very top, seamless where it meets the feed
cap = Image.fromarray((np.asarray(cap, np.float32) * (1 - fade) + np.array(NIGHT, np.float32) * fade).astype(np.uint8))
seam = Image.new('L', (W, TOP), 255); sd = ImageDraw.Draw(seam)
for r in range(40): sd.line((0, TOP - 1 - r, W, TOP - 1 - r), fill=round(255 * (r + 1) / 41))   # the feed's own soft header shadows stay on top at the seam
story.paste(cap, (0, 0), seam)
# bottom margin: footer colours of the last feed row, the gold ribbon continuing its slant; the sliver right of it mirrors the feed
last = np.asarray(FEED)[H - 1]; ge = int(np.where(np.asarray(both)[H - 1] > 127)[0].max()) + 1; n = SH - TOP - H
mir = np.asarray(FEED)[H - n:][::-1].copy(); ext, em = mir.copy(), np.zeros((n, W), np.uint8)
for r in range(n):
    e = min(int(1950 + 200 * (350 + r) / 750), W); ext[r, :ge] = last[:ge]; em[r, :e] = 255
    ext[r, ge - 6:e] = last[ge - 8]                                     # one flat gold past the feed's edge: no crease
story.paste(Image.fromarray((mir * np.interp(np.arange(n), [0, n], [1, .35])[:, None, None]).astype(np.uint8)), (0, TOP + H))
story.paste(Image.fromarray(ext), (0, TOP + H), Image.fromarray(em).filter(ImageFilter.GaussianBlur(1)))
story.save(OUT, optimize=True); print(OUT, story.size)
