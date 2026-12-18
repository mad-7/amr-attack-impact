# 5 Results

All results come from two batches, both produced after the depot-gridlock fix (Section 3.1, defence 7). The main batch has 300 paired runs: 12 attack variants, fleet sizes N = 4, 8, 12, 16 and 20, and 5 seeds per cell. Each run lasts 1,500 ticks, and the attack starts at tick 400 and lasts 150 ticks on the first ceil(0.5 N) robots. The sensitivity batch has 216 runs. One tick is one second of simulated time.

Intervals are 95% confidence intervals over seeds. "Pooled" means pooled over fleet sizes and seeds (25 runs per variant). With only 5 seeds per cell, many intervals are wide, and we do not rank variants whose intervals overlap. Across all 300 runs we recorded 0 collisions and 0 safety vetoes. As a reproducibility check, 4 cells re-simulated on a second machine were identical to the last digit, including the stored time series.

## 5.1 Baseline behaviour without attack

Table 3 and Fig. 3 show the no-attack baseline. Throughput rises from 91.5 ± 7.0 orders/hour with 4 robots to 342.5 ± 11.4 with 16 robots. At 20 robots the mean is 376.5 ± 52.9, so the gain from 16 to 20 robots is small relative to its interval, which is consistent with congestion limiting the fleet. After the gridlock fix, no baseline collapsed (none fell below 50% of the median for its fleet size).

The baseline is not free of safety events. They rise from 0.0 per 100 orders at 4 robots to 11.3 ± 8.6 at 20 robots. The safety component of the score is therefore a difference from a baseline whose floor is not zero, and the density limitation in Section 6.3 applies.

**Table 3.** No-attack baseline by fleet size (5 seeds each; mean ± 95% CI).

| Robots | Throughput (orders/hour) | Safety events per 100 orders |
|---|---|---|
| 4 | 91.5 ± 7.0 | 0.0 ± 0.0 |
| 8 | 181.5 ± 9.5 | 2.0 ± 3.5 |
| 12 | 260.7 ± 11.2 | 3.8 ± 4.8 |
| 16 | 342.5 ± 11.4 | 4.9 ± 3.2 |
| 20 | 376.5 ± 52.9 | 11.3 ± 8.6 |

![Fig. 3](../figures/baseline_scaling.png)
**Fig. 3.** No-attack baseline by fleet size (`baseline_scaling.png`): throughput (left) and safety events per 100 orders (right). Dots are individual seeds, the line is the mean. n = 5 seeds for each of 5 fleet sizes.

## 5.2 Operational impact by scenario

Table 4 gives, for each variant, the throughput retained, the resilience score, detection time and recovery time pooled over fleet sizes and seeds. Fig. 4 shows throughput retained for each variant and fleet size.

Motion termination (S6) causes the largest throughput loss. The pooled throughput retained is 76.8 ± 6.0% for adaptive victims and 78.8 ± 5.4% for random victims, and these intervals do not overlap those of any other variant. The other ten variants retain between 88.7 ± 3.1% (S2, report 'available' while busy) and 98.0 ± 2.6% (S3, false obstacle stops). For eight of the ten, the interval excludes 100%, so these attacks also cost some throughput. The exceptions are S3 false obstacle stops and S4 duplicate task. Within this group the intervals overlap widely, so we do not rank the variants. Throughput retained is a whole-run measure (Section 4.3): the attack lasts only 150 of the 1,400 ticks measured, so 77% means a loss of about 23% over the whole window, and the loss is much larger inside the attack and recovery period. For example, S1 drop messages retains 89.4 ± 2.5%, S1 delay messages 93.6 ± 3.2%, and S5 (dispatcher down) 93.2 ± 2.9%.

Attack impact grows modestly with fleet size (Table 5). Pooled over all variants, throughput retained falls from 93.6 ± 2.2% at 4 robots to 87.9 ± 3.8% at 20 robots, but the intervals of neighbouring fleet sizes overlap. Within single cells (5 runs) the intervals are wide: at 20 robots, S6 with adaptive victims retains 66.0 ± 24.2%. Obstruction blocks and near-collisions per run grow much faster than the retained throughput falls, from 2.1 and 0.9 at 4 robots to 77.0 and 25.3 at 20 robots (no intervals are reported for these counts).

**Persistent blocking at high fleet density.** For every run we stored the longest streak during which any robot was blocked, and whether a robot was still blocked at the end of the run. These counts were not checked against the deadlock detector. Table 10 gives them for the attack runs. Table 11 gives them for no-attack baselines that we re-ran with the same seeds and code (5 runs for each of 12, 16 and 20 robots).

Blocking at high density is not specific to attacks. Without any attack, 0 of 5 runs at 12 robots, 1 of 5 at 16 robots and 1 of 5 at 20 robots ended with a robot blocked. The mean longest blocked streak was 32.4, 58.4 and 91.0 ticks (maximum 88, 108 and 195 ticks), with 0.2, 1.0 and 3.0 aborted repositioning moves per run (defence 7). In the attack runs, the number of runs ending with a blocked robot rises from 0 of 60 at 4 robots to 23 of 60 at 20 robots, and the mean longest streak from 18.8 to 150.0 ticks.

Motion termination explains part of this by design: 32 of its 50 runs end with at least one frozen robot, so queues behind it are expected. Without S6, 27 of 250 attack runs end with a blocked robot (0 of 50 at 4 and at 8 robots, 1 of 50 at 12, 11 of 50 at 16 and 15 of 50 at 20). At 16 and 20 robots this share is similar to that of the baseline (1 of 5 in both cases) within what 5 baseline runs can resolve, so we make no claim that attacks make blocking more frequent. The worst episodes are longer in attack runs: the longest streak at 20 robots is 965 ticks (S1, delay messages), against 195 ticks in the longest baseline run at that size. We did not measure the causes of blocking, so we make no claim about whether or how an attack spreads through the fleet as a cascade.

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

![Fig. 4](../figures/main_retained_throughput.png)
**Fig. 4.** Throughput retained under attack for each variant and fleet size (`main_retained_throughput.png`; mean and 95% CI). Throughput retained is the number of orders completed in ticks 100 to 1,500 under attack as a percentage of the same window in the paired no-attack run; the attack covers 150 of these 1,400 ticks. n = 300 runs: 12 variants, 5 fleet sizes, 5 seeds per cell.

## 5.3 Detection and recovery

Detection is fast for most variants (Table 4, Fig. 5). Mean detection time is 3.3 to 11.0 ticks for S1, S2 (report 'available' while busy), S3 (position noise), S4 (forged reroute) and S6, and 25.9 ± 11.2 ticks for the two S4 variants hijack and duplicate. S1 detection time is the same in all runs (11.0 ± 0.0 ticks).

Two variants are often not detected at all: S2 (report 'busy' while idle) and S3 (false obstacle stops), each in 15 of 25 runs. Together they account for all 30 undetected runs among the 275 runs where detection applies. Their mean detection times (307.4 ± 131.3 and 216.1 ± 158.5 ticks) are computed only over the runs with a detection, and they may reflect unrelated defence events inside the window (Section 6.3). Table 8 shows which defence raised the first detection event in each run. Each variant is caught almost entirely by one defence. The watchdog catches both S1 variants in all 25 runs. The task-mismatch check catches S4 duplicate and hijack (25 of 25 each) and S2 report 'available' while busy (24 of 25). The route monitor catches S3 position noise and S4 forged reroute (25 of 25 each), and the stall detector catches S6 (25 of 25 each). The two silent variants are caught only by the route monitor, and only in 10 of 25 runs each.

Recovery time, measured from the end of the attack, has pooled means from 88.2 ± 30.5 ticks (S4 duplicate task) to 227.0 ± 66.1 ticks (S6 adaptive victims). Many of these intervals overlap, and we do not rank the variants. Only 3 of 300 runs never recovered within the run: 1 of 25 for S6 with adaptive victims and 2 of 25 for S6 with random victims.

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

![Fig. 5](../figures/main_detect_recover.png)
**Fig. 5.** Detection time (left) and recovery time (right) per variant (`main_detect_recover.png`; mean and 95% CI, pooled over seeds and fleet sizes). Counts of undetected and never-recovered runs are annotated. n = 300 runs.

## 5.4 Safety and integrity outcomes

No run had a collision, and the safety veto never applied. Table 9 gives the mean safety and integrity counters per attack run, next to the safety events of the paired no-attack runs (5.5 per run on average). No confidence intervals are available for these counts, so we only describe them.

The injected false stops of S3 (false obstacle stops) dominate: 42.6 emergency stops and 15.0 near-collisions per run, 57.6 safety events in all, against 5.5 in the baseline. Over the 25 runs this is 1,064 emergency stops in total. The forged reroute of S4 is the only variant with wrong deliveries (0.84 per run, 21 in total), and it also has the second highest near-collision count (14.6). The other variants have 5.9 to 11.5 safety events per run. The dispatcher outage (S5) is closest to the baseline (5.9). Obstruction blocks, which are delays and not safety events, are highest for the two S6 modes (45.2 and 40.8 per run, against 17.8 to 31.7 for the others), as expected when frozen robots block aisles. Because the baseline itself has safety events (Table 3), the counts are not all caused by the attacks.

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

## 5.5 Motion termination (S6): adaptive and random victims

We compared the two S6 modes on 25 matched pairs (same fleet size and seed). Differences are adaptive minus random, with 95% confidence intervals:

- resilience score: −0.33 (CI −8.42 to +7.77; adaptive higher in 10 pairs, lower in 13);
- throughput retained: −2.00 percentage points (CI −9.97 to +5.96; 12 higher, 12 lower);
- safety events: −2.76 (CI −5.98 to +0.46; 9 higher, 12 lower);
- recovery time: +50.45 ticks (CI −27.65 to +128.56; 8 higher, 12 lower; 22 pairs).

Every interval spans zero. The result is therefore inconclusive, not negative: with 5 seeds per cell the data cannot separate "no difference" from a moderate difference in either direction (Fig. 6). It applies only to our heuristic, which ranks victims by task progress, item on board and isolation, and not to an optimizing attacker such as that of [Gong 2025]. Pooled per mode, adaptive and random victims give similar detection times (9.6 ± 2.3 and 8.8 ± 1.7 ticks) and scores (80.2 ± 6.3 and 80.5 ± 5.4) (Table 4).

![Fig. 6](../figures/paired_adaptive_vs_random.png)
**Fig. 6.** Matched differences, adaptive minus random victims (`paired_adaptive_vs_random.png`): score, throughput retained, safety events and recovery time; mean and 95% CI for all pairs and per fleet size. 25 pairs (22 for recovery time), 5 per fleet size.

## 5.6 Resilience score and its sensitivity

**Score by variant.** Scores pooled per variant range from 65.7 ± 2.6 (S3 false obstacle stops) to 92.8 ± 2.8 (S3 position noise) (Table 4, Fig. 7). The lowest scores do not coincide with the largest throughput losses. S3 false obstacle stops has the lowest score (65.7) while retaining 98.0% of throughput, and S2 report 'busy' while idle scores 70.4 ± 4.5 while retaining 92.9%. Both variants are often undetected (15 of 25 runs each), which lowers the detection component, and the emergency stops of the S3 variant are counted as safety events. S6 retains the least throughput (76.8% and 78.8%) but scores about 80 (80.2 and 80.5). Raw metrics must therefore accompany the score. By fleet size, the pooled score falls from 87.9 ± 2.6 at 4 robots to 77.8 ± 3.7 at 20 robots (Table 5); the intervals of these two sizes do not overlap.

![Fig. 7](../figures/main_score_components.png)
**Fig. 7.** Mean resilience score per variant with its weighted components (`main_score_components.png`). Detection is omitted for the dispatcher outage, and the weights are renormalized. n = 300 runs.

**Sensitivity to scoring choices (offline rescoring of the 300 runs).** With the default choices, the rescored values equal the stored scores exactly. The three variants with the lowest default scores are S3 false obstacle stops, S2 report 'busy' while idle and S6 adaptive victims. Changing one scoring parameter at a time leaves the ranking of the 12 variants close to the default (Table 6): the Spearman rank correlation with the default ranking is between 0.916 and 1.000 for all 13 changes. The lowest values are for a sustain time of 120 ticks (0.916, mean score shift −7.15) and for RTO values of 450 and 150 ticks (0.951 and 0.958). With 500 random weight vectors drawn around the defaults (Dirichlet, concentration 20), the rank correlation has a median of 0.972, a 5th percentile of 0.867 and a minimum of 0.566. The mean score shift has a median of −0.05 and ranges from −12.63 to +6.90. The ranking is therefore stable under most single changes, but not under every set of weights.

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

**Sensitivity to simulation parameters (216 re-simulated runs).** Each change is paired with the default configuration of the same attack, fleet size and seed, and each row pools 6 to 30 paired runs of different attack variants (Table 7). With so few pairs and different attacks mixed, we read these changes as indicative. Five changes have intervals that exclude zero. A longer attack (300 ticks) lowers the score by 7.5 ± 5.3 and the throughput retained by 9.7 ± 3.2 percentage points, and a shorter one (60 ticks) raises them by 6.8 ± 3.1 and 5.5 ± 1.7. A smaller attack scope (25%) raises them by 8.1 ± 3.8 and 6.1 ± 2.8. Switching off the replanning of blocked robots lowers the score by 26.2 ± 13.6 and the throughput retained by 19.2 ± 18.7 points (18 paired runs, 3 attack variants), and switching off the stall rescue lowers them by 28.1 ± 23.0 and 41.2 ± 11.6 points (6 paired runs, S6 random victims only). For the other changes, the intervals include zero: message latency of 3 ticks, a reboot time of 4 ticks, a full attack scope (100%), the stall threshold (4 or 16 ticks) and the watchdog timeout (5 or 20 ticks). A reboot time of 4 ticks moves the mean score and the mean throughput retained in opposite directions (+5.3 and −4.4 points), but both intervals are wide.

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
