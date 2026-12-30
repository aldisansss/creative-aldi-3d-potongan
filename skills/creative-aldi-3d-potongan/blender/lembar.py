import sys, glob, os, cv2, numpy as np
fs = sorted(glob.glob(os.path.join(sys.argv[1], "*.jpg")), key=lambda f: float(os.path.basename(f)[1:-4]))
kol, w = int(sys.argv[3]) if len(sys.argv) > 3 else 7, 300
I = []
for f in fs:
    im = cv2.imread(f); im = cv2.resize(im, (w, int(w * im.shape[0] / im.shape[1])))
    s = os.path.basename(f)[1:-4]
    cv2.putText(im, s, (6, 28), 0, .8, (0, 0, 0), 4, cv2.LINE_AA); cv2.putText(im, s, (6, 28), 0, .8, (255, 255, 255), 2, cv2.LINE_AA)
    I.append(im)
while len(I) % kol: I.append(I[0] * 0)
cv2.imwrite(sys.argv[2], np.vstack([np.hstack(I[i:i + kol]) for i in range(0, len(I), kol)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
