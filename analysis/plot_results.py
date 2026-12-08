"""Render aggregate figures. Run from the repository root with the input and output directories."""
import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from pitching import normalize_timeseries, summarize_curves

source, results, destination = map(Path, sys.argv[1:4])
destination.mkdir(parents=True, exist_ok=True)
study = json.loads((results / 'study.json').read_text())
fig, axes = plt.subplots(1, 2, figsize=(10, 4), layout='constrained')
for i, color in enumerate(['#2454a6', '#af4a0d'], 1):
    raw = pd.read_csv(source / f'pitcher001_start{i}.csv')
    curves = summarize_curves(normalize_timeseries(raw), 'start')
    for ax, key, label in zip(axes, ['torso_side', 'glove_knee_vel'], ['Trunk side bend (°)', 'Lead-knee velocity (°/s)']):
        df = curves[key]
        ax.plot(df.t_pct_i, df.start_mean, color=color, label=f'Start {i}', linestyle='-' if i == 1 else '--')
        ax.fill_between(df.t_pct_i.to_numpy(), df.start_lo.to_numpy(), df.start_hi.to_numpy(), color=color, alpha=.12)
        ax.set(xlabel='Delivery phase (%)', ylabel=label)
        ax.grid(alpha=.15)
for ax in axes:
    ax.axvspan(95, 100, color='#caa64c', alpha=.22)
    ax.legend(frameon=False)
fig.suptitle('Delivery from foot contact to release')
fig.savefig(destination / 'delivery.png', dpi=160)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 3.8), layout='constrained')
names = {'Jump_Height_Imp_Mom':'Jump height','RSI_modified':'Modified RSI','Relative_Power':'Relative power','Concentric_Impulse':'Concentric impulse','Force_at_Zero_Velocity':'Force at zero velocity'}
for i, (key, value) in enumerate(study['cmj'].items()):
    ax.barh(i, value, color='#16776b' if value >= 0 else '#925132')
    ax.text(value + (.025 if value >= 0 else -.025), i, f'{value:+.3f}', va='center', ha='left' if value >= 0 else 'right')
ax.set_yticks(range(len(names)), [names[k] for k in study['cmj']])
ax.axvline(0, color='#152b43', lw=1)
ax.set(xlim=(-1,1), xlabel='Pearson correlation with daily mean fastball speed', title=f"Jump tests on {study['matched']} matched game dates")
fig.savefig(destination / 'cmj-velocity.png', dpi=160)
