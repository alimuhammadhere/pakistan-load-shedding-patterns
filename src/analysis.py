"""Analysis for Load Shedding in Pakistan: Heat, Demand, and Shortfall.

Reads data/sample_data.csv (illustrative data, clearly labelled in the README),
computes summary statistics and correlation with the driver column, and writes
results/summary.md plus results/chart.svg. Standard library only.

Run:  python3 src/analysis.py
"""
import csv, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load():
    with open(os.path.join(ROOT, "data", "sample_data.csv")) as f:
        return list(csv.DictReader(f))

def mean(xs): return sum(xs) / len(xs)

def stdev(xs):
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / len(xs))

def correlation(xs, ys):
    mx, my = mean(xs), mean(ys)
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys))
    return num / den if den else 0.0

def chart(values, path):
    w, h, pad = 900, 360, 50
    lo, hi = min(values), max(values)
    span = (hi - lo) or 1
    pts = []
    for i, v in enumerate(values):
        x = pad + i * (w - 2 * pad) / max(len(values) - 1, 1)
        y = h - pad - (v - lo) / span * (h - 2 * pad)
        pts.append(f"{x:.1f},{y:.1f}")
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">'
        f'<rect width="100%" height="100%" fill="white"/>'
        f'<polyline fill="none" stroke="#0b7285" stroke-width="2.5" points="'
        + " ".join(pts) + '"/>'
        f'<text x="{pad}" y="28" font-family="sans-serif" font-size="16">Load shedding (hours/day) by month</text>'
        f'<text x="{pad}" y="{h - 14}" font-family="sans-serif" font-size="12">min {lo:.1f} | max {hi:.1f} | illustrative data</text></svg>'
    )
    with open(path, "w") as f:
        f.write(svg)

def main():
    rows = load()
    values = [float(r["value"]) for r in rows]
    driver = [float(r["temperature_c"]) for r in rows]
    corr = correlation(driver, values)
    first_year = mean(values[:12])
    last_year = mean(values[-12:])
    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    chart(values, os.path.join(ROOT, "results", "chart.svg"))
    summary = f"""# Results: Load Shedding in Pakistan: Heat, Demand, and Shortfall

- Records analysed: {len(values)} months (illustrative sample data)
- Mean: {mean(values):.2f} hours/day
- Standard deviation: {stdev(values):.2f} hours/day
- Minimum / maximum: {min(values):.2f} / {max(values):.2f} hours/day
- First-year mean: {first_year:.2f} hours/day; last-year mean: {last_year:.2f} hours/day
- Change across the period: {last_year - first_year:+.2f} hours/day
- Correlation with temperature_c: {corr:+.2f}

Interpretation: a correlation near +1 or -1 means the driver tracks the
outcome closely in this sample; near 0 means other factors dominate. Because
the sample data is illustrative, treat the numbers as a demonstration of
method, not as measured findings. See the README for the real data source
that should replace the sample.
"""
    with open(os.path.join(ROOT, "results", "summary.md"), "w") as f:
        f.write(summary)
    print(summary)

if __name__ == "__main__":
    main()
