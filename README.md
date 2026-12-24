# 6T CMOS SRAM Cell Design, Stability & PVT Optimization

A transistor-level, educational 6T SRAM project using **ngspice** and Python. It includes:
- A conventional 6-transistor SRAM bit-cell (two cross-coupled inverters + two access NMOS).
- Hold, read and write transient testbenches.
- Hold static-noise-margin (SNM) butterfly-curve data generation.
- A Python script to plot simulation waveforms and estimate hold SNM.
- A simple parameter-sweep template for cell ratio, pull-up ratio and supply voltage.

> **Important model note:** The included Level-1 MOS models are generic placeholders so the project can run without a foundry PDK. They are not a substitute for a technology-specific BSIM model. For credible PVT sign-off, replace them with your foundry/PDK model cards and use its process corners.

## Repository structure

```text
6t_cmos_sram_github/
├── models/
│   └── generic_models.sp
├── netlists/
│   ├── hold_tb.cir
│   ├── read_tb.cir
│   ├── write_tb.cir
│   └── butterfly_tb.cir
├── scripts/
│   ├── plot_waveforms.py
│   └── estimate_snm.py
├── results/                 # generated CSV/plots go here
├── requirements.txt
└── .gitignore
```

## 1. Install tools

- Install **ngspice** (SPICE simulator): https://ngspice.sourceforge.io/
- Install Python 3.9 or newer.
- Install Python packages:

```bash
python -m pip install -r requirements.txt
```

Check that ngspice is available:

```bash
ngspice --version
```

## 2. Run the testbenches

Run commands from the repository root:

```bash
mkdir -p results
ngspice -b netlists/hold_tb.cir
ngspice -b netlists/read_tb.cir
ngspice -b netlists/write_tb.cir
ngspice -b netlists/butterfly_tb.cir
```

The testbenches write data into `results/`. If your ngspice build does not support the `wrdata` command as written, open the netlist interactively and run the `.control` commands manually.

## 3. Plot transient results

```bash
python scripts/plot_waveforms.py results/hold.csv
python scripts/plot_waveforms.py results/read.csv
python scripts/plot_waveforms.py results/write.csv
```

The CSV files are whitespace-separated columns written by ngspice. The script handles the common `wrdata` format.

## 4. Estimate hold SNM

```bash
python scripts/estimate_snm.py results/butterfly.csv
```

This script plots the two mirrored inverter transfer curves and estimates the largest square that fits between them using a numerical grid search. It is an approximate educational estimator; validate SNM using your simulator/PDK methodology before using it in a report.

## 5. What to change for your own technology

1. Replace `models/generic_models.sp` with your foundry NMOS/PMOS model cards.
2. Update the `.include` path in each netlist if you rename the model file.
3. Set model names and device dimensions according to your PDK.
4. Set realistic supply voltage, temperature and process-corner model files.
5. Repeat the simulations for each PVT corner and compare:
   - Hold SNM
   - Read SNM / read stability
   - Write ability (write-trip voltage or successful state flip)
   - Read delay and write delay
   - Leakage / standby current

## 6. SRAM sizing ratios

The sizing parameters in the cell are:
- `WPU`: PMOS pull-up width
- `WPD`: NMOS pull-down width
- `WAX`: NMOS access-transistor width

Common ratio definitions:
- **Cell ratio (CR)** = `WPD / WAX`
- **Pull-up ratio (PR)** = `WPU / WAX`

A stronger pull-down relative to access generally improves read stability, while a stronger access device relative to pull-up generally helps write ability. The best sizing is technology- and objective-dependent; sweep and measure rather than assuming one universal optimum.

## 7. Suggested GitHub project description

"Designed and simulated a transistor-level 6T CMOS SRAM bit-cell; evaluated hold/read/write operation, hold static-noise margin using butterfly curves, and sizing/supply-voltage sensitivity using SPICE simulations."

## Limitations

- The generic Level-1 model is for learning and workflow demonstration only.
- The included SNM script estimates **hold SNM** from a forced-node DC transfer curve. Read SNM needs a separate read-disturb setup with wordline asserted and bitlines precharged.
- The PVT section is a framework: true process corners require PDK corner model cards. Temperature and supply sweeps can be added to the `.control` blocks.
