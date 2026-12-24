import sys
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

if len(sys.argv) != 2:
    raise SystemExit("Usage: python scripts/plot_waveforms.py results/read.csv")

path = Path(sys.argv[1])
df = pd.read_csv(path, sep=r"\s+", comment="*", engine="python")
# ngspice wrdata may label columns with scale/vector names; normalize first column as time.
if df.shape[1] < 3:
    raise SystemExit("Expected time plus at least two voltage columns in the ngspice wrdata file.")
x = df.iloc[:, 0]
plt.figure(figsize=(9, 5))
for col in df.columns[1:]:
    plt.plot(x, df[col], label=col)
plt.xlabel("Time (s)")
plt.ylabel("Voltage (V)")
plt.title(path.stem.replace("_", " ").title())
plt.grid(True)
plt.legend()
plt.tight_layout()
out = path.with_suffix(".png")
plt.savefig(out, dpi=160)
print(f"Saved plot: {out}")
