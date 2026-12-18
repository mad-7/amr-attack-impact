# TODO: placeholders and open items

## Result placeholders: all filled
Every `[[RESULT: ...]]` placeholder in Sections 0-7 was filled from `docs/h1/results_summary.md`, `docs/h1/results_tables.md`, `docs/h1/sensitivity_scoring.txt` and `docs/h1/sensitivity_factors.txt` (data: `results/h1/main_v3.jsonl`, 300 runs; `results/h1/sensitivity_v2.jsonl`, 216 runs). The evidence for each statement is in `claims_checklist.md`. Figures used (copied to `papers/long_version/figures/`): `baseline_scaling`, `main_retained_throughput`, `main_detect_recover`, `paired_adaptive_vs_random`, `main_score_components` (Figs. 3-7), `map_overview` (Fig. 1), plus our own `fig2_system_threat_model` (Fig. 2).

## Still open
| # | Where | What is missing | Who or what |
|---|---|---|---|
| 1 | `sections/04_setup_metrics.md` 4.6 | `[[RESULT: repository or archive URL ...]]`: URL of the code and result files | authors' release decision |
| 2 | Section 4.3 | DONE: throughput-retained window (ticks 100-1,500) and detection/recovery definitions added from `docs/h1/results_summary.md` | none |
| 3 | Section 5.2 | DONE: persistent blocking (Tables 10-11), without any cascade claim. Optional: per-size mean and maximum streaks for non-S6 attack runs (quoted in a message but absent from `docs/h1/results_summary.md`) | add to the summary file if the authors want them in the paper |
| 4 | Section 5.3 | DONE: detections by defence (Table 8) | none |
| 5 | Section 5.4 | DONE: per-variant counters with paired-baseline safety events (Table 9); no CIs available for these counts | none |
| 6 | Section 5.6 | DONE: CIs for the simulation-parameter changes (Table 7) | none |
| 7 | `references.md` | verify Stern 2019 (user-supplied BibTeX); complete volumes and pages from publisher records | authors |
| 8 | Section 2 | repeat the literature search in IEEE Xplore, Scopus and Google Scholar and re-check the gap statement (`docs/literature/systematic_search.md`, section 9) | authors |
| 9 | Section 2 | Hu 2026 is described from its title and abstract only: check wording; Rodriguez-Garcia 2025 "48 vulnerabilities": check against the article | authors |
| 10 | Whole paper | length: far over the roughly 5,200-word budget (Section 5 now has Tables 3-9); parent session said to leave it until venue and page limit are chosen | authors |
| 11 | Whole paper | venue, template, page limit, title, AI-assistance disclosure | authors |
| 12 | Fig. 2 | check that box labels match the final defences | authors |
