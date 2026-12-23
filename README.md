# Load Shedding in Pakistan: Heat, Demand, and Shortfall

**Question:** How closely do summer temperatures drive electricity demand and the hours of load shedding households face?

## Why this matters

Pakistan's power shortfall grows in hot months when air-conditioning load peaks faster than generation. This project models demand against temperature and estimates how a small capacity addition changes unserved hours.

## Method

Monthly demand is modelled from temperature with a cooling-degree term. The script converts shortfall into shedding hours and runs a what-if with 1,000 MW of added capacity.

## Data

`data/sample_data.csv` contains 36 months of **illustrative sample data**,
generated to demonstrate the method with realistic seasonal patterns. It is
not measured data and must not be quoted as a real finding.

To make this a real study, replace the sample with: NEPRA State of the Industry reports, NTDC demand data, and DISCO load-management schedules.

## Run it

```bash
python3 src/analysis.py
python3 -m pytest tests/ -q   # optional, if pytest is installed
```

Outputs are written to `results/summary.md` and `results/chart.svg`.
No third-party packages are required; the analysis uses only the Python
standard library.

## Limitations

Illustrative data only. Feeder-level shedding also depends on losses, payment recovery, and local transformer limits, not national shortfall alone.

## Author

Ali Muhammad, BSc Computer Science student at SZABIST University, Islamabad.
Part of a series of small real-world data projects about Pakistan.
