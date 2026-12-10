# Journal of Neuroscience Methods version: notes

## Source of the requirements

- Guide for Authors: https://www.sciencedirect.com/journal/journal-of-neuroscience-methods/publish/guide-for-authors
- Publishing options: https://www.sciencedirect.com/journal/journal-of-neuroscience-methods/publish/open-access-options
- Elsevier GenAI policies for journals: https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals
- Elsevier article sharing policy: https://www.elsevier.com/about/policies-and-standards/sharing

All pages return HTTP 403 to automated retrieval (checked 2026-12-08). Their text was copied from a browser and
supplied on 2026-12-09; the quotes below are verbatim from that text.

| Item | Verbatim requirement | This version |
|---|---|---|
| Scope | "publishes papers that describe new methods that are specifically for neuroscience research ... Major methodological improvements or important refinements of established neuroscience methods are also considered". "Manuscripts based exclusively on the reanalysis of publicly available datasets will only be considered if they provide significant methodological innovation, rigorous benchmarking or comparison of methods, or novel insights of clear relevance to experimental neuroscience methodology." | Framed as a comparison of analysis conventions (voxel normalisation, model-unit centring, distance, RSA against ridge readout) with a reporting checklist; no new method is claimed. The reanalysis clause is the main editorial risk. |
| Article types | "a) Research Articles are considered for publication provided that they describe new methods or significant developments of recognized methods." "b) Short Communications ... should contain a maximum of 3,000 words (including figure legends but not references), with no more than 1 figure and 1 table or 2 of either, and no more than 20 references." No article type "Comparison with existing methods" exists in the guide. | **Research Article** (Short Communication excluded by length, figures and references). |
| Structure | "As a rule, Full Length Reports and Review Articles should be divided into sections headed by a caption (Abstract, Introduction, Materials and Methods, Results, Discussion, Acknowledgements, References, Tables, Figures and Legends)." "Divide your manuscript into clearly defined and numbered sections. Number subsections 1.1 (then 1.1.1, 1.1.2, ...)". "Do not include the article abstract within section numbering." The guide does not require sections "New method" or "Comparison with existing methods" and no structured abstract. | 1 Introduction, 2 Materials and methods, 3 Results, 4 Discussion (4.1 Conclusions); back matter unnumbered (elsarticle convention); Appendix A |
| Abstract | "a concise and factual abstract that does not exceed 250 words." "Avoid references." "Avoid non-standard or uncommon abbreviations. If any are essential to include, ensure they are defined within your abstract at first mention." | structured abstract (Background, New method, Results, Comparison with existing methods, Conclusions), requested by the editorial office in the technical check of 2026-12-10 ("Please provide same abstract in all instance"), although the guide does not mention it, 240 words (`wordcount.py`), no references, abbreviations defined |
| Keywords | "1 to 7 keywords ... Avoid keywords consisting of multiple words (using "and" or "of")." | 7 keywords, none with "and"/"of" |
| Highlights | "You are required to provide article highlights at submission." "Submit highlights as a separate editable file ... with the word "highlights" included in the file name." "3 to 5 bullet points, each a maximum of 85 characters, including spaces." | `highlights.txt` (editable) and `build/highlights.pdf`; 5 bullets, 71--79 characters |
| Graphical abstract | "You are encouraged to provide a graphical abstract at submission." | optional; not provided |
| File format | "Submit files with .doc/.docx extensions for Word and .tex for LaTeX files. A PDF is not an acceptable source file." "We encourage you use our LaTeX template ... All relevant editable source files need to be provided at submission, along with a pdf version of your manuscript". No "Your Paper Your Way" passage in the supplied text. | elsarticle class (`preprint,12pt,authoryear`); upload .tex sources, `refs.bib`/`main.bbl`, `numbers.tex`, `drafts/`, figures, plus `build/jnm_manuscript.pdf` |
| Figures | "Figures, images, diagrams, and other graphical media (artwork) must be supplied as separate files along with the manuscript". Vector drawings: "EPS, PDF ... Embed the font". "If you submit usable color figures ... we will ensure that they appear in color online." | figures embedded in the PDF and also as `build/figures/Figure_1.pdf` ... `Figure_6.pdf` (fonts embedded) |
| Supplementary material | "Submit all supplementary material at the same time as your manuscript." "all supplementary material provided will appear online exactly as received. These files will not be checked, formatted, or typeset". "Cite all supplementary files in the manuscript text." | separate file `supplement.tex` / `build/jnm_supplement.pdf` (S1--S15); cross-references via `xr-hyper` |
| Appendices | "Identify individual appendices within your article using the format: A, B, etc." "... Table A.1; Fig. A.1, etc." | Appendix A, Table A.1 |
| References | "This journal does not set strict requirements on reference formatting at submission." Author--year citations ("Kramer et al. (2023)"); "Add [dataset] immediately before your reference" for data references; preprints marked as such with DOI. | `elsarticle-harv` (author--year) |
| Preprints | "Authors may share preprints in line with Elsevier's article sharing policy. Sharing preprints, such as on a preprint server, will not count as prior publication." Sharing policy: "Authors can share their preprint anywhere at any time". | arXiv:2611.15533 |
| Research data | "For this journal, Option C instructions from our research data guidelines apply. This means that you are required to: Deposit your research data in a relevant data repository. Provide a link to the dataset during the submission process. If sharing your research data isn't possible, make a statement explaining why during the submission process. The statement will appear in your published article." | section "Data availability": repository, Zenodo DOI 10.5281/zenodo.24726091, THINGS and NSD sources, reason why voxel-level NSD data are not shared |
| Generative AI | "The use of AI tools in the manuscript preparation process must be declared by adding a statement at the end of the manuscript when the paper is first submitted. The statement will appear in the published work and should be placed in a new section before the reference list." Title: "Declaration of generative AI and AI-assisted technologies in the manuscript preparation process." Statement: "During the preparation of this work the author(s) used [NAME OF TOOL/SERVICE] to [REASON]. After using this tool/service, the author(s) reviewed and edited the content as needed and take(s) full responsibility for the content of the published article." GenAI policy: "Where the use of AI tools forms part of the research design or research methods, the use of the tools must also be described in a reproducible manner in the Methods section ... This should include the name of the model or tool, the version used, and the developer or manufacturer". Data visualisations: "AI tools may be used to support the creation of data visualizations only when the visual output is directly derived from underlying data ... authors should disclose the name of the model or tool, the version used, and the developer or manufacturer, in the Methods section." "authors must not list or cite AI tools as an author". | Declaration section before Acknowledgements and References: role statement (author's wording of 2026-12-09, replacing the AI sentence of `paper/` in this version) plus the Elsevier statement; Section 2.9 "Use of AI tools" in Methods (same role statement, tool, developer, model versions, figure code); cover letter: same statement in first person |
| Funding | "If no funding has been provided for the research, please include the following sentence: This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors." | that sentence (the journal's prescribed wording replaces "This work received no external funding.") |
| CRediT | "Corresponding authors are required to acknowledge co-author contributions using CRediT". | CRediT authorship contribution statement |
| Competing interests | "The declarations tool should always be completed." "Authors with no competing interests to declare should select the option "I have nothing to declare."" The tool produces a Word document to upload. | section "Declaration of competing interest"; declarations tool to be completed at submission |
| Acknowledgements | "Acknowledgments should be placed in a separate section that appears directly before the reference list." | directly before References |
| Ethics | "All studies involving human participants require a statement that details any ethical approval(s) ... If ethical approval is not required ... the statement must explain why the study is exempt". | Section 2.2 Ethics (secondary analysis of public de-identified datasets) |
| Title page | "Affiliations ... Ensure that you provide the full name and postal address of each affiliation, including the country name." "The email address of the corresponding author must be included on the title page". | "Independent researcher, 6300 Zug, Switzerland" (no street); e-mail; ORCID as footnote |
| Peer review | "This journal follows a single anonymized review process." | not anonymised |
| Suggested reviewers | not mentioned in the supplied text | -- |
| Fees | Publishing options: "Journal of Neuroscience Methods offers authors two choices to publish their research: Open access ... Subscription". Subscription: "No open access publication fee." Open access: "The Article Publishing Charge for this journal is: ... All articles USD 3680". Colour: "If you submit usable color figures with your accepted article, we will ensure that they appear in color online." No page charges are mentioned. Subscription self-archiving: "This journal has an embargo period of 18 months for self-archiving." | **Subscription option (no fee).** |

## Changes relative to `paper_imagneuro/` (commit 1189bf8)

- Elsevier `elsarticle` template; frontmatter with affiliation, corresponding author, ORCID footnote, keywords.
- Section 2 renamed "Materials and methods"; new Section 2.9 "Use of AI tools".
- Abstract: one sentence names the compared choices (voxel normalisation, model-unit centring, distance
  measure, voxel-wise ridge readout); same facts and macros.
- Back matter in Elsevier order: Data availability, CRediT, Funding, Declaration of competing interest,
  Declaration of generative AI ..., Acknowledgements, Supplementary material (pointer), References, Appendix A.
- Supplementary Material S1--S15 moved to a separate document `supplement.tex` with its own references;
  `xr-hyper` resolves references in both directions (build `supplement` and `main` alternately).
- Highlights (`highlights.txt`, `build/highlights.pdf`); cover letter `build/cover_letter.tex/.pdf`.

## Build

From `paper_jnm/`: `pdflatex supplement`, `pdflatex main`, `bibtex supplement`, `bibtex main`, then
`pdflatex supplement` and `pdflatex main` alternately until no reference changes (three rounds). Copy
`main.pdf` to `build/jnm_manuscript.pdf` and `supplement.pdf` to `build/jnm_supplement.pdf`; figures for upload
in `build/figures/Figure_<n>.pdf` (order of appearance). Figure 1: `python paper_jnm/make_key_evidence.py`;
Appendix A: `python paper_jnm/make_identifiers.py`; word count: `python paper_jnm/wordcount.py`.
Upload package: `python paper_jnm/make_source_zip.py` writes `build/jnm_source.zip` (sources of manuscript and
supplement, `drafts/`, `numbers.tex`, `refs.bib`, both `.bbl`, figures, `elsarticle.cls`, `elsarticle-harv.bst`,
README with the build order); tested in an empty folder on 2026-12-09: 18 and 30 pages, 0 errors.
`build/` and `wordcount/` are not tracked.

## Open points

- AI model versions (Section 2.9 and declaration): Claude Opus 5.5, Claude Sonnet 5.5 and Claude Haiku 5.5,
  accessed October--December 2026, as recorded in the local Claude Code transcripts of this repository
  (claude-opus-5-5 2026-10-03 to 2026-12-09, claude-sonnet-5-5 2026-10-15 to 2026-10-16, claude-haiku-5-5
  for subtasks 2026-11-22 to 2026-12-08). Work before the import of 2026-10-03 is not covered by these
  transcripts.
- Citations: the GenAI policy requires checking all sources ("AI-generated references can be incorrect or
  fabricated"); references were checked automatically against Crossref, not yet by the author.
- Scope: reanalysis of public datasets is considered only with "rigorous benchmarking or comparison of
  methods"; the cover letter argues this explicitly.
- Postal address of the affiliation: postcode, city and country given, no street.
- Declarations tool (competing interests) to be completed in the submission system.
- Figures are multi-panel; the guide discourages "Multiple images or graphs combined into one file" except for
  images "intended to be compared to each other".
- Subscription model: the published article may not be posted publicly; accepted manuscript after 18 months.
