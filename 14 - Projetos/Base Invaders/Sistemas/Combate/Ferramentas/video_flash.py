"""Count muzzle flashes: the number of near-white pixels in the middle-lower region jumps on each shot.
Usage: python flash.py VIDEO NN"""
import sys
import cv2
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

path, nn = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(path)
T, B = [], []
prevf = None
while True:
    ok, f = cap.read()
    if not ok:
        break
    t = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
    if prevf is not None and np.abs(f.astype(np.int16) - prevf).mean() < 0.3:
        continue
    prevf = f.astype(np.int16)
    h, w = f.shape[:2]
    r = f[int(h * 0.25):int(h * 0.75), int(w * 0.35):int(w * 0.80)]
    hsv = cv2.cvtColor(r, cv2.COLOR_BGR2HSV)
    # flash: very bright, low saturation, yellowish-white glow
    m = (hsv[..., 2] > 245) & (hsv[..., 1] < 60)
    T.append(t); B.append(m.sum())
T = np.array(T); B = np.array(B, float)
base = np.convolve(B, np.ones(15) / 15, mode='same')
d = B - np.minimum(base, B)
plt.figure(figsize=(16, 4)); plt.plot(T, B, lw=.8); plt.grid(alpha=.3)
plt.xticks(np.arange(0, T[-1] + .5, .5))
plt.tight_layout(); plt.savefig(f'C:/Users/psnna/AppData/Local/Temp/claude/s/333198052359/scratchpad/vid/flash_{nn}.png', dpi=65)
print('saved')
