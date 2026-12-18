# 4 Experimental Setup and Metrics

## 4.1 Warehouse and task model

**Layout.** We use the `warehouse-10-20-10-2-1` map of the MovingAI benchmark [Stern 2019] (161 x 63 cells), restricted to the sub-region x < 100, y < 33 (Fig. 1). The region has an open depot area (x <= 24) and six blocks of shelving separated by one-cell-wide aisles. Robots move on a 4-connected grid, and one simulation tick equals one cell move.
**Orders.** In the flow model, each order has a pickup cell drawn uniformly from the storage aisles (x >= 27) and a drop-off at one of six packing stations on the left wall (x = 1, y in {1, 7, 13, 19, 25, 31}). We call these stations P1-P6 to avoid confusion with the scenarios S1-S6. Orders are released in a closed loop, and the backlog equals the fleet size. The fleet is therefore always saturated, and throughput measures capacity. Robots start on distinct depot cells (3 <= x <= 22). Idle robots standing on a station are moved to a free bay in the depot. A second task model replays the benchmark start and goal pairs over the whole map. It produces almost no congestion and is not used in the experiments. Battery, time windows and human workers are not modelled.

![Fig. 1: map and study region](../../../docs/h1/figures/map_overview.png)
**Fig. 1.** Benchmark map, study region, depot and packing stations.
## 4.2 Experimental design

**Main experiment.** The design crosses 12 attack variants (Section 3.2), five fleet sizes N in {4, 8, 12, 16, 20} and five seeds {0, ..., 4}, which gives 300 cells. The attack scope is 50% of the robots and the attack window lasts 150 ticks. Each run simulates 1,500 ticks, and the attack starts at tick 400. The seed fixes the order stream, the robot start cells and the attack randomness. Every attack run is paired with a no-attack run of the same fleet size and seed, which serves as the baseline (common random numbers). We summarize each scenario, variant and fleet size by its mean and a 95% confidence interval over seeds.

**Sensitivity experiment.** A second batch of 216 cells varies one simulation parameter at a time around its default (Section 4.4).

## 4.3 Metrics

All metrics come from simulator ground truth, not from the manager's belief.

- **Throughput** is the number of completed orders per hour of simulated time (one tick is one second) after a 100-tick warm-up. **Throughput retained** is a whole-run measure: the orders completed in ticks 100 to 1,500 (1,400 ticks) in the attack run, divided by the orders completed in the same window of the paired no-attack run, in percent. The attack lasts 150 of these 1,400 ticks (about 11%), so a value of 77% means a loss of about 23% over the whole window, and the loss is much larger inside the attack and recovery period. The throughput component of the resilience score uses a different window (Section 4.4).
- **Order cycle time** is reported as mean and 95th percentile. We also record robot utilization, and the shares of time spent idle, waiting and blocked.
- **Detection time** is the number of ticks from the start of the attack to the first manager detection event (`offline`, `anomaly`, `deviation` or `stall`) within ticks 400 to 1,150, that is, from the attack start to the end of the attack plus two recovery-time objectives. An undetected attack has no detection time.
- **Recovery time** is the number of ticks after the attack ends until the trailing 100-tick throughput is at least 80% of the baseline's for 60 consecutive ticks. It is 0 if throughput never degraded and undefined if it never recovered.
- **Safety counters.** An *obstruction* is a robot waiting behind a stationary, frozen or waiting robot; it is a delay and not a safety event. A *near-collision* is a situation in which two robots are about to enter the same cell or swap cells and the local safety layer prevents it. An *emergency stop* is a false stop injected by the S3 `phantom_obstacle` variant. *Collisions* are counted separately. Safety events are the sum of near-collisions, emergency stops and collisions. A near-collision is a simulation-level proxy, not a measured proximity distance.
- **Integrity counters.** *Wrong deliveries* are tasks reported done away from their drop-off; such an order is not counted as completed. We also count duplicate completions, requeued tasks, replans and yields.

## 4.4 Resilience score

The score follows the area-under-the-curve idea of [Weisman 2025] and the recovery-time-objective-based Normalized Resilience Index of [Cho 2025]. Let t_d and t_e be the start and end of the attack, RTO = 300 ticks the recovery-time objective, and B(t) and A(t) the completion series (completed orders) of the baseline and attack runs. The five components are:

- P_ops = min(1, sum A(t) / sum B(t)) over [t_d, t_e + 2 RTO), which is ticks 400 to 1,150 here;
- P_recovery = min(1, RTO / recovery time), with 0 if the fleet never recovers and 1 if throughput never degraded;
- P_detect = min(1, 30 ticks / detection time), with 0 if the attack is undetected;
- P_safety = max(0, 1 - E / 10), where E is the number of extra safety events per 100 tasks relative to the paired baseline;
- P_integrity = 1 - (wrong deliveries + duplicate and rogue completions) / (completed orders + wrong deliveries).

The score is

Score = 100 x (0.35 P_ops + 0.25 P_recovery + 0.20 P_detect + 0.15 P_safety + 0.05 P_integrity).

For the manager outage (S5) and for attacks that tamper with nothing the manager could observe, there is nothing to detect. In these cases P_detect is dropped and the remaining weights are renormalized. A safety veto caps the score at 60 if the attack causes more collisions than the baseline.

The weights, the RTO, the detection target of 30 ticks, the safety budget of 10 extra events per 100 tasks and the recovery rule are our design choices, not universal constants. We therefore report the raw metrics next to the score and test the dependence of the results on these choices.

## 4.5 Sensitivity analysis

The analysis has two parts, and all comparisons are paired and deterministic.

**Scoring choices, evaluated offline.** Each result row stores the per-tick throughput series of the attack and the baseline run and the detection events. We can therefore recompute the score under different choices without re-simulating: component weights (Dirichlet draws around the defaults), RTO (150 to 600 ticks), detection target (15 to 60 ticks), recovery threshold (70% to 90%), recovery window (50 to 200 ticks), sustain time (30 to 120 ticks) and safety budget (5 to 20 events per 100 tasks). The outcome is the Spearman rank correlation between the ranking of attack variants under the changed choice and under the default choice.

**Simulation parameters, by re-simulation.** We vary one parameter at a time in a dedicated batch of 216 cells: watchdog timeout (5, 10, 20 ticks), message latency (1, 3 ticks), replanning on or off, stall threshold (4, 8, 16 ticks), reboot time (2, 4 ticks), rescue on or off, attack scope (25%, 50%, 100%) and attack duration (60, 150, 300 ticks). Each parameter is varied only for the attacks where it matters, five attack variants in all, with 8 and 12 robots and 3 seeds. Each change is compared with the default configuration of the same attack, fleet size and seed. Baselines are re-run for every changed configuration, because they depend on it.

## 4.6 Reproducibility

The simulator uses only the Python standard library (Python 3.10 or later). Every run is reproducible from its configuration and seed. The batches are run with `python -m experiments.h1_experiments` (presets `main` and `sensitivity`), the tables are produced with `python -m analysis.summarize`, and the tests run with `python -m unittest discover -s tests -t .`. As a check, 4 cells re-simulated on a second machine were identical to the last digit, including the stored time series. [[RESULT: repository or archive URL for the code and result files, to be added when the authors decide on release]]
