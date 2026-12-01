# Take What You Eat

A campus food-waste awareness action for Bennett University.
**Course:** 2026CSAE102 Technology and Sustainability | **SDG 12** Responsible Consumption and Production
**Author:** Charchit Sharma (S26CSEAIU0142) | **Teacher:** Inderjeet Gupta Sir

> Message: *Start with what you can finish. Take more if you need it.*

## What this repository holds
| Folder | Contents |
|---|---|
| `data/` | Baseline observation and survey summary (aggregate counts), plus a blank follow-up template |
| `src/` | Python scripts that summarise the data and compare baseline vs follow-up |
| `campaign/` | Poster files and photographs (add your own, see the READMEs inside) |
| `docs/` | Milestone reports and the design notes |
| `outputs/` | Generated summary tables and charts |

## Quick start
```bash
pip install -r requirements.txt
python src/analyze_baseline.py          # prints and saves baseline + survey summary
python src/compare_followup.py          # only after you fill data/followup_observation.csv
```

## Status (Milestone 2)
- Baseline observation: 998 plates, 284 with visible leftovers (28.5%), 15-22 Nov 2026 (visual count, not weighed)
- Survey: 24 responses on 22 Nov 2026 (23 first-years)
- Posters displayed at the cafeteria, hostel block and tuck shops
- **Follow-up data: not yet collected. No reduction in food waste is claimed.**

## Limitations
Small, first-year-heavy sample; visual count and self-reported answers; no staff interviews included.
Raw per-response survey rows are not in this repo; only aggregate counts are available in the source material.
