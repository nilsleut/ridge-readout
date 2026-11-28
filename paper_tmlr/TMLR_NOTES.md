# TMLR version: notes

## Style file

Official TMLR style: https://github.com/JmlrOrg/tmlr-style-file (cloned 2026-11-28, last commit
`7bf90ef`, 2023-06-30). `tmlr.sty`, `tmlr.bst` and `fancyhdr.sty` are copied unchanged into this
folder.

The repository README contains only the line "LaTeX style file for Transactions on Machine Learning
Research". The options are documented in the template `main.tex` of that repository and in
`tmlr.sty`:

- **Anonymised submission (used here):** `\usepackage{tmlr}` without options. `tmlr.sty` then
  prints "Anonymous authors / Paper under double-blind review" instead of the author block and the
  header "Under review as submission to TMLR". Template comment: "Authors must not appear in the
  submitted version. They should be hidden as long as the tmlr package is used without the
  [accepted] or [preprint] options."
- **Camera-ready:** `\usepackage[accepted]{tmlr}` ("If accepted, instead use the following line for
  the camera-ready submission"); requires `\month`, `\year` and `\openreview` (link to the OpenReview
  forum), printed in the header and below the authors.
- **Preprint:** `\usepackage[preprint]{tmlr}` ("To de-anonymize and remove mentions to TMLR (for
  example for posting to preprint servers)").

Requirements stated in the template and on the TMLR pages (author guide, submission page, editorial
policies, read 2026-11-28):

- PDF made with the TMLR LaTeX style and template (mandatory; changes to layout or fonts may lead to
  rejection without review); double-blind, anonymised.
- Abstract: one paragraph, heading centred.
- Citations with natbib (`\citet`, `\citep`); references with `tmlr.bst`.
- Acknowledgments: unnumbered third-level heading at the end; the template says "Only add this
  information once your submission is accepted and deanonymized." Following the instruction for this
  version, the submission keeps two sentences that reveal no identity: the NSD funding sentence and
  the sentence on AI assistance (verbatim). Both should be checked against this template rule before
  upload.
- Broader Impact Statement: optional; required only if the work carries a significant risk of harm.
- Author Contributions: optional, only after acceptance.
- Appendix after the references is allowed; no page limit, but unusually long papers (not counting
  appendices) may delay reviewing.
- Supplementary material: up to 100 MB, PDF or ZIP, anonymised.

## Restore at camera-ready

- Author block (name, affiliation, e-mail) with `\usepackage[accepted]{tmlr}`, `\month`, `\year`,
  `\openreview`.
- Acknowledgment on AI assistance: restore the original sentence of the arXiv version (singular, "The author defined the
  research question, decided which analyses to run and which claims to make, checked the results with reproduction tests
  and gates, and takes full responsibility for the content, including any errors."); the submission uses a plural,
  anonymised version ("... were the responsibility of the human authors, who take full responsibility ...").
- Acknowledgment: "We thank Kartik Pradeepan for detailed feedback on a draft of this manuscript, in
  particular on the distinction between sensitivity and validity and on the recommendations for
  benchmarking platforms." (restore at camera-ready)
- First-person references to the earlier preprints (the anonymised version cites them in the third
  person), the link to the public code repository, and the citation of the arXiv version of this work.
- Data availability: replace "Code is provided as anonymised supplementary material and will be
  released upon acceptance." by the repository link.

## Structure and changes relative to the arXiv version 2 (`paper/`, commit b0e1340)

Main text, in this order: Introduction (contributions as a list; Fig. 1 = FIG-CONV), compact Methods
(data, models, RSA and ridge, voxel normalisation conventions, amplitude and two-sided partial,
inference, prediction protocol), Results (3.1 pre-specified ridge in THINGS and NSD; 3.2 THINGS
multiverse; 3.3 NSD replication; 3.4 the normalisation convention with Table 1, NB1--NB3, G1--G3,
D1--D3, why ridge is unaffected, open points), Discussion (strength of the evidence, what the V1
advantage measured, methods literature, recommendations, limitations in full), Conclusion. Figures in
the main text: conv (Fig. 1), prereg_ladder, multiverse_v1, multi, amp (5).

All numbers are the macros of `paper/numbers.tex` (copied as `numbers.tex`); no new analysis and no
new number. Anonymisation: no author block, no e-mail, no place; the earlier preprints (Leutenegger,
2026a, b) are cited in the third person; "version 1" of this work is called "the initial analyses";
the arXiv version of this work is not cited or linked; statements about this work's own analyses (moment ratio, convention of
the initial analyses, paper-cell advantage in THINGS) point to its own sections, not to the earlier preprint; "own CNN" is
written "CIFAR CNN"; repository references point to the
supplementary material; PDF metadata (author, title, creator, producer, pdfTeX banner) are empty.

### Moved to appendix

| Part (arXiv v2) | New position |
|---|---|
| Detailed methods: THINGS data, models, RSA convention, analysis multiverse, ridge readout, mean-profile components (v2 Sections 2.1--2.6) | Appendix A |
| Analysis plan, amendments and inference (v2 Section 2.7) | Appendix A |
| NSD methods in detail (v2 Section 2.8) | Appendix A |
| Follow-up analyses and their ordering (v2 Section 2.11) | Appendix A |
| Sign flip between RSA and ridge, primary analysis in detail (v2 Section 3.1, Fig. sign_flip) | Appendix B.1 |
| Channel standardization (v2 Section 3.2) | Appendix B.2 |
| THINGS multiverse in detail, ImageNet generalisation (v2 Section 3.3, Fig. multiverse_loc) | Appendix B.3 (short version in Section 3.2) |
| Mean-profile alignment (v2 Section 3.4, Fig. gain) | Appendix B.4 |
| Mean-profile ablation (v2 Section 3.5) | Appendix B.5 |
| Norm and angular components, SEP (v2 Section 3.6, Fig. separation) | Appendix B.6 |
| Banded ridge, repeated test images and noise curve (v2 Section 3.7) | Appendix C.1 |
| NSD norm and angular components, Q1--Q4 (v2 Section 4.4) | Appendix D.1 |
| NSD ImageNet models (I1, I2), resolution, noise ceiling (v2 Section 4.5; one sentence on the ceiling stays in Section 3.3) | Appendix D.2 |
| FIG-NSD (per-subject NSD figure) | Appendix D |
| Candidate explanations of steps 44--47b (v2 Section 5.1 first paragraph; one summarising sentence stays in Section 3.4.1) | Appendix E.1 |
| Side finding on presentation order (v2 Section 5.6) | Appendix E.2 |
| Ridge and RSA address different questions; sensitivity is not invalidity (v2 Discussion) | merged into the methods-literature paragraph of the Discussion |
| The norm hypothesis; evaluation resolution; consequences for earlier work (v2 Discussion) | condensed into one sentence each in the Discussion or moved to Appendices B and D |
| Chronology of the follow-up analyses (table) | Appendix G |
| All detail tables (v2 Appendices) | Appendices C--F, H--O (unchanged content) |

## Build

`pdflatex main`, `bibtex main`, `pdflatex main` (twice) in this folder; the copy for upload is
`build/tmlr_submission.pdf`. The supplementary material `build/supplement.zip` is built by
`python paper_tmlr/make_supplement.py` from the tracked files of the repository with the replacements
listed in that script, then checked by the identity search. `build/` is not tracked.

## Open points

- The style repository's README does not document the options; they are taken from its template and
  `tmlr.sty` (consistent with each other).
- The acknowledgments of the submission keep the NSD and AI sentences although the template says to add
  acknowledgments only after acceptance (see above).
- The AI sentence of the submission is the anonymised plural version (step 49b); the singular original is to be
  restored at camera-ready (see above).
- Only two earlier preprints are cited (Leutenegger, 2026a, b); the instruction mentioned four.
- The figure `separation.pdf` (Appendix B.6) is regenerated for this version by `paper_tmlr/make_figure_separation_tmlr.py` (same data and code path as `scripts/make_figures.py`, label "CIFAR CNN" instead of "own CNN"); `paper/figures/separation.pdf` is unchanged.
