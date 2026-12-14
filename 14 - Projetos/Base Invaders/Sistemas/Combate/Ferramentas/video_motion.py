"""Proxy of the player's ground speed: median optical-flow magnitude of the floor (lower right of the screen, no gun),
minus the part explained by camera rotation (the upper band). Plots it to find how fast the player stops.
Usage: python motion.py VIDEO NN"""
import sys
import cv2
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

path, nn = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(path)
prev = None
T, F, U = [], [], []
while True:
    ok, f = cap.read()
    if not ok:
        break
    t = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
    g = cv2.cvtColor(cv2.resize(f, (f.shape[1] // 2, f.shape[0] // 2)), cv2.COLOR_BGR2GRAY)
    if prev is not None:
        flow = cv2.calcOpticalFlowFarneback(prev, g, None, 0.5, 3, 21, 3, 5, 1.2, 0)
        h, w = g.shape
        floor = flow[int(h * 0.62):int(h * 0.95), int(w * 0.62):int(w * 0.97)]
        upper = flow[int(h * 0.12):int(h * 0.40), int(w * 0.40):int(w * 0.95)]
        fm = np.median(floor.reshape(-1, 2), axis=0)
        um = np.median(upper.reshape(-1, 2), axis=0)
        if np.linalg.norm(fm) + np.linalg.norm(um) > 0:  # skip duplicated frames
            T.append(t); F.append(np.linalg.norm(fm - um)); U.append(np.linalg.norm(um))
    prev = g
T = np.array(T); F = np.array(F); U = np.array(U)
# smooth
k = 5
Fs = np.convolve(F, np.ones(k) / k, mode='same')
plt.figure(figsize=(16, 5))
plt.plot(T, Fs, label='floor flow minus rotation (speed proxy)')
plt.plot(T, np.convolve(U, np.ones(k) / k, mode='same'), label='upper band flow (rotation)', alpha=.5)
plt.xticks(np.arange(0, T[-1] + 0.5, 0.5)); plt.grid(alpha=.3); plt.legend()
plt.tight_layout(); plt.savefig(f'C:/Users/psnna/AppData/Local/Temp/claude/s/333198052359/scratchpad/vid/motion_{nn}.png', dpi=65)
print('saved')
