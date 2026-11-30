# eLife version: notes

## Source of the requirements

eLife author guide, read 2026-11-30:
https://elife-rp.msubmit.net/html/elife-rp_author_instructions.html (sections `#types`, `#vor`,
`#policies`, `#dataavailability`, `#fees`, `#faq`). The links `reviewer.elifesciences.org/author-guide`,
`/author-guide/types`, `/author-guide/editorial-process` and `/author-guide/fees` redirect to this page;
https://elifesciences.org/for-authors returned 404. General model: https://elifesciences.org/about/peer-review.

Caveat: most formatting rules (abstract, impact statement, figures, appendix, funding, submission files)
appear under the heading "Versions of Record" (`#vor`). The guide does not say which of them already
apply at the initial submission of a Reviewed Preprint. They are applied here where they cost nothing.

Status: **confirmed** = read verbatim in the guide; **not found** = not stated in the guide.

| Item | Requirement | Status | This version |
|---|---|---|---|
| Section order | "Introduction; Results; Discussion; Materials and Methods (or Methods); Acknowledgements; References" (`#types`); "A Methods or Model section can appear after the Introduction where it makes sense to do so." Position of Abstract and of data, ethics and funding statements in this order: not stated | confirmed / partly not found | Abstract, Introduction, Results, Discussion, Methods, Data and code availability, Ethics, Acknowledgements, Funding, Author contributions, Competing interests, References, Appendices |
| Abstract | "The abstract would normally be 150–200 words." (`#vor`) | confirmed | 200 words (rendered; `wordcount.py`) |
| Main text | "we suggest that authors try not to exceed 5,000 words in the main text, excluding the Materials and methods, References, and Figure legends." "There are no limits on the number of display items." (`#types`) | confirmed | 3289 words (Introduction to Discussion, rendered, without legends, tables, Methods, references) |
| Impact statement | "a single sentence (typically 15-30 words)", third person, not beginning "We show...", "This study..." or "Our work" (`#vor`). Whether it is required at initial submission: not stated | confirmed / required stage not found | draft below |
| eLife Digest | Not at submission: answer "Yes" to the digest query "when submitting the Version of Record" (`#vor`) | confirmed | none |
| Figures | Formats "TIFF, JPG, EPS, AI and PDF" (PDF as vector); no limit on the number of figures or figure supplements; legends must state "any statistical tests applied, with exact sample number, p values of tests" and, for error bars, "clearly indicate the sample size (n), define the error bars"; "Figures with the corresponding legend below each one"; a figure must not extend beyond one page with its legend (`#vor`, `#types`). Title requirement for legends: not found | confirmed / title not found | 5 main figures (vector PDF), legends with a bold title, n and the type of interval or error bar |
| Appendix / supplement | "include the Appendix text at the end of the main article file or upload it separately"; appendices have no separate reference list; "authors are discouraged from uploading large PDFs of data and/or text as supplementary files" (`#vor`) | confirmed | Appendices A--O at the end of the same PDF, sharing the reference list |
| Data availability | "All eLife papers must contain a Data Availability Statement ..."; code must be provided and deposited in a public repository, "authors should license their code using an open source license"; restrictions of reused data are described in the statement; "Data will be made available upon request" is not acceptable (`#dataavailability`, `#policies`). A separate code availability statement: not found | confirmed | "Data and code availability": GitHub repository (MIT License), THINGS-fMRI and NSD with their sources and the NSD data access agreement, no voxel-level data shared |
| Ethics | "describe in the Methods section of their paper the ethical protections applied to their work, specifically stating the name of the institutional review board"; informed consent for human participants (`#policies`). Rule for secondary analyses of public datasets: not found | confirmed / not found | Ethics statement as specified (own section after Data and code availability, see open points) |
| Funding | Grant numbers "where possible", role of the funders; "Please do not include information about direct funding in the acknowledgements" (`#vor`) | confirmed | "This work received no external funding." The NSF sentence in the acknowledgements concerns the collection of NSD, not this work |
| Author contributions | "eLife asks authors to use the Contributor Role Taxonomy (CRediT)" (`#policies`); stage of the request: not stated | confirmed / stage not found | CRediT roles for the single author |
| Competing interests | "a competing interests statement is required for each author", made "via the manuscript submission system" (`#vor`, `#policies`) | confirmed | statement in the manuscript; also to be entered in the form |
| AI tools | "they cannot be listed as or serve as co-authors of a paper, and their use must be clearly described in the Materials and Methods section." (`#policies`) | confirmed | Methods subsection "Use of a large language model" (sentence of the arXiv version) and the same sentence in the acknowledgements |
| Preprint | "eLife only peer reviews submissions that are available as preprints"; "We encourage authors to use bioRxiv or medRxiv but we can support any recognised preprint server that supports versioning." arXiv explicitly: not found | confirmed / arXiv not found | arXiv:2611.15533 (versioned); to be confirmed with the editorial office |
| Submission format | Text "as a DOCX (or DOC or RTF) file, or as a LaTeX file (ideally using our LaTeX template)"; with LaTeX "A clean, compiled PDF should also be provided as a Related Manuscript file"; .bib/.bst/.sty as LaTeX support files; subfigure and subcaption not supported (`#vor`). PDF-only submission: not found | confirmed | LaTeX (`main.tex`, standard `article` class, not the eLife template) + `build/elife_submission.pdf`; no subfigure/subcaption |
| Cover letter, suggested editors/reviewers | General requirement: not found; data exceptions and pre-registration are to be noted in the cover letter | not found | cover letter draft exists (outside the repository) |
| Fee | "$3,750, charged at the point that a preprint is sent for peer review" (submissions from 1 July 2026); "Authors who cannot afford the fee can request a full waiver", case by case with "a brief justification"; when to request: not stated (`#fees`) | confirmed / timing not found | waiver to be requested in the submission |

## Impact statement (draft)

The reported advantage of untrained over trained networks as models of V1 arises in correlation-distance
similarity analysis when a response profile common to all trials remains in voxel patterns.

(29 words, third person.)

## Changes relative to `paper_tmlr/`

- Not anonymised: author block with affiliation, e-mail and an ORCID placeholder; acknowledgements as in
  `paper/` (thanks, NSF sentence, AI sentence in the singular); references to the supplementary material
  replaced by the code repository; first-person wording of the anonymised version kept; the earlier
  preprints are cited in the third person throughout (as in `paper_tmlr/`), and the moment ratio is
  attributed to this work's own Appendix B.2 (as in `paper_tmlr/`).
- Order: Methods after the Discussion; the Conclusion became the closing paragraph of the Discussion; one
  sentence at the start of the Results points to the definitions in Methods.
- Abstract rewritten to 200 words (TMLR abstract: 298 words in the source).
- Figure legends: bold title, n and interval or error-bar type; appendix figures and tables are numbered
  A1, A2, ...
- Back matter: Data and code availability, Ethics, Funding, Author contributions, Competing interests;
  Methods subsection on the use of a large language model (eLife policy).
- Bibliography style `plainnat` (author--year); line numbers.

## Build

From `paper_elife/`: `pdflatex main`, `bibtex main`, `pdflatex main` (twice); copy `main.pdf` to
`build/elife_submission.pdf`. Word count: `python paper_elife/wordcount.py` (after a full build).
`build/` and `wordcount/` are not tracked.

## Open points

- ORCID: placeholder "[to be added]" in the author block.
- eLife LaTeX template not used ("ideally"); the standard `article` class with line numbers is used.
- Ethics: the guide asks for the ethical protections in the Methods section; this version has a separate
  Ethics section after Data and code availability, as instructed. Can be moved into Methods if the
  editorial office asks.
- The AI sentence appears twice (Methods subsection, required by the eLife policy, and acknowledgements).
- arXiv as preprint server and the timing of the fee-waiver request are not stated in the guide.
- The CIFAR-10 checkpoints are referred to as "the checkpoints of Leutenegger (2026a)"; their public
  location is not given in the Data and code availability statement.
- Whether the impact statement, CRediT roles and the figure-supplement naming ("Figure 1—figure
  supplement 1", appendix figures) are needed at initial submission or only for the Version of Record is
  not stated.
