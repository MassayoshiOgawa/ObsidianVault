"""Plot data_NN.csv: dot offset from screen centre and camera motion (pixels per second).
Usage: python plot.py NN W H [t0 t1]"""
import sys, csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

nn, W, H = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
t0 = float(sys.argv[4]) if len(sys.argv) > 4 else None
t1 = float(sys.argv[5]) if len(sys.argv) > 5 else None
base = 'C:/Users/psnna/AppData/Local/Temp/claude/s/333198052359/scratchpad/vid/'
T, CX, CY, DX, DY = [], [], [], [], []
prev_t = None
with open(base + f'data_{nn}.csv') as f:
    for r in csv.DictReader(f):
        t = float(r['t'])
        if (t0 is not None and t < t0) or (t1 is not None and t > t1):
            prev_t = t
            continue
        dt = (t - prev_t) if prev_t is not None else 1 / 40
        prev_t = t
        dt = max(dt, 1e-3)
        T.append(t)
        CX.append(-float(r['camdx']) / dt)  # + = camera turned right
        CY.append(-float(r['camdy']) / dt)  # + = camera turned down
        DX.append(float(r['dotx']) - W / 2 if r['dotx'] else float('nan'))
        DY.append(float(r['doty']) - H / 2 if r['doty'] else float('nan'))
fig, ax = plt.subplots(2, 1, figsize=(16, 8), sharex=True)
ax[0].plot(T, DX, label='dot x - centre (px)', lw=1)
ax[0].plot(T, DY, label='dot y - centre (px, + down)', lw=1)
ax[0].axhline(0, color='k', lw=0.5)
ax[0].legend(); ax[0].grid(alpha=.3)
ax[1].plot(T, CX, label='camera yaw speed (px/s, + right)', lw=1)
ax[1].plot(T, CY, label='camera pitch speed (px/s, + down)', lw=1)
ax[1].axhline(0, color='k', lw=0.5)
ax[1].legend(); ax[1].grid(alpha=.3)
ax[1].set_xlabel('s')
import numpy as np
ax[0].set_xticks(np.arange(int(T[0]), T[-1] + 1, 0.5), minor=True)
ax[1].set_xticks(np.arange(int(T[0]), T[-1] + 1, 0.5), minor=True)
ax[0].grid(which='minor', alpha=.12); ax[1].grid(which='minor', alpha=.12)
suffix = f'_{t0}_{t1}' if t0 is not None else ''
plt.tight_layout(); plt.savefig(base + f'plot_{nn}{suffix}.png', dpi=70)
print('saved')
