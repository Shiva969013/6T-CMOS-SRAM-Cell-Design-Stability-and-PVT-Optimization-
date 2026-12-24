import sys
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

if len(sys.argv) != 2:
    raise SystemExit("Usage: python scripts/estimate_snm.py results/butterfly.csv")

path = Path(sys.argv[1])
df = pd.read_csv(path, sep=r"\s+", comment="*", engine="python")
if df.shape[1] < 2:
    raise SystemExit("Expected at least two columns: forced input voltage and inverter output voltage.")

x = df.iloc[:, 0].to_numpy(dtype=float)
y = df.iloc[:, 1].to_numpy(dtype=float)
order = np.argsort(x)
x, y = x[order], y[order]
# Butterfly: measured VTC and its reflection across y=x.
# Estimate the largest axis-aligned square between the two curves by searching
# candidate square centers and checking the vertical separation around each center.
vmin, vmax = max(np.min(x), np.min(y)), min(np.max(x), np.max(y))
grid = np.linspace(vmin, vmax, 500)
vtc = np.interp(grid, x, y)
mirror = np.interp(grid, y[::-1], x[::-1]) if np.all(np.diff(y) <= 0) else np.interp(grid, np.sort(y), x[np.argsort(y)])
# For each candidate center voltage, local curve separation approximates the
# square side; report the maximum conservative vertical gap.
gap = np.abs(vtc - grid)
snm_est = float(np.max(np.minimum(gap, np.abs(mirror - grid))))
plt.figure(figsize=(6, 6))
plt.plot(x, y, label="Inverter VTC")
plt.plot(y, x, label="Mirrored VTC")
plt.xlabel("Voltage (V)")
plt.ylabel("Voltage (V)")
plt.title(f"6T SRAM Hold Butterfly (rough SNM estimate: {snm_est:.3f} V)")
plt.grid(True)
plt.axis("equal")
plt.legend()
plt.tight_layout()
out = path.with_name("butterfly.png")
plt.savefig(out, dpi=160)
print(f"Saved butterfly plot: {out}")
print(f"Rough SNM indicator: {snm_est:.4f} V")
print("Note: use a validated maximum-square method and PDK models for report-quality SNM.")
