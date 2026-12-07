# Imaging Neuroscience version: notes

## Source of the requirements

- Guide for Authors: https://direct.mit.edu/imag/pages/guide_for_authors
- MIT Press Open Access page: https://direct.mit.edu/journals/pages/open-access

Both pages block automated retrieval (HTTP 403, checked 2026-12-07). Their text was copied from a browser and
supplied on 2026-12-07; the quotes below are taken verbatim from that text. No LaTeX style file for Imaging
Neuroscience could be located (the Overleaf gallery of official MIT Press templates shows only the Network
Neuroscience template without JavaScript).

| Item | Verbatim requirement | This version |
|---|---|---|
| Article types | "Research, Review, Registered Report, Data Resource, Software Toolbox, Technical Note, Comment, Perspective". Technical Note: "a brief paper that communicates a focused, self-contained contribution of clear value to the field. ... The format would generally be similar to a full article, but some sections (e.g., Results) may be omitted where appropriate." Scope: "research that significantly contributes to the understanding of brain function, structure, and behavior through the application of neuroimaging, as well as major advances in brain imaging methods." | **Research article.** The paper has full Methods, Results and Discussion, two datasets and 6 figures; a Technical Note is described as "brief". |
| Word, abstract, figure, reference limits | No word, figure or reference limit is stated for Research articles. Abstract: "Abstract (a single paragraph)". Appendices: "should be limited to a maximum of two pages in the final typeset paper PDF; this limit typically corresponds to around 1500 words ... For larger amounts of additional material, please put this in Supplemental Material". Only short types: "Comment and Perspective articles are normally short, and the APC for these article types will be waived if the total word count is under 3,000 and there are no more than 2 figures and tables." | Abstract one paragraph (211 words); main text 4952 words (`wordcount.py`); Appendix A one table; all former appendices are Supplementary Material (S1--S15) |
| Organisation | "Title, Authors, Affiliations, Corresponding author information, Abstract (a single paragraph), Keywords / Introduction / Methods / Results / Discussion and/or Conclusions / Ending sections: Declaration of the use of AI ... Data and Code Availability (mandatory unless there is no data or code used) / Author Contributions (mandatory) / Funding (optional) / Declaration of Competing Interests (mandatory) / Acknowledgements (optional) / Supplementary Material ... / References (formatted in APA style)". "Number all sections and subsections except the Abstract, starting with "1 Introduction"." "Make sure that there is a clear ethics statement ... in an appropriate place (e.g., near the start of Methods)." Keywords: "Prepare a list of up to 6 keywords/phrases." | 1 Introduction, 2 Methods (2.2 Ethics), 3 Results, 4 Discussion (4.1 Conclusions); end sections numbered 5-10 in the stated order, 11 Supplementary Material (pointer to S1-S15 in this PDF), 12 References; 6 keywords; references author--year (`apalike`) |
| File format, first submission | "On first submission, articles can use any formatting the author chooses and should be submitted as a single PDF file. Please be sure to integrate all figures and tables into the body of the main text. Include page numbers and ideally line numbering." "Where possible please also include all supplementary material in the same main PDF. If creating the first submission PDF with LaTeX, please use our style file." Revision: "Files must be provided in Word or LaTeX." | single PDF with figures and tables inline, page and line numbers, supplementary material in the same PDF; standard `article` class (style file not available, see open points) |
| Preprints | "Publication of preprints on servers such as arXiv and bioRxiv is acceptable and encouraged." | arXiv:2611.15533 |
| Data and code | "all papers must include a statement on Data and Code Availability. "Available upon request" is not acceptable without further detailed explanation, which might include: The need for a formal data sharing agreement ..." "If data was obtained from another source (e.g., public repository), the source and process of obtaining the data should be described." "If you plan to publish data sets or tools, please cite these materials in the text of your article and include entries for them in your references list." | Data and Code Availability with the repository (MIT License), THINGS-fMRI and NSD (sources and access conditions), no voxel-level data shared, Zenodo DOI 10.5281/zenodo.24726091; repository and checkpoints cited in the references |
| AI | "please include a standalone end-matter section "Declaration of the use of AI"" covering the role of AI in the research, "the exact AI tools and version numbers used", and for writing "one more more sentences from this list" (e.g. "We used AI to generate parts of the paper's text, and verified its accuracy."). "Any use of AI tools in generating the text must be clearly explained within the text and in the submission cover letter." "All citations suggested by AI must be verified by a human." "AI tools cannot be listed as authors." | Section "Declaration of the use of AI" with the AI sentence of `paper/` (verbatim), tools, the writing sentence from the list and the role in figures; model versions are the placeholder "<HIER MODELLVERSIONEN EINSETZEN>"; cover letter has one paragraph on AI use |
| APC and waiver | "This gold OA journal charges an APC (Article Processing Charge) of $1,400 per article which will be billed upon acceptance of the manuscript. The APC fee is waived if the last author's main institution is in an LMIC, here defined as the country having an expenditure on R&D per capita of under $125". Open Access page: "Imaging Neuroscience charges an initial article processing charge of $1,400 with waivers for low and middle income countries". | No waiver criterion applies (no institution; Switzerland is not on the list). No case-by-case waiver is mentioned for Imaging Neuroscience (unlike Network Neuroscience and Neurobiology of Language on the same page). How to request a waiver is not described. |
| Cover letter | "On first submission, please include a brief cover letter that should comment on your article's significance and fit with the journal. Imagine as recipient an editor who is not exactly from your own field of expertise." | `build/cover_letter.tex` / `.pdf` (1 page) |
| Reviewer suggestions | "Prepare a list of at least 5 potential reviewers ... Requesting conflicted reviewers is likely to mean that your submission is rejected without review or the possibility of resubmission." | to be entered in the submission form |
| Review model | "Manuscripts are reviewed in single-blind fashion, with authors' names and affiliations known to the reviewers". | not anonymised |
| Licence | "Be sure all authors agree that your article will be published under a Creative Commons Attribution (CC BY) license". | -- |
| Submission | "Submit at https://www.editorialmanager.com/imag/" | -- |

## Changes relative to `paper_elife/`

- Order Introduction, Methods, Results, Discussion; Conclusions as Section 4.1; ethics statement is Section 2.2.
- Introduction rewritten around the question "which analysis decision determines the ranking of models in RSA,
  and how should it be reported", ending with a paragraph "Summary of evidence" (four points with section and
  figure references).
- New Figure 1 "Key evidence" (`make_key_evidence.py`; sources in `figures/key_evidence_sources.txt`).
- Discussion: opening paragraph on the decisive analysis choice; the recommendations are a numbered reporting
  checklist (8 items).
- Internal step names removed from the main text; analyses named descriptively, with Appendix A
  (`make_identifiers.py`) mapping names and prediction identifiers to amendment files and commits. The
  interpretation rule of the session-mean decomposition is paraphrased in the main text; its literal wording
  stays in Supplementary Section S5 and the ledger. The literal outcomes "no statement of the rule applies" and
  "not identified" are no longer quoted in the main text.
- All former appendices (A--O of the eLife version) are Supplementary Material S1--S15 in the same PDF.
- End sections: Declaration of the use of AI, Data and Code Availability, Author Contributions, Funding,
  Declaration of Competing Interests, Acknowledgements; references with `apalike`.
- Abstract reframed (same facts, macros), single paragraph.
- Revision (step 52b): end sections numbered; Figure 1 drawn at the text width (160 mm, 2x2 panels, all text 8.5 pt at print size); internal prediction identifiers removed from the main text, figure legends and the evidence table (described in words, with a reference to Appendix A); they remain in Appendix A and the Supplementary Material.

## Build

From `paper_imagneuro/`: `pdflatex main`, `bibtex main`, `pdflatex main` (twice); copy `main.pdf` to
`build/imagneuro_submission.pdf`. Figure: `python paper_imagneuro/make_key_evidence.py`; Appendix A table:
`python paper_imagneuro/make_identifiers.py`; word count: `python paper_imagneuro/wordcount.py`.
`build/` and `wordcount/` are not tracked.

## Open points

- AI model versions: placeholder "<HIER MODELLVERSIONEN EINSETZEN>" in the Declaration of the use of AI.
- Citations: the guide requires that "All citations suggested by AI must be verified by a human"; the
  references were checked automatically against Crossref, not yet by the author.
- Style file: not available; the first submission accepts "any formatting", but the guide asks LaTeX users to
  use the journal's style file. Needed at the latest for the revision.
- APC: $1,400 on acceptance; no waiver available under the stated criteria.
- At least 5 suggested reviewers and up to 6 keywords to be entered in Editorial Manager.
