"""Walking bob: per-frame camera roll, pitch and yaw change (ECC euclidean on the upper scene), then the cumulative
signals with the slow trend removed, and the dominant frequency.
Usage: python bob.py VIDEO NN t0 t1"""
import sys, math
import cv2
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

path, nn, t0, t1 = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
cap = cv2.VideoCapture(path)
cap.set(cv2.CAP_PROP_POS_MSEC, t0 * 1000)
prev = None
T, R, X, Y = [], [], [], []
roll = x = y = 0.0
crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 60, 1e-5)
while True:
    ok, f = cap.read()
    t = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
    if not ok or t > t1:
        break
    h, w = f.shape[:2]
    g = cv2.cvtColor(f[int(h * 0.10):int(h * 0.60), int(w * 0.36):int(w * 0.98)], cv2.COLOR_BGR2GRAY)
    g = cv2.GaussianBlur(cv2.resize(g, (g.shape[1] // 2, g.shape[0] // 2)), (5, 5), 0).astype(np.float32)
    if prev is not None:
        if np.abs(g - prev).mean() < 0.15:
            prev = g
            continue  # duplicated frame
        M = np.eye(2, 3, dtype=np.float32)
        try:
            _, M = cv2.findTransformECC(prev, g, M, cv2.MOTION_EUCLIDEAN, crit, None, 5)
            a = math.degrees(math.atan2(M[1, 0], M[0, 0]))
            roll += a; x += M[0, 2] * 2; y += M[1, 2] * 2
        except cv2.error:
            pass
        T.append(t); R.append(roll); X.append(x); Y.append(y)
    prev = g
T = np.array(T); R = np.array(R); X = np.array(X); Y = np.array(Y)


def detrend(v, win=0.9):
    out = np.empty_like(v)
    for i in range(len(v)):
        m = (T > T[i] - win / 2) & (T < T[i] + win / 2)
        out[i] = v[i] - v[m].mean()
    return out


Rd, Xd, Yd = detrend(R), detrend(X), detrend(Y)
fig, ax = plt.subplots(3, 1, figsize=(16, 9), sharex=True)
for a, v, name in zip(ax, (Rd, Xd, Yd), ('roll deg (detrended)', 'scene x px (detrended, + = scene moved right)', 'scene y px (detrended, + = scene moved down)')):
    a.plot(T, v, '.-', lw=1, ms=3); a.set_title(name); a.grid(alpha=.3)
    a.set_xticks(np.arange(round(t0, 1), t1, 0.1), minor=True); a.grid(which='minor', alpha=.1)
plt.tight_layout(); plt.savefig(f'C:/Users/psnna/AppData/Local/Temp/claude/s/333198052359/scratchpad/vid/bob_{nn}_{t0}_{t1}.png', dpi=65)
# dominant frequency by resampling to 60 Hz
tt = np.arange(T[0], T[-1], 1 / 60)
for name, v in (('roll', Rd), ('x', Xd), ('y', Yd)):
    vi = np.interp(tt, T, v)
    spec = np.abs(np.fft.rfft(vi - vi.mean()))
    fr = np.fft.rfftfreq(len(vi), 1 / 60)
    m = (fr > 0.5) & (fr < 6)
    k = np.argmax(spec * m)
    print(f'{name}: peak {fr[k]:.2f} Hz, amplitude (p2p/2, 5-95%) {(np.percentile(v,95)-np.percentile(v,5))/2:.2f}')
