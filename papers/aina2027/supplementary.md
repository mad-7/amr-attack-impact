# Supplementary material for the AINA-2027 paper

Full tables (all numbers copied from `docs/h1/results_summary.md`, `docs/h1/sensitivity_scoring.txt` and `docs/h1/sensitivity_factors.txt`) that were moved out of the 12-page paper. Data: `results/h1/main_v3.jsonl` (300 runs) and `results/h1/sensitivity_v2.jsonl` (216 runs). Table numbers here are those of the long version (`papers/long_version/sections/05_results.md`).

Throughput retained is a whole-run measure (ticks 100-1,500, paired no-attack run = 100%); detection time is counted within ticks 400-1,150; the score's throughput component uses ticks 400-1,150. Intervals are 95% confidence intervals over seeds.

**Table 3.** No-attack baseline by fleet size (5 seeds each; mean ± 95% CI).

| Robots | Throughput (orders/hour) | Safety events per 100 orders |
|---|---|---|
| 4 | 91.5 ± 7.0 | 0.0 ± 0.0 |
| 8 | 181.5 ± 9.5 | 2.0 ± 3.5 |
| 12 | 260.7 ± 11.2 | 3.8 ± 4.8 |
| 16 | 342.5 ± 11.4 | 4.9 ± 3.2 |
| 20 | 376.5 ± 52.9 | 11.3 ± 8.6 |

**Table 10.** Persistent blocking in attack runs, all 12 variants pooled (60 runs per fleet size).

| Robots | Runs ending with a robot blocked | Mean longest blocked streak (ticks) | Maximum longest streak (ticks) |
|---|---|---|---|
| 4 | 0 | 18.8 | 265 |
| 8 | 1 | 34.3 | 171 |
| 12 | 7 | 68.8 | 406 |
| 16 | 15 | 95.3 | 515 |
| 20 | 23 | 150.0 | 965 |

**Table 11.** Persistent blocking in no-attack baselines re-run with the same seeds and code (1,500 ticks).

| Robots | Runs | Runs ending with a robot blocked | Mean longest blocked streak (ticks) | Maximum (ticks) | Mean move aborts per run |
|---|---|---|---|---|---|
| 12 | 5 | 0 | 32.4 | 88 | 0.2 |
| 16 | 5 | 1 | 58.4 | 108 | 1.0 |
| 20 | 5 | 1 | 91.0 | 195 | 3.0 |

**Table 4.** Per attack variant, pooled over fleet sizes and seeds (25 runs each; mean ± 95% CI). Throughput retained is a whole-run measure (ticks 100 to 1,500, paired no-attack run = 100%). Detection time is the mean over runs in which a detection occurred; "undetected" counts runs without one. S5 has no detection time because there is nothing for the manager to detect.

| Scenario | Variant | Throughput retained (%) | Score | Detection (ticks) | Undetected | Recovery (ticks) | Never recovered |
|---|---|---|---|---|---|---|---|
| S1 | delay messages (+20 ticks) | 93.6 ± 3.2 | 87.9 ± 3.6 | 11.0 ± 0.0 | 0/25 | 170.1 ± 30.8 | 0/25 |
| S1 | drop messages | 89.4 ± 2.5 | 89.2 ± 3.1 | 11.0 ± 0.0 | 0/25 | 176.5 ± 32.2 | 0/25 |
| S2 | report 'available' while busy | 88.7 ± 3.1 | 86.4 ± 3.2 | 3.3 ± 1.3 | 0/25 | 211.2 ± 28.6 | 0/25 |
| S2 | report 'busy' while idle | 92.9 ± 2.9 | 70.4 ± 4.5 | 307.4 ± 131.3 | 15/25 | 176.6 ± 40.6 | 0/25 |
| S3 | false obstacle stops | 98.0 ± 2.6 | 65.7 ± 2.6 | 216.1 ± 158.5 | 15/25 | 109.9 ± 41.4 | 0/25 |
| S3 | position noise | 93.2 ± 2.7 | 92.8 ± 2.8 | 4.4 ± 2.1 | 0/25 | 117.9 ± 17.2 | 0/25 |
| S4 | duplicate task | 97.3 ± 3.6 | 89.4 ± 3.5 | 25.9 ± 11.2 | 0/25 | 88.2 ± 30.5 | 0/25 |
| S4 | forged reroute | 91.5 ± 2.4 | 85.2 ± 3.2 | 5.1 ± 1.5 | 0/25 | 153.2 ± 17.8 | 0/25 |
| S4 | hijack idle robot | 95.9 ± 2.5 | 91.1 ± 2.7 | 25.9 ± 11.2 | 0/25 | 101.6 ± 36.6 | 0/25 |
| S5 | dispatcher down | 93.2 ± 2.9 | 91.8 ± 4.7 | n/a | n/a | 136.2 ± 40.3 | 0/25 |
| S6 | adaptive victims | 76.8 ± 6.0 | 80.2 ± 6.3 | 9.6 ± 2.3 | 0/25 | 227.0 ± 66.1 | 1/25 |
| S6 | random victims | 78.8 ± 5.4 | 80.5 ± 5.4 | 8.8 ± 1.7 | 0/25 | 184.1 ± 36.1 | 2/25 |

**Table 5.** Effect of fleet size, all 12 variants pooled (60 runs per size). Counts are means per attack run.

| Robots | Throughput retained (%) | Score | Near-collisions per run | Obstruction blocks per run |
|---|---|---|---|---|
| 4 | 93.6 ± 2.2 | 87.9 ± 2.6 | 0.9 | 2.1 |
| 8 | 92.2 ± 1.7 | 85.8 ± 3.0 | 3.3 | 4.7 |
| 12 | 90.7 ± 2.9 | 86.4 ± 3.0 | 6.5 | 18.4 |
| 16 | 89.5 ± 1.9 | 83.2 ± 2.9 | 12.0 | 29.8 |
| 20 | 87.9 ± 3.8 | 77.8 ± 3.7 | 25.3 | 77.0 |

**Table 8.** First detection event per run, by defence (runs where detection applies; 25 runs per variant). Offline = heartbeat watchdog, anomaly = task-mismatch check, deviation = route monitor, stall = stall detector.

| Scenario | Variant | Offline | Anomaly | Deviation | Stall | Undetected |
|---|---|---|---|---|---|---|
| S1 | delay messages (+20 ticks) | 25 | 0 | 0 | 0 | 0 |
| S1 | drop messages | 25 | 0 | 0 | 0 | 0 |
| S2 | report 'available' while busy | 0 | 24 | 1 | 0 | 0 |
| S2 | report 'busy' while idle | 0 | 0 | 10 | 0 | 15 |
| S3 | false obstacle stops | 0 | 0 | 10 | 0 | 15 |
| S3 | position noise | 0 | 0 | 25 | 0 | 0 |
| S4 | duplicate task | 0 | 25 | 0 | 0 | 0 |
| S4 | forged reroute | 0 | 0 | 25 | 0 | 0 |
| S4 | hijack idle robot | 0 | 25 | 0 | 0 | 0 |
| S6 | adaptive victims | 0 | 0 | 0 | 25 | 0 |
| S6 | random victims | 0 | 0 | 0 | 25 | 0 |

**Table 9.** Mean safety and integrity counters per attack run (25 runs per variant), and safety events of the paired no-attack runs. Safety events = near-collisions + emergency stops + collisions.

| Scenario | Variant | Near-collisions | Obstruction blocks | Emergency stops | Wrong deliveries | Safety events (attack) | Safety events (baseline) |
|---|---|---|---|---|---|---|---|
| S1 | delay messages (+20 ticks) | 11.5 | 23.6 | 0.0 | 0.00 | 11.5 | 5.5 |
| S1 | drop messages | 7.2 | 24.2 | 0.0 | 0.00 | 7.2 | 5.5 |
| S2 | report 'available' while busy | 8.7 | 19.1 | 0.0 | 0.00 | 8.7 | 5.5 |
| S2 | report 'busy' while idle | 9.7 | 31.7 | 0.0 | 0.00 | 9.7 | 5.5 |
| S3 | false obstacle stops | 15.0 | 23.6 | 42.6 | 0.00 | 57.6 | 5.5 |
| S3 | position noise | 6.4 | 17.8 | 0.0 | 0.00 | 6.4 | 5.5 |
| S4 | duplicate task | 10.2 | 23.0 | 0.0 | 0.00 | 10.2 | 5.5 |
| S4 | forged reroute | 14.6 | 21.4 | 0.0 | 0.84 | 14.6 | 5.5 |
| S4 | hijack idle robot | 9.3 | 22.8 | 0.0 | 0.00 | 9.3 | 5.5 |
| S5 | dispatcher down | 5.9 | 23.8 | 0.0 | 0.00 | 5.9 | 5.5 |
| S6 | adaptive victims | 7.0 | 45.2 | 0.0 | 0.00 | 7.0 | 5.5 |
| S6 | random victims | 9.8 | 40.8 | 0.0 | 0.00 | 9.8 | 5.5 |

**Table 6.** Spearman rank correlation of the ranking of the 12 variants with the default ranking, and mean score shift, when one scoring parameter is changed.

| Parameter | Value | Rank corr. | Mean score shift |
|---|---|---|---|
| RTO (ticks) | 150 | 0.958 | −6.11 |
| RTO | 450 | 0.951 | +1.50 |
| RTO | 600 | 0.972 | +1.42 |
| Detection target (ticks) | 15 | 0.965 | −0.67 |
| Detection target | 60 | 0.979 | +0.57 |
| Recovery threshold | 0.7 | 0.993 | +0.27 |
| Recovery threshold | 0.9 | 1.000 | −0.68 |
| Recovery window (ticks) | 50 | 1.000 | −0.38 |
| Recovery window | 200 | 0.993 | −1.19 |
| Sustain time (ticks) | 30 | 0.986 | +0.44 |
| Sustain time | 120 | 0.916 | −7.15 |
| Safety budget (events per 100 tasks) | 5 | 1.000 | −1.82 |
| Safety budget | 20 | 0.993 | +1.98 |

**Table 7.** Mean change versus the default configuration of the same attack, fleet size and seed, pooled over the attack variants where the factor applies (mean ± 95% CI; paired runs of different variants are pooled, so read as indicative).

| Factor | Level | Paired runs | Score change | Throughput retained change (pp) |
|---|---|---|---|---|
| Attack duration | 300 ticks | 30 | −7.5 ± 5.3 | −9.7 ± 3.2 |
| Attack duration | 60 ticks | 30 | +6.8 ± 3.1 | +5.5 ± 1.7 |
| Message latency | 3 ticks | 24 | −5.0 ± 6.1 | −0.2 ± 5.2 |
| Replanning of blocked robots | off | 18 | −26.2 ± 13.6 | −19.2 ± 18.7 |
| Stall rescue | off | 6 | −28.1 ± 23.0 | −41.2 ± 11.6 |
| Attack scope | 25% | 24 | +8.1 ± 3.8 | +6.1 ± 2.8 |
| Attack scope | 100% | 24 | −2.4 ± 6.1 | −1.8 ± 4.1 |
| Reboot time | 4 ticks | 6 | +5.3 ± 18.2 | −4.4 ± 8.0 |
| Stall threshold | 16 ticks | 6 | +3.0 ± 19.3 | −2.9 ± 25.6 |
| Stall threshold | 4 ticks | 6 | +5.8 ± 16.9 | −1.3 ± 11.4 |
| Watchdog timeout | 20 ticks | 6 | +1.1 ± 2.0 | +1.7 ± 2.2 |
| Watchdog timeout | 5 ticks | 6 | +0.0 ± 0.0 | +0.0 ± 0.0 |


## Figures not included in the paper

- Mean resilience score per variant with weighted components: `papers/long_version/figures/main_score_components.png` (long version, Fig. 7). It was dropped from the 12-page paper for space; it shows that the low score of S3 false obstacle stops and S2 'busy' while idle comes from the detection component (undetected runs).
- No-attack baseline by fleet size, throughput and safety events: `papers/long_version/figures/baseline_scaling.png` (long version, Fig. 3). In the paper this is a short paragraph with numbers.
- Adaptive minus random victims, matched differences for all pairs and per fleet size: `papers/long_version/figures/paired_adaptive_vs_random.png` (long version, Fig. 6). In the paper this is a paragraph with the four paired differences.
