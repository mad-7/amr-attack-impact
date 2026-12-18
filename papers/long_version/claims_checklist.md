# Claims checklist

Evidence column: file in the repository, or "pending result" (a placeholder in `TODO_results.md`), or "NOT SUPPORTED" (needs author action). Paths are relative to the repository root.

## Introduction (Section 1)
| Claim | Evidence |
|---|---|
| A review lists cyberattacks among five disruption types in highly automated warehouses and notes cascading across systems [Rodriguez-Garcia 2025] | `docs/literature/related_work_draft.md` s.1; `docs/literature/reference_check.md` row 3 (abstract read) |
| Surveys catalogue vulnerabilities and countermeasures [Yaacoub 2021; Botta 2023] | `docs/literature/related_work_draft.md` key table (abstracts; Botta: record + short abstract) |
| Single-mechanism studies: cost map [Szvoren 2025], ROS 2 command injection [Gonzales 2026], motion termination [Gong 2025] | `docs/literature/reference_check.md` rows 5, 7; `docs/literature/gong2025_comparison.md` |
| Warehouse fleet studies under failures treat them as random [Wang 2026] | `docs/literature/related_work_draft.md` s.2 (abstract) |
| In the search we ran, no study combines the four elements | `docs/literature/systematic_search.md` s.7 (valid for that search only); to be re-checked in IEEE Xplore, Scopus, Google Scholar |
| Simulator, six scenarios, defences, paired baseline | `sim/README.md`; `docs/h1/method_section_draft.md` |
| Contribution 4: S6 only clear throughput loss (76.8% / 78.8% vs 88.7%-98.0%); two variants undetected in 30 of 50 runs; score ranks one of them lowest although 98.0% retained | `docs/h1/results_summary.md` lines 21-34 (per-variant table), 47 (undetected) |
| Limits: single task model, heuristic adaptive attacker, own design choices | `docs/literature/gong2025_comparison.md` s.4; `docs/h1/method_section_draft.md` s.7-8 |

## Related work (Section 2)
| Claim | Evidence |
|---|---|
| 147 records from seven queries; scoped, single-reviewer search | `docs/literature/systematic_search.md` s.3, 8 |
| 48 vulnerabilities; five disruption types | `docs/literature/reference_check.md` row 3 (the exact count should be re-checked in the article; a related report says 26) |
| Elsisi 2023, Szvoren 2025 (36% average delay), Younesi 2026 (simulation only), Gonzales 2026, Barbierato 2025 descriptions | `docs/literature/reference_check.md` rows 4-7; `docs/literature/related_work_draft.md` s.1 |
| Papanikolaou 2024: record only, no findings stated | `docs/literature/reference_check.md` row 1 |
| Gong 2025 description and Table 1 | `docs/literature/gong2025_comparison.md` s.1-2 (full text read) |
| "No safety events and no resilience score in Gong 2025" | `docs/literature/gong2025_comparison.md` s.3 |
| Yoeli 2021, Francos 2026, Sun 2026, Shepita 2025, Reithner 2021, Basan 2024 descriptions | `docs/literature/related_work_draft.md` s.1 and `docs/literature/systematic_search.md` s.6 (abstracts) |
| Lifelong MAPF, delay-robust MAPF, fulfilment simulation, dead zones, Hu 2026 | `docs/literature/related_work_draft.md` s.2 and key table. Note: Hu 2026 is described only as "reassigns tasks after failures" from its title; check the abstract wording |
| Resilience metrics literature (Weisman, Kott, Ellis, Cho, Cadet, Segovia, Cassottana, Cheng, Yeligeti, Prorok) | `docs/literature/related_work_draft.md` s.3 (abstracts) |
| Weisman 2025 AUC definition matches ours | `docs/literature/reference_check.md` row 2: consistent with the abstract; exact definition to be checked in the paper |

## System and threat model (Section 3)
| Claim | Evidence |
|---|---|
| Channel latency 1 tick; status report content; belief-based planning | `docs/h1/method_section_draft.md` s.3 |
| Nearest-idle allocation, prioritized space-time A*, at most 4 assignments per tick | same |
| Local safety layer, path rejection rules | same |
| Seven defences with thresholds (10, 5, 8, 60 ticks) | same; `sim/README.md` |
| Defence 7: a repositioning robot (parking, yield, rescue approach) blocked for 5 ticks aborts its move and becomes idle; needed because head-on repositioning pairs deadlocked the depot at 16-20 robots (some no-attack baselines collapsed) | `docs/h1/method_section_draft.md` s.3 defence (vii); `sim/README.md` 'Fix history that changes results'; regression test `DepotGridlockRegressionTests`. The collapse figures in `sim/README.md` come from superseded files and are not quoted in the paper |
| No authentication assumed | `docs/h1/method_section_draft.md` s.3 |
| Scenario table S1-S6, variants and parameters | `docs/h1/method_section_draft.md` s.4; `sim/README.md`; `experiments/h1_experiments.py` `VARIANTS`, `PROB` |
| Main design has 12 variants; `invalid` and `missed_obstacle` excluded | `experiments/h1_experiments.py` lines 18-26, 48-49 (`main` preset). This corrects the older method draft, which listed `invalid` among the variants |
| S6 adaptive heuristic is not Gong's optimization; our manager must detect the stall | `docs/literature/gong2025_comparison.md` s.3-4 |
| Scope = first ceil(s x N) robots | `docs/h1/method_section_draft.md` s.4 |
| Attack classes "modelled on" Szvoren, Gonzales, Gong | `docs/h1/method_section_draft.md` s.4 (original also cited Papanikolaou, Younesi; omitted here) |

## Setup and metrics (Section 4)
| Claim | Evidence |
|---|---|
| Map, sub-region, depot, stations, closed-loop backlog = fleet size | `docs/h1/method_section_draft.md` s.2; `docs/h1/figures/map_overview.png` |
| Main design: 12 variants x 5 fleet sizes x 5 seeds = 300 cells, scope 50%, 150 ticks, 1,500 ticks, start 400 | `experiments/h1_experiments.py` `PRESETS["main"]`; 300 cells per task brief |
| Sensitivity batch: 216 cells; parameters and values | `sim/README.md`; `experiments/h1_experiments.py` `SENS_FACTORS`; `docs/h1/method_section_draft.md` s.8 |
| Metric definitions, 100-tick warm-up, detection events incl. `stall` | `docs/h1/method_section_draft.md` s.6; `sim/evaluate.py` `DETECT_KINDS` |
| Safety counter definitions | `sim/README.md` (Safety counters) |
| Score formula, weights, RTO 300, detect target 30, safety budget 10, veto at 60 | `docs/h1/method_section_draft.md` s.7; `sim/README.md` |
| Throughput retained = attack / baseline throughput | metric name from earlier summaries; exact window in `analysis/summarize.py` to be confirmed (TODO) |
| Throughput in orders per hour; 1 tick = 1 s | `docs/h1/results_summary.md` line 6 |
| Offline rescoring reproduces stored scores exactly | `sim/README.md` |
| Reproducibility commands | `docs/h1/method_section_draft.md` s.9; `sim/README.md` |
| 4 cells re-simulated on a second machine identical, including series | `docs/h1/results_summary.md` line 8 |
| MovingAI benchmark reference [Stern 2019] | Owner-supplied BibTeX; not independently verified (TODO item 4) |

## Results (Section 5). RS = `docs/h1/results_summary.md`, RT = `docs/h1/results_tables.md`, SS = `docs/h1/sensitivity_scoring.txt`, SF = `docs/h1/sensitivity_factors.txt`
| Claim | Evidence |
|---|---|
| Design: 300 runs = 12 variants x 5 fleet sizes x 5 seeds; 1,500 ticks; attack from tick 400 for 150 ticks; first ceil(0.5 N) robots; 216 sensitivity runs | RS line 6; task brief for 216 |
| 0 collisions, 0 safety vetoes in all runs | RS line 7 |
| No baseline collapsed after the fix (none below 50% of the median per fleet size) | RS line 9 |
| Baseline throughput and safety events per fleet size (Table 3, Fig. 3) | RS lines 11-18; `baseline_scaling.png` |
| Gain from 16 to 20 robots small relative to its interval | RS lines 17-18 (342.5 +- 11.4; 376.5 +- 52.9); the 'consistent with congestion' wording is our reading |
| Per-variant throughput retained, score, detection, undetected, recovery, never recovered (Table 4) | RS lines 20-34 |
| S6 intervals do not overlap those of other variants; other ten variants 88.7%-98.0% | read off RS lines 23-34 (interval bounds); no new statistic computed |
| Fleet-size effect, near-collisions and obstruction blocks per run (Table 5) | RS lines 36-43 |
| 20 robots, S6 adaptive victims retained 66.0 +- 24.2 | RT line 59 |
| 3 of 300 never recovered (1 adaptive, 2 random) | RS lines 33-34, 46 |
| 30 of 275 undetected, 15 + 15 in two variants | RS line 47 |
| 1,064 emergency stops (S3 false stops only); 21 wrong deliveries (S4 forged reroute only) | RS lines 48-49 |
| Adaptive minus random: score -0.33 (-8.42..+7.77), throughput -2.00 pp (-9.97..+5.96), safety -2.76 (-5.98..+0.46), recovery +50.45 (-27.65..+128.56, n=22); 25 pairs; all intervals span zero, so inconclusive | RS lines 51-56; `paired_adaptive_vs_random.png` |
| Score drivers for S3 false stops (65.7) and S2 'busy' (70.4): detection component and emergency stops | RS line 77 (cautions); components figure `main_score_components.png`. The statement that emergency stops are counted as safety events is from the method (Section 4.3) |
| Offline rescoring equals stored scores exactly; default weakest three variants; rank correlations 0.916-1.000 over 13 one-at-a-time changes (Table 6); Dirichlet draws median 0.972, 5th percentile 0.867, min 0.566; score shift median -0.05, range -12.63..+6.90 | SS lines 1-23 |
| Simulation-parameter changes (Table 7), pooled means and paired-run counts; replanning off -26.2 / -19.2 pp (18 runs); rescue off -28.1 / -41.2 pp (6 runs) | RS lines 58-72; SF lines 1-35. "3 attack variants" for replanning off is counted from SF (drop, reroute, phantom_idle) |
| Throughput retained is a whole-run measure (ticks 100-1,500, 1,400 ticks; attack = 150 of them, about 11%; 77% = about 23% lost over the window); score throughput component uses ticks 400-1,150; detection within ticks 400-1,150 | RS lines 75-77 (section 'Definitions needed to read the numbers') |
| For eight of the ten non-S6 variants the interval excludes 100% (exceptions S3 false stops, S4 duplicate) | read off RS lines 23-32 interval bounds; wording requested by the parent session |
| Detection by defence (Table 8) | RS lines 79-92 |
| Per-variant safety and integrity counters, baseline 5.5 safety events per run (Table 9); 0.84 wrong deliveries per run = 21 / 25 | RS lines 94-108, 49 |
| Simulation-parameter changes with 95% CIs (Table 7); five intervals exclude zero (duration 300, duration 60, scope 25%, replanning off, rescue off); others include zero; pooled over variants, 6-30 pairs, indicative | RS lines 143-158 |
| Persistent blocking (Tables 10-11): baseline 0/5, 1/5, 1/5 runs ending blocked at 12/16/20 robots, mean longest streaks 32.4/58.4/91.0, maxima 88/108/195, move aborts 0.2/1.0/3.0; attack runs all variants by fleet size; S6 32 of 50 end with a frozen robot; non-S6 27 of 250 (0/50, 0/50, 1/50, 11/50, 15/50); 965 ticks longest (S1 delay, 20 robots) vs 195 in the longest baseline run | RS 'Persistent blocking in attack runs' section (lines 110-141, baseline table at its end). Not checked against the deadlock detector. The paper makes no claim that attacks raise the frequency of blocking and no cascade-mechanism claim (causes not measured) |
| Per-size mean and maximum streaks for non-S6 attack runs (52.2/90.3/137.2; 144/515/965) quoted in the parent session's message | NOT in `docs/h1/results_summary.md`: not used in the paper |

## Discussion and conclusion (Sections 6-7)
| Claim | Evidence |
|---|---|
| Sensitivity to timing at 16-20 robots; the fix was needed (Section 6.3, no numbers) | `sim/README.md` 'Fix history that changes results' |
| Limitations list | `docs/h1/method_section_draft.md` s.8; `sim/README.md` (Known limitations); `docs/literature/systematic_search.md` s.8 |
| Possible reasons (S5 robots keep executing held plans; silent variants create no inconsistency the other monitors check and the route monitor sees them only by chance; S6 recovery slow because rescue consumes robot time and queues dissolve slowly) | NOT SUPPORTED as findings: each is written in Section 6.1 as an untested hypothesis |
| 'Close to the stall threshold of 8 ticks' (S6 detection 8.8-9.6) | RS lines 33-34; threshold of 8 ticks from `docs/h1/method_section_draft.md` s.3 |
| Most other cited work judged from abstracts; Papanikolaou not read | `docs/literature/related_work_draft.md` key table |
| "A second layout or task model has not been tested" | `docs/h1/method_section_draft.md` s.8 lists it as an original plan, with no result file; confirm with the authors |
| Section 6.1-6.2 and conclusion statements | each rests on the Section 5 rows above; operator points rest on Table 7 (descriptive, no CIs) and Table 4 |
| Future work items (authentication, optimizing attacker, time windows, more seeds, hardware) | `docs/literature/gong2025_comparison.md` s.4; `docs/h1/method_section_draft.md` s.3 |
