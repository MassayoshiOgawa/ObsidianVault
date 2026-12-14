"""Focal length from many frame pairs under (mostly) pure rotation.
Track corners with LK; for each candidate f back-project to unit rays, fit the best rotation (Kabsch) and sum the
reprojection error. The f with the least error wins.
Usage: python fov3.py VIDEO t0 t1 [gap]"""
import sys, math
import cv2
import numpy as np

path, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
gap = float(sys.argv[4]) if len(sys.argv) > 4 else 0.12
cap = cv2.VideoCapture(path)
W = cap.get(cv2.CAP_PROP_FRAME_WIDTH); H = cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
frames = []
cap.set(cv2.CAP_PROP_POS_MSEC, t0 * 1000)
while True:
    ok, f = cap.read()
    t = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
    if not ok or t > t1:
        break
    frames.append((t, cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)))
mask = np.zeros((int(H), int(W)), np.uint8)
mask[int(H * 0.08):int(H * 0.60), int(W * 0.36):int(W * 0.99)] = 255
pairs = []
i = 0
while i < len(frames):
    ta, ga = frames[i]
    j = i
    while j < len(frames) and frames[j][0] - ta < gap:
        j += 1
    if j >= len(frames):
        break
    gb = frames[j][1]
    p0 = cv2.goodFeaturesToTrack(ga, 400, 0.01, 8, mask=mask)
    if p0 is not None and len(p0) > 30:
        p1, st, err = cv2.calcOpticalFlowPyrLK(ga, gb, p0, None, winSize=(21, 21), maxLevel=3)
        p0b, st2, _ = cv2.calcOpticalFlowPyrLK(gb, ga, p1, None, winSize=(21, 21), maxLevel=3)
        good = (st[:, 0] == 1) & (st2[:, 0] == 1) & (np.linalg.norm((p0b - p0)[:, 0], axis=1) < 0.7)
        a = p0[good, 0] - [W / 2, H / 2]; b = p1[good, 0] - [W / 2, H / 2]
        move = np.median(np.linalg.norm(b - a, axis=1)) if len(a) else 0
        if len(a) > 30 and move > 12:
            pairs.append((a, b))
    i = j
print('pairs', len(pairs))


def rays(p, f):
    v = np.column_stack([p[:, 0], p[:, 1], np.full(len(p), f)])
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def cost(f):
    tot = 0; n = 0
    for a, b in pairs:
        A = rays(a, f); B = rays(b, f)
        Hm = A.T @ B
        U, S, Vt = np.linalg.svd(Hm)
        d = np.sign(np.linalg.det(Vt.T @ U.T))
        R = Vt.T @ np.diag([1, 1, d]) @ U.T
        P = (R @ A.T).T
        proj = P[:, :2] / P[:, 2:3] * f
        r = np.linalg.norm(proj - b, axis=1)
        r = np.minimum(r, 4.0)  # robust
        tot += r.sum(); n += len(r)
    return tot / max(n, 1)


fs = np.arange(250, 1600, 5.0)
cs = [cost(f) for f in fs]
k = int(np.argmin(cs))
f = fs[k]
print('best f', f, 'cost', round(cs[k], 3), 'cost@f*0.8', round(cost(f * 0.8), 3), 'cost@f*1.25', round(cost(f * 1.25), 3))
print('vFOV', round(2 * math.degrees(math.atan(H / 2 / f)), 1), 'hFOV', round(2 * math.degrees(math.atan(W / 2 / f)), 1))
