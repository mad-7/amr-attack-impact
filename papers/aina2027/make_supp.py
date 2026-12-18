import re, pathlib

src = pathlib.Path("../long_version/sections/05_results.md").read_text(encoding="utf-8")
blocks = src.split("\n\n")
out = ["# Supplementary material for the AINA-2027 paper",
       "",
       "Full tables (all numbers copied from `docs/h1/results_summary.md`, `docs/h1/sensitivity_scoring.txt` and `docs/h1/sensitivity_factors.txt`) "
       "that were moved out of the 12-page paper. Data: `results/h1/main_v3.jsonl` (300 runs) and `results/h1/sensitivity_v2.jsonl` (216 runs). "
       "Table numbers here are those of the long version (`papers/long_version/sections/05_results.md`).",
       "",
       "Throughput retained is a whole-run measure (ticks 100-1,500, paired no-attack run = 100%); detection time is counted within ticks 400-1,150; "
       "the score's throughput component uses ticks 400-1,150. Intervals are 95% confidence intervals over seeds.",
       ""]
n = 0
for i, b in enumerate(blocks):
    if b.startswith("**Table"):
        out.append(b)
        out.append("")
        # the table itself is the next block
        out.append(blocks[i + 1])
        out.append("")
        n += 1
out += ["## Figures not included in the paper",
        "",
        "- Mean resilience score per variant with weighted components: `papers/long_version/figures/main_score_components.png` (long version, Fig. 7). "
        "It was dropped from the 12-page paper for space; it shows that the low score of S3 false obstacle stops and S2 'busy' while idle comes from the detection component (undetected runs).",
        "- No-attack baseline by fleet size, throughput and safety events: `papers/long_version/figures/baseline_scaling.png` (long version, Fig. 3). In the paper this is a short paragraph with numbers.",
        "- Adaptive minus random victims, matched differences for all pairs and per fleet size: `papers/long_version/figures/paired_adaptive_vs_random.png` (long version, Fig. 6). In the paper this is a paragraph with the four paired differences.",
        ""]
pathlib.Path("supplementary.md").write_text("\n".join(out), encoding="utf-8")
print(n, "tables")
