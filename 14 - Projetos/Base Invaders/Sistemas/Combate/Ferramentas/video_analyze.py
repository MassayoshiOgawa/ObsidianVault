"""Per-frame analysis of the reference videos.
For each frame: purple dot centroid (x, y, area) and camera motion between frames
(phase correlation of the upper-middle band, in pixels; + dx = scene moved right = camera turned left).
Writes one CSV per video: t,dx,dy,cx,cy (camera shift) and dot x,y,area.
Usage: python analyze.py VIDEO OUT.csv
"""
import sys, csv
import cv2
import numpy as np

path, out = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(path)
fps = cap.get(cv2.CAP_PROP_FPS) or 60
W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
# band used for camera motion: middle 60% wide, from 12% to 55% height (avoids HUD, gun and helmet mostly)
x0, x1 = int(W * 0.30), int(W * 0.90)
y0, y1 = int(H * 0.12), int(H * 0.55)
prev = None
win = None
rows = []
i = 0
while True:
    ok, frame = cap.read()
    if not ok:
        break
    t = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000.0  # variable frame rate: use the real timestamp
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, (122, 120, 70), (142, 255, 255))
    mask[: int(H * 0.09), :] = 0  # Roblox top bar
    n, lab, stats, cent = cv2.connectedComponentsWithStats(mask)
    dx_, dy_, area = '', '', 0
    best = 0
    for k in range(1, n):
        a = stats[k, cv2.CC_STAT_AREA]
        if 4 <= a <= 600 and a > best:
            best = a
            dx_, dy_ = cent[k]
    area = best
    g = cv2.cvtColor(frame[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY).astype(np.float32)
    g = cv2.resize(g, (g.shape[1] // 2, g.shape[0] // 2))
    if win is None:
        win = cv2.createHanningWindow((g.shape[1], g.shape[0]), cv2.CV_32F)
    sx = sy = resp = 0.0
    if prev is not None:
        (sx, sy), resp = cv2.phaseCorrelate(prev, g, win)
        sx *= 2; sy *= 2
    prev = g
    rows.append([f"{t:.4f}", f"{sx:.2f}", f"{sy:.2f}", f"{resp:.3f}",
                 f"{dx_:.1f}" if dx_ != '' else '', f"{dy_:.1f}" if dy_ != '' else '', area])
    i += 1
with open(out, 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['t', 'camdx', 'camdy', 'resp', 'dotx', 'doty', 'dotarea'])
    w.writerows(rows)
print(path, 'frames', i, 'size', W, H, 'fps', fps)
