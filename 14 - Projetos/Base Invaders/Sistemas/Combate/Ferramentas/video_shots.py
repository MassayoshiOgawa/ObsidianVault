"""Overlay every single shot of a video: camera displacement vs the frame before the shot (region away from the muzzle
smoke) and the dot offset change. Shots are found by a sudden upward jump of the dot.
Usage: python shots.py VIDEO NN jump_px [rx0 rx1 ry0 ry1 as fractions]"""
import sys, csv
import cv2
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

path, nn, jump = sys.argv[1], sys.argv[2], float(sys.argv[3])
reg = [float(v) for v in sys.argv[4:8]] if len(sys.argv) >= 8 else [0.58, 0.97, 0.12, 0.45]
base = 'C:/Users/psnna/AppData/Local/Temp/claude/s/333198052359/scratchpad/vid/'
rows = list(csv.DictReader(open(base + f'data_{nn}.csv')))
T = np.array([float(r['t']) for r in rows])
DX = np.array([float(r['dotx']) if r['dotx'] else np.nan for r in rows])
DY = np.array([float(r['doty']) if r['doty'] else np.nan for r in rows])
# shot = the dot goes up by > jump px within 3 frames
shots = []
last = -1
for i in range(3, len(T)):
    if np.isnan(DY[i]):
        continue
    prev = DY[i - 3:i]
    prev = prev[~np.isnan(prev)]
    if len(prev) and prev.max() - DY[i] > jump and (last < 0 or T[i] - T[last] > 0.35):
        # step back to the first frame of the jump
        j = i
        while j > 0 and not np.isnan(DY[j - 1]) and DY[j - 1] < DY[j] - 2:
            j -= 1
        shots.append(j - 1)
        last = i
print('shots at', [round(T[s], 2) for s in shots])
cap = cv2.VideoCapture(path)
frames = []
while True:
    ok, f = cap.read()
    if not ok:
        break
    frames.append(f)
H, W = frames[0].shape[:2]
x0, x1, y0, y1 = int(W * reg[0]), int(W * reg[1]), int(H * reg[2]), int(H * reg[3])
win = None
fig, ax = plt.subplots(2, 2, figsize=(16, 9))
allc = []
for s in shots:
    ref = cv2.cvtColor(frames[max(s - 1, 0)][y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32)
    if win is None:
        win = cv2.createHanningWindow((ref.shape[1], ref.shape[0]), cv2.CV_32F)
    ts, cx, cy, ddx, ddy = [], [], [], [], []
    for k in range(s, min(s + 40, len(frames))):
        if T[k] - T[s] > 0.7:
            break
        g = cv2.cvtColor(frames[k][y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32)
        (sx, sy), resp = cv2.phaseCorrelate(ref, g, win)
        ts.append(T[k] - T[s]); cx.append(-sx); cy.append(-sy)
        ddx.append(DX[k] - DX[s - 1]); ddy.append(DY[k] - DY[s - 1])
    ax[0][0].plot(ts, cx, '.-', lw=.8); ax[0][1].plot(ts, cy, '.-', lw=.8)
    ax[1][0].plot(ts, ddx, '.-', lw=.8); ax[1][1].plot(ts, ddy, '.-', lw=.8)
    allc.append((ts, cx, cy, ddx, ddy))
ax[0][0].set_title('camera yaw vs pre-shot (px, + right)'); ax[0][1].set_title('camera pitch vs pre-shot (px, + down)')
ax[1][0].set_title('dot x change (px)'); ax[1][1].set_title('dot y change (px, + down)')
for a in ax.flat:
    a.grid(alpha=.3); a.axhline(0, color='k', lw=.5)
    a.set_xticks(np.arange(0, 0.71, 0.05), minor=True); a.grid(which='minor', alpha=.1)
plt.tight_layout(); plt.savefig(base + f'shots_{nn}.png', dpi=65)
# summary numbers: peak of each curve and the time of the peak
for name, idx in (('cam yaw', 1), ('cam pitch', 2), ('dot x', 3), ('dot y', 4)):
    peaks = []
    for c in allc:
        v = np.array(c[idx], float); t = np.array(c[0])
        ok = ~np.isnan(v)
        if ok.sum() == 0:
            continue
        k = np.nanargmax(np.abs(v))
        end = v[ok][-1]
        peaks.append((round(v[k], 1), round(t[k], 3), round(end, 1)))
    print(name, 'peak,t_peak,end:', peaks)
