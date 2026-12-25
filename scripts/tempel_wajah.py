"""Put the real faces back on an AI-blended group photo. COLLAGE is the rough collage of real photos the AI picture
was made from; for every face the AI picture is searched for the same head (SIFT matches, similarity transform), then
the pixels of the person's original photo are warped straight onto the enlarged picture under a feathered ellipse.
Usage: tempel_wajah.py COLLAGE AI_PICTURE ENLARGED_AI_PICTURE OUT FACES.json
FACES.json: [{"src": photo, "to_collage": [scale, dx, dy], "face": [cx, cy, rx, ry] in collage pixels}, ...]"""
import cv2, sys, json, numpy as np
komp, ai, big = (cv2.imread(f) for f in sys.argv[1:4]); faces = json.load(open(sys.argv[5]))
fa = ai.shape[1] / komp.shape[1]; fb = big.shape[1] / ai.shape[1]; sift = cv2.SIFT_create(4000, contrastThreshold=.02)
out = big.astype(np.float32)
for f in faces:
    cx, cy, rx, ry = f['face']; m = np.zeros(komp.shape[:2], np.uint8); cv2.ellipse(m, (cx, cy), (round(rx * 1.5), round(ry * 1.4)), 0, 0, 360, 255, -1)
    k1, d1 = sift.detectAndCompute(cv2.cvtColor(komp, cv2.COLOR_BGR2GRAY), m)
    m2 = np.zeros(ai.shape[:2], np.uint8); cv2.rectangle(m2, (round((cx - 4 * rx) * fa), 0), (round((cx + 4 * rx) * fa), round((cy + 4 * ry) * fa)), 255, -1)
    k2, d2 = sift.detectAndCompute(cv2.cvtColor(ai, cv2.COLOR_BGR2GRAY), m2)
    good = [a for a, b in cv2.BFMatcher().knnMatch(d1, d2, k=2) if a.distance < .8 * b.distance]
    A, inl = cv2.estimateAffinePartial2D(np.float32([k1[g.queryIdx].pt for g in good]), np.float32([k2[g.trainIdx].pt for g in good]), ransacReprojThreshold=3)
    print(f['src'], 'matches', len(good), 'inliers', int(inl.sum()), 'scale', round(float(np.hypot(A[0, 0], A[1, 0])), 3), 'shift', A[:, 2].round(1))
    s, dx, dy = f['to_collage']; T = np.array([[s, 0, dx], [0, s, dy], [0, 0, 1.]]); M = (np.diag([fb, fb, 1.]) @ np.vstack([A, [0, 0, 1]]) @ T)[:2]
    src = cv2.imread(f['src'], cv2.IMREAD_COLOR); size = (big.shape[1], big.shape[0])
    w = cv2.warpAffine(src, M, size, flags=cv2.INTER_LANCZOS4 if M[0, 0] < 1.5 else cv2.INTER_CUBIC).astype(np.float32)
    e = np.zeros(src.shape[:2], np.uint8); cv2.ellipse(e, (round((cx - dx) / s), round((cy - dy) / s)), (round(rx / s), round(ry / s)), 0, 0, 360, 255, -1)
    e = cv2.warpAffine(e, M, size); k = round(rx * fa * fb * .22) | 1; a = cv2.GaussianBlur(cv2.erode(e, np.ones((k, k), np.uint8)), (0, 0), k / 2.2).astype(np.float32)[..., None] / 255
    core = a[..., 0] > .9; w += (out[core].mean(0) - w[core].mean(0)) * .7          # follow the room's light, features untouched
    out = out * (1 - a) + np.clip(w, 0, 255) * a
cv2.imwrite(sys.argv[4], out.clip(0, 255).astype(np.uint8))
