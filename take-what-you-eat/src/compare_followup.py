"""Compare baseline vs follow-up share of plates with visible leftovers (Indicator 1).
Refuses to run on an empty template, so no result can be reported without real data."""
import csv, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent

def load(name):
    with open(ROOT / "data" / name) as f:
        r = next(csv.DictReader(f))
    if not r["plates_observed"].strip():
        sys.exit(f"{name} is still empty. Fill in real follow-up counts first.")
    return int(r["plates_observed"]), int(r["plates_with_visible_leftovers"])

b_t, b_l = load("baseline_observation.csv"); f_t, f_l = load("followup_observation.csv")
b, f = 100 * b_l / b_t, 100 * f_l / f_t
print(f"Baseline : {b_l}/{b_t} = {b:.1f}%")
print(f"Follow-up: {f_l}/{f_t} = {f:.1f}%")
print(f"Change   : {f - b:+.1f} percentage points")
print("Note: a short pilot shows an early signal only; it cannot prove the campaign alone caused the change.")
