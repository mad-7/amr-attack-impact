# Impact of cyberattacks on a warehouse AMR fleet (H1)

How much does a cyberattack cost a warehouse fleet of autonomous mobile robots (AMRs)? This repository holds a seeded,
reproducible simulator, the experiment results, and the paper draft (AINA-2027, Springer LNCS, 12 pages).

**Status:** research draft, not yet submitted.

## What is in the study

- A discrete-time simulator of a warehouse AMR fleet on a benchmark map (MovingAI `warehouse-10-20-10-2-1`).
  The fleet manager plans from a belief state built from robot status messages and has simple defences
  (heartbeat watchdog, task-mismatch check, route monitor, replanning of blocked robots, stall detection with rescue).
- Six attack scenarios, 12 variants: S1 message loss or delay, S2 false status, S3 sensor manipulation,
  S4 command injection, S5 manager outage, S6 motion termination (random or adaptive victims).
- Every attack run is paired with a no-attack run of the same fleet size and seed.
- Metrics: throughput retained, detection time, recovery time, safety counters, and a 0-100 resilience score.
- Main batch: 12 variants x fleet sizes 4/8/12/16/20 x 5 seeds = 300 paired runs; a sensitivity batch of 216 runs.

## Main findings (from `docs/h1/results_summary.md`)

- Motion termination (S6) causes the largest throughput loss: 76.8% (adaptive) and 78.8% (random) retained,
  against 88.7% to 98.0% for the other ten variants.
- Most attacks are detected within a few ticks, but 30 of 275 detectable runs went undetected, all in two variants
  (a false "busy" status and false obstacle stops). 3 of 300 runs never recovered.
- No collisions in any run. The score ranks false obstacle stops lowest although that variant retains 98.0% of
  throughput, so raw metrics must be read with it.
- An adaptive attacker with a simple heuristic was not measurably stronger than a random one (inconclusive).

These are simulation results under design choices made by the authors (one layout, one task model, 5 seeds per cell,
self-chosen score weights). They support comparison between scenarios, not predictions for a real warehouse.

## Layout

| Folder | Contents |
|---|---|
| `sim/` | simulator library (standard library only) |
| `experiments/` | batch runners, sensitivity analysis, single runs |
| `analysis/` | result files to tables and figures |
| `tests/` | unit and pipeline tests |
| `data/benchmark/` | MovingAI warehouse map and scenario files |
| `results/h1/` | raw run rows (JSON lines) |
| `docs/` | plan, generated tables and figures, related work |
| `papers/` | the AINA paper, its long version, and the NCITIS-26 extended abstract |

`sim/` also contains options used by the follow-up study on detection (`trigger_mode` and related settings).
Their default, `legacy`, is the behaviour used here.

## Quick start

Python 3.10 or newer. The simulator needs no third-party packages; figures need `pip install -r requirements-analysis.txt`.

```powershell
python -m experiments.run --robots 12 --attack actuation_stop --mode random --start 400 --duration 150
python -m unittest discover -s tests -t .
```

The tests take a few minutes.

## Reproduce the results

```powershell
python -m experiments.h1_experiments --preset main --workers 7 --out results/h1/main_v3.jsonl
python -m experiments.h1_experiments --preset sensitivity --workers 7 --out results/h1/sensitivity_v2.jsonl
python -m analysis.report --main results/h1/main_v3.jsonl --sens results/h1/sensitivity_v2.jsonl --preset main
python -m analysis.make_summary
python -m analysis.paper_figures results/h1/main_v3.jsonl
```

The runner is resumable, so with the stored result files present it only runs missing cells. The full batches take many
hours on a laptop. Runs are deterministic from `(config, seed)`.

## Build the paper

```powershell
cd papers/aina2027
latexmk -pdf main.tex
```

## References

The benchmark map is from MovingAI (Stern et al., 2019). The motion-termination attack follows Gong et al. (2025);
see `papers/aina2027/refs.bib` for the full list.

## License

No license has been chosen yet. Until one is added, all rights are reserved by the authors.
