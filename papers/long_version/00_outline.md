# Paper outline (working document)

**Working title (open decision):** *How Much Does a Cyberattack Cost a Warehouse AMR Fleet? A Simulation Study of Throughput, Safety, Detection and Recovery*
Alternatives: (a) "Operational and Safety Resilience of Warehouse AMR Fleets under Message-Level and Actuation Attacks: A Simulation Study"; (b) "Measuring Cyber Resilience of a Warehouse AMR Fleet Manager under Six Attack Scenarios".

## Assumptions (venue-neutral)
- Conference paper, about 6-8 pages, two-column IEEE-style. Body text target about 5,000 words plus 4-5 figures and 2-3 tables; references extra.
- No venue is chosen. Page limit, template, double-blind rules and the AI-assistance policy are open decisions.
- AI-assistance disclosure is the authors' responsibility under the target venue's policy.
- Results come from `results/h1/main_v3.jsonl` (300 runs) and `results/h1/sensitivity_v2.jsonl` (216 runs), produced after the depot-gridlock fix. Earlier result files are superseded and no number from them may appear in the paper. Section 5 is a skeleton; every missing number is a `[[RESULT: ...]]` placeholder listed in `TODO_results.md`.

## Word budget
| Section | File | Words |
|---|---|---|
| Abstract | `00_abstract.md` | 200 |
| 1 Introduction | `01_introduction.md` | 650 |
| 2 Related Work | `02_related_work.md` | 800 |
| 3 System and Threat Model | `03_system_threat_model.md` | 1,000 |
| 4 Experimental Setup and Metrics | `04_setup_metrics.md` | 1,000 |
| 5 Results (skeleton, to fill) | `05_results.md` | 700 |
| 6 Discussion and Limitations | `06_discussion.md` | 650 |
| 7 Conclusion | `07_conclusion.md` | 200 |
| Total body | | about 5,200 |

## Terminology (fixed)
Scenarios S1-S6 (S1 communication loss, S2 false status, S3 sensor/navigation manipulation, S4 command injection, S5 fleet-manager outage, S6 motion termination); "throughput retained"; "detection time"; "recovery time"; "resilience score"; "obstruction" (waiting behind a stationary robot: a delay), "near-collision" (two robots about to enter the same cell or swap cells, stopped by the local safety layer), "emergency stop" (false stop injected by S3 `phantom_obstacle`). Packing stations are called P1-P6 in the paper (the figure `map_overview` labels them S1-S6, which clashes with the scenario names: regenerate the figure with P1-P6 labels before submission).

## Figures and tables (as built)
| ID | Content | Section | File |
|---|---|---|---|
| Fig. 1 | Map, study region, depot, packing stations P1-P6 | 4 | `figures/map_overview.png` |
| Fig. 2 | System and threat model | 3 | `figures/fig2_system_threat_model.png` (script `figures/make_fig2.py`) |
| Tab. 1 | Comparison with Gong 2025 | 2 | text |
| Tab. 2 | Scenarios S1-S6 and variants | 3 | text |
| Tab. 3 | No-attack baseline by fleet size | 5.1 | `docs/h1/results_summary.md` |
| Fig. 3 | Baseline throughput and safety events | 5.1 | `figures/baseline_scaling.png` |
| Tab. 4, Tab. 5 | Per-variant and per-fleet-size results | 5.2 | `docs/h1/results_summary.md` |
| Fig. 4 | Throughput retained per variant and fleet size | 5.2 | `figures/main_retained_throughput.png` |
| Fig. 5 | Detection and recovery time | 5.3 | `figures/main_detect_recover.png` |
| Fig. 6 | Adaptive minus random victims (paired) | 5.5 | `figures/paired_adaptive_vs_random.png` |
| Fig. 7 | Score components per variant | 5.6 | `figures/main_score_components.png` |
| Tab. 6, Tab. 7 | Scoring and simulation-parameter sensitivity | 5.6 | `docs/h1/sensitivity_scoring.txt`, `docs/h1/sensitivity_factors.txt` |

Space check: if over the page limit, move Tables 6-7 and Fig. 6 to an appendix and merge Tables 4-5.

## Claims the paper will make
See `claims_checklist.md` for evidence per claim. In short:
1. We provide a reproducible, seeded simulator of a congestion-capable warehouse AMR fleet with a manager that plans from a belief state and has simple defences (design claim).
2. We define six attack scenarios under one protocol and measure each against a paired no-attack baseline (design claim).
3. We report throughput retained, detection time, recovery time, safety counters and a 0-100 resilience score per scenario and fleet size (Section 5).
4. In the search we ran, we found no study combining the four elements listed in Section 1 (modest gap claim).
5. Motion termination (S6): adaptive victims were not measurably stronger than random ones (score difference -0.33, 95% CI -8.42 to +7.77, 25 pairs); inconclusive, not negative.
6. The ranking of variants changes little under single changes of scoring parameters (Spearman 0.916 to 1.000) and more under random weights (5th percentile 0.867).

## Order of drafting
Sections 1-7 in order, humanizer pass after each, abstract last.
