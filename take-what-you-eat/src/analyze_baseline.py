"""Summarise baseline observation and survey data. Writes CSV and chart to outputs/."""
import csv, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent

def pct(n, d): return round(100 * n / d, 1)

def baseline():
    with open(ROOT / "data/baseline_observation.csv") as f:
        r = next(csv.DictReader(f))
    total, left = int(r["plates_observed"]), int(r["plates_with_visible_leftovers"])
    assert left + int(r["plates_without_visible_leftovers"]) == total, "counts do not add up"
    return total, left, pct(left, total)

def survey():
    with open(ROOT / "data/survey_summary.csv") as f:
        return [(r["question"], int(r["count"]), int(r["total_respondents"])) for r in csv.DictReader(f)]

if __name__ == "__main__":
    out = ROOT / "outputs"; out.mkdir(exist_ok=True)
    total, left, share = baseline()
    print(f"Baseline: {left} of {total} plates with visible leftovers = {share}%")
    rows = survey()
    with open(out / "survey_proportions.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(["question", "count", "total", "percent"])
        for q, c, t in rows:
            w.writerow([q, c, t, pct(c, t)]); print(f"{q}: {c}/{t} ({pct(c, t)}%)")
    try:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        fig, ax = plt.subplots(figsize=(8, 3.6))
        labels = [q for q, _, _ in rows][::-1]; vals = [c for _, c, _ in rows][::-1]
        ax.barh(labels, vals, color="#2E7D4F"); ax.set_xlim(0, 24)
        ax.set_xlabel("Respondents (out of 24)"); ax.set_title("Survey results (n = 24)")
        plt.tight_layout(); fig.savefig(out / "survey_chart.png", dpi=150)
        print("Saved outputs/survey_chart.png")
    except ImportError:
        print("matplotlib not installed; skipped chart")
