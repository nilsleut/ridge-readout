# Supplementary material (anonymised)

Code, configurations, analysis plan, amendments, step reports and aggregated results for the
submission "Whether untrained networks beat trained ones at V1 depends on a normalisation
convention: evidence from two fMRI datasets". Names, e-mail addresses, account names, repository
names and local paths have been replaced by placeholders for double-blind review. The public
repository, with the full commit history (and thus the commit timestamps of every amendment), will be
released upon acceptance; commit hashes quoted in the amendments and reports refer to that history.

## Structure

    PREREGISTRATION.md, config.yaml, config.lock   frozen plan of the pre-specified ridge analysis
    config_step*.yaml                              configuration of each follow-up step
    amendments/          predictions, decision rules and interpretation rules of every step,
                         committed before the step's scripts were run
    reports/             step reports (gates, tests, results, open points)
    results/             aggregated results (CSV; derived scores only, no data and no voxel- or
                         RDM-level values); download and processing logs are not included
    src/ridge/           dual ridge, cross-validation folds, grid pooling, config hash, paths
    src/vendor/          model loader and helpers of the earlier work
    scripts/             analysis steps; export_macros.py and tables_v2.py (every number of the
                         paper), make_figures.py and make_figures_v2.py (figures)
    tests/               test suites run before the analyses
    PREDICTIONS_LEDGER.csv   one row per pre-specified prediction and interpretation rule
                             (wording, amendment commit, result, source CSV); also in paper/
    paper/drafts/app_failed.tex   table of failed predictions (checked by export_macros.py)

## Reproducing

Python 3.11 with the pinned `requirements.txt`:

    pip install -r requirements.txt
    python -c "import sys; sys.path.insert(0,'src/ridge'); from config_hash import config_hash; print(config_hash())"
    # prints the hash of the frozen configuration, 206fa875cca5

- **Tests without external data:** `python tests/test_phase2_controls.py` (97 checks).
  The other suites need the external data below and stop with a message naming the missing
  environment variable (`src/ridge/paths.py`).
- **Numbers of the paper:** `python scripts/export_macros.py` regenerates `paper/numbers.tex`
  and `paper/numbers_map.csv` (macro, source CSV, filter, column, rounding) from `results/` and
  `paper/PREDICTIONS_LEDGER.csv`, and writes the generated tables to `paper/drafts/v2tab/`. One macro (the
  leave-one-subject-out bound) reads its value from an earlier code base that will be public after acceptance
  (`CROSSRUN_REPO`); the value itself is stored in `results/`, so the number in the paper can be checked
  without that code base.
- **Figures:** `python scripts/make_figures.py` and `python scripts/make_figures_v2.py` read only
  the aggregated CSVs in `results/`.
- **Predictions ledger:** `python scripts/build_ledger.py` rebuilds `paper/PREDICTIONS_LEDGER.csv`
  from `results/`; it needs the git history (the commit of each amendment), which becomes public after
  acceptance. The ledger itself is included as a CSV (`PREDICTIONS_LEDGER.csv`).
- **Full analyses** need the external data. Paths are set by environment variables (see
  `.env.example`; e.g. `THINGS_FMRI_DIR`, `THINGS_IMAGES_DIR`, `RIDGE_DATA_DIR`, `CKPT_V12_DIR`,
  `NSD_DIR`); each analysis step is a script in `scripts/` named after its step
  (e.g. `scripts/step48_conventions.py`), with its amendment in `amendments/` and its report in
  `reports/`.

## External data (not included)

- **THINGS-fMRI** (Hebart et al., 2023): single-trial responses and voxel and stimulus metadata
  of subjects 1--3, and the THINGS images, from the THINGS initiative
  (https://things-initiative.org), under the terms of that release.
- **Natural Scenes Dataset** (Allen et al., 2022): single-trial betas
  (`betas_fithrf_GLMdenoise_RR`, 1.8 mm), ROIs and stimulus information of subjects 1--8, available
  after signing the NSD data access agreement (https://naturalscenesdataset.org). NSD data and all
  voxel- or RDM-level derivatives were kept outside the repository.
- **Network checkpoints:** the CIFAR-10 networks of the earlier work cited in the paper; the
  ImageNet models are the torchvision weights.
