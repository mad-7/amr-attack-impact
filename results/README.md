# Results

Raw run rows, one JSON object per line. Files are never edited by hand; runs are deterministic from `(config, seed)`.

| File in `h1/` | Contents |
|---|---|
| `main_v3.jsonl` | main batch, 300 paired runs |
| `sensitivity_v2.jsonl` | sensitivity batch, 216 runs |
| `baseline_blocking.jsonl` | blocking in the no-attack baselines |
| `check_v3.jsonl` | 48-cell smoke test |

Seeds used by the main batch: 0 to 4. Throw-away output goes to `results/scratch/` (ignored by git).
