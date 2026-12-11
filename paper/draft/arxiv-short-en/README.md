# MTEval — arXiv short paper (English)

English version of the Vietnamese paper in [`../arxiv-short`](../arxiv-short). Same template (IEEEtran conference), same structure and the same file names.

## Rules

- **The Vietnamese paper is the source of truth.** Change numbers, claims and citations there first, then mirror the change in the file with the same path here.
- Numbers use a decimal point and a thousands comma (`0.16`, `52,092`); the Vietnamese paper uses the opposite.
- `references.bib` and the figure PDFs that have no text to translate (`fig3-rq2-trend.pdf`) are read from `../arxiv-short`; they are not copied here. For an arXiv upload, copy them next to `main.tex` and change the two paths in `main.tex` (`\graphicspath`, `\bibliography`).
- `tables/tv2-numbers.tex` is generated from the Vietnamese file; do not edit it by hand:
  `sed -E '/^\\newcommand/ s/([0-9]),([0-9])/\1.\2/g' ../arxiv-short/tables/tv2-numbers.tex`
- `figures/fig1-overview.pdf` is built from `figures/fig1-overview-src.tex` (standalone TikZ).
- Use the glossary of `../arxiv-short/README.md` with these English terms: test pair, test suite, source / follow-up input, side, measure, adequacy criterion, differential coverage, MR-aware, data package, ground truth, valid pair, MR combination, pooled.

## Build

```bash
latexmk -pdf main.tex        # pdfLaTeX + BibTeX, as on arXiv
tectonic -X compile main.tex # also works
```

CI (`.github/workflows/paper.yml`, job `build-en`) builds `main.pdf` and uploads it as the artifact `paper-pdf-en`.
