# AINA-2027 version: changes, evidence and open items

**Result:** `main.pdf` is **12 pages including references and all figures and tables** (`latexmk -pdf main.tex`, MiKTeX 24.1, `llncs` class with `runningheads`, bibliography style `splncs04`). The last page has about a third of a page free.

## Venue facts used (from the CFP supplied by the authors, relayed by the parent session)
AINA-2027, Tirana, 24-26 March 2027; at most 12 pages including figures, tables and references (no extra pages used); Springer LNDECT; PDF through EDAS; deadline 25 November 2026. The CFP does not say whether review is blind or what the AI-assistance policy is: **neither was assumed.** The author block is `[Author names]`, `[Affiliations]`, `[Emails]` (the running head also shows `[Author names]`). If the review is blind, nothing else in the paper identifies the authors; the code-URL placeholder is `[Code and data URL to be added by the authors.]`. AI-assistance disclosure is the authors' responsibility under the venue's policy.

## Template
The official Springer template is **not yet in `papers/aina2027/template/`** (the folder is empty). The paper currently uses the generic `llncs` class and `splncs04` style from the MiKTeX installation. When the authors add the official template:
1. Copy the body of `main.tex` (from `\begin{abstract}` to the end, plus the `\title`, `\author`, `\institute` lines) into the template's main file; keep `refs.bib`, `figures/` and `supplementary.md`.
2. Check the document class options (the generic build uses `[runningheads]`; the AINA/LNDECT template may differ), the paper size (the current PDF is US-letter; Springer proceedings use A4), and that `\bibliographystyle{splncs04}` is what the template expects.
3. Rebuild, confirm the page count is still 12 or fewer including references (A4 and different margins can move lines), and check the `microtype` and font settings (they were removed here because of a MiKTeX font-expansion error).
4. Re-check the figure sizes: all four figures are designed for 4.8 in (12.2 cm) text width; if the template's text width differs, rescale or re-render.
5. Fill in the author block (`[Author names]`, `[Affiliations]`, `[Emails]`) and the code URL (`Code and data: [URL].` in Section 4).

## What was cut or moved (from the long version in `papers/long_version/sections/`)
| Part | Long version | 12-page version |
|---|---|---|
| Related work | about 1,350 words, three strands, 30+ references | about 500 words; Gong 2025 and Yoeli 2021 kept in a few sentences; 13 references dropped (below) |
| System and threat model | text plus 7 defences in a list | one paragraph for the fleet and defences (all 7 kept), compact Table 1 (S1-S6), Fig. 2 |
| Setup and metrics | about 1,250 words | about 650 words; all definitions kept (whole-run throughput retained, detection window, recovery, safety counters, score components and weights, sensitivity design) |
| Results | Tables 3-11, Figs. 3-7 | Table 2 (per variant), Figs. 3-4 (retained throughput, detection and recovery); baseline, safety/integrity counters, persistent blocking, adaptive vs random and sensitivity as paragraphs with numbers |
| Discussion and limitations | about 1,400 words | about 800 words; **every limitation kept** (simulation only, one task model and layout, timing sensitivity at 16-20 robots and the gridlock fix, near-collision proxy, heuristic attacker, own thresholds and weights, score penalises false stops and undetected attacks, 5 seeds, detection-time caveat, scoped literature search) |
| Conclusion | about 280 words | about 200 words |
| Abstract and conclusion | | contain nothing that is not in the body |

Moved to `supplementary.md` (and to be placed in the repository): baseline table (Table 3), fleet-size table (5), defence-by-variant table (8), safety and integrity table (9), full scoring-sensitivity table (6), full simulation-parameter table with CIs (7), blocking tables (10, 11), and the per-variant table with the never-recovered column (4). **Dropped from the body and moved to the supplement as figures:** score components (`main_score_components.png`, long-version Fig. 7), baseline scaling (`baseline_scaling.png`), and adaptive-minus-random paired differences (`paired_adaptive_vs_random.png`). The paper says that full tables and these figures are in the supplementary material.

References dropped for space (still in `refs.bib`, not cited): Atzmon 2020, Basan 2024, Cadet 2025, Ellis 2022, Elsisi 2023, Hu 2026, Kott 2022, Reithner 2021, Segovia 2020 and 2024, Sun 2026, Tubis 2022, Zhang 2025. The paper cites 20 references. Four candidate references (Cassottana 2023, Cheng 2021, Yeligeti 2025, Ogorelysheva 2026) from the long version are not in `refs.bib`.

## Rules kept
- Every number was copied from `docs/h1/results_summary.md`, `docs/h1/results_tables.md`, `docs/h1/sensitivity_scoring.txt` or `docs/h1/sensitivity_factors.txt`; `numcheck.py` confirms that each of the 173 decimal or multi-digit numbers in `main.tex` appears in those files or in the long-version sections. No new statistic was computed.
- The adaptive-versus-random result is stated as inconclusive: score difference -0.33, CI -8.42 to +7.77, 25 pairs.
- Throughput retained is defined as a whole-run measure (ticks 100-1,500; attack = 150 of 1,400 ticks).
- "In the search we ran" is kept for the research gap. No "significant" or "outperforms" language. Papanikolaou 2024 is cited only as a bibliographic record. Gong 2025 is described from the full text read earlier. Preprints are marked in the reference list (Younesi 2026, Gonzales 2026, Francos 2026, Prorok 2021).
- The humanizer skill was run on the rewritten text; it changed only sentence structure (three long sentences split).

Claim-to-evidence mapping: see `papers/long_version/claims_checklist.md` (the 12-page paper makes a subset of the claims there; each result claim points to a line of `docs/h1/results_summary.md`).

## Figures and tables in `main.tex`
| Item | Content | Source file |
|---|---|---|
| Fig. 1 | System and threat model | `figures/fig1_col.pdf` (4.8 in wide, text 5.2-6.3 pt, printed 1:1; made by `figures/make_fig2_col.py`; the 7.2 in version is `papers/long_version/figures/make_fig2.py`) |
| Fig. 2 | Study region of the map, stations P1-P6 | `figures/paper_map.pdf` (paper-size figure supplied by the parent session) |
| Fig. 3 | Throughput retained per variant, pooled over fleet sizes and seeds (25 runs per variant) | `figures/paper_retained.pdf` (supplied by the parent session; same numbers as Table 2) |
| Fig. 4 | Detection and recovery time per variant, pooled | `figures/paper_detect_recover.pdf` (supplied by the parent session) |
| Table 1 | Scenarios and variants (layer column renamed "Dispatcher" for S5 to avoid a hyphenation) | text (Section 3) |
| Table 2 | Per-variant summary | `docs/h1/results_summary.md`, lines 20-34 |

All other numbers: `docs/h1/results_summary.md` (baseline, fleet size, safety, blocking, adaptive vs random, parameter CIs, defence breakdown), `docs/h1/sensitivity_scoring.txt` (rank correlations). `figures/rerender.py` and `figures/*_col.*` are my earlier column-width versions of the map, retained-throughput and detection figures; they are superseded by the `paper_*` files and are not used by `main.tex`.

The fleet-size effect that the old Fig. 3 showed per fleet size is now only in the text of Section 5 and in `supplementary.md`.

## Compile report
- Page count: **12** (including references).
- Warnings: one `Overfull \hbox` of 0.6 pt in the reference list (not visible); one `amsmath` message about `\vec` from the class (harmless); a few underfull boxes in the abstract and the list of contributions. No undefined citations or references.
- Build: `cd papers/aina2027; latexmk -pdf main.tex`. If `latexmk` reports "nothing to do" after an error, run `latexmk -C` first. If a PDF viewer has `main.pdf` open the build fails with "can't write on file main.pdf"; build with `-outdir=out` instead (done for the last build, then copied to `main.pdf`).

## References the authors must complete
`refs.bib` holds only what `docs/literature/related_work_draft.md`, `docs/literature/reference_check.md` and `docs/literature/systematic_search.md` give. In this round I **removed author initials that I had added earlier without a source**; most entries now list surnames only ("Surname and others" prints as "et al."). Details added from the docs: Gong 2025 (volume 12, issue 20, pp. 42317-42336, DOI 10.1109/JIOT.2025.3593317), Barbierato 2025 (DOI 10.7148/2025-0613), Rodriguez-Garcia (volume 64, issue 5, year 2026, online 5 September 2025), Papanikolaou 2024 (six surnames, 32nd MED, pp. 676-681), arXiv numbers for Szvoren, Younesi and Gonzales.
The authors must complete from publisher records: full author names and initials for all entries except Stern 2019; volume, issue, pages and DOI for Yaacoub 2021, Botta 2023 (pages), Weisman 2025, Cho 2025, Zheng 2026, Segovia 2024 and the other journal items; publisher, place and pages for the conference papers (Li 2021, Ma 2017, Yoeli 2021, Wang 2026, Shepita 2025 and others); arXiv identifiers for Prorok 2021 and Cadet 2025; the exact titles and venues of the preprints (Francos 2026, Sun 2026). Papanikolaou 2024 is cited only as a bibliographic record (content unverified).
**Stern 2019 (owner-supplied BibTeX) must be verified** against the SoCS proceedings, and the authors should confirm that the map `warehouse-10-20-10-2-1` belongs to that benchmark set. Also check Hu 2026 (described from its title) and the item "48 vulnerabilities" of Rodriguez-Garcia 2025 (no longer used in this version).
The literature search should be repeated in IEEE Xplore, Scopus and Google Scholar and the gap statement re-checked before submission; the paper body states only that the search was scoped to one index plus the web.

## Open items for the authors
1. Author block, affiliations, e-mails; decide on blind versus non-blind and on the AI-assistance disclosure once the venue says (the CFP does not).
2. Replace the generic `llncs` class with the official template in `papers/aina2027/template/`; check the page count again.
3. Code and data URL (placeholder in Section 4).
4. EDAS checks: PDF format, page limit, file size, whether a supplementary file may be uploaded or must be hosted in a repository (the paper refers to "the supplementary material").
5. References: `refs.bib` holds many records with only the first authors or surnames (marked "and others"); complete authors, volumes, pages and DOIs from publisher records. Verify Stern 2019 (owner-supplied BibTeX). The earlier checks in `papers/long_version/TODO_results.md` still apply (repeat the literature search in IEEE Xplore, Scopus and Google Scholar; check the wording about Hu 2026 and the count of 48 vulnerabilities in Rodriguez-Garcia 2025, which is no longer used in the 12-page version).
6. Title: the working title is a placeholder.
7. Check the figures in the official template and the A4 build; the PDF figures are vector, so text stays sharp.
