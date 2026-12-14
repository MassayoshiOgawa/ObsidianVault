"""Cumulative camera yaw/pitch (px at screen centre) against the dot offset, on one chart.
Usage: python plot2.py NN W H t0 t1"""
import sys, csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

nn, W, H, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
base = 'C:/Users/psnna/AppData/Local/Temp/claude/s/333198052359/scratchpad/vid/'
T, YAW, PIT, DX, DY = [], [], [], [], []
yaw = pit = 0.0
with open(base + f'data_{nn}.csv') as f:
    for r in csv.DictReader(f):
        t = float(r['t'])
        if t < t0 or t > t1:
            continue
        yaw += -float(r['camdx']); pit += -float(r['camdy'])
        T.append(t); YAW.append(yaw); PIT.append(pit)
        DX.append(float(r['dotx']) - W / 2 if r['dotx'] else np.nan)
        DY.append(float(r['doty']) - H / 2 if r['doty'] else np.nan)
fig, ax = plt.subplots(2, 1, figsize=(16, 8), sharex=True)
ax[0].plot(T, YAW, label='camera yaw, cumulative px (+ right)', lw=1.2)
ax[0].plot(T, DX, label='dot x offset px', lw=1.2)
ax[0].legend(); ax[0].grid(alpha=.3)
ax[1].plot(T, PIT, label='camera pitch, cumulative px (+ down)', lw=1.2)
ax[1].plot(T, DY, label='dot y offset px (+ down)', lw=1.2)
ax[1].legend(); ax[1].grid(alpha=.3)
for a in ax:
    a.set_xticks(np.arange(round(t0, 1), t1, 0.1), minor=True); a.grid(which='minor', alpha=.12)
plt.tight_layout(); plt.savefig(base + f'cum_{nn}_{t0}_{t1}.png', dpi=70)
print('saved')
