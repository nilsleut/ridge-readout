"""
make_zenodo.py
==============
Builds the Zenodo deposit of the 30 CIFAR-10 checkpoints (6 conditions x 5 seeds) used in the study:

  paper_elife/zenodo/cifar_checkpoints/   the 30 .pt files copied from CKPT_V12_DIR, README.md, SHA256SUMS.txt
  paper_elife/zenodo/cifar_checkpoints.zip

and checks bytes: the SHA-256 of every file in the zip equals SHA256SUMS.txt and the SHA-256 of the file in
CKPT_V12_DIR, the directory the pipeline reads (src/vendor/v12_lift.py, load_v12_model). The functional gate
(loading and feature re-extraction) is verify_zenodo.py. paper_elife/zenodo/ is not tracked.

Run from the repository root: python paper_elife/make_zenodo.py
"""
import hashlib
import shutil
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "src" / "ridge"))
import paths                                                         # noqa: E402

RULES = {"random_weights": "Random Weights (untrained, BatchNorm running statistics at initialisation)",
         "random_weights_(bn-calibrated)": "Random Weights, BN-calibrated (untrained weights, BatchNorm running "
                                           "statistics estimated from 50 forward batches of CIFAR-10)",
         "backprop": "Backprop", "feedback_alignment": "Feedback Alignment",
         "predictive_coding": "Predictive Coding", "stdp": "STDP"}
SEEDS = [42, 123, 456, 789, 1337]
Z = REPO / "paper_elife" / "zenodo"
D = Z / "cifar_checkpoints"
ZIP = Z / "cifar_checkpoints.zip"


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


README = """# CIFAR-10 checkpoints: six learning conditions x five seeds

The 30 network checkpoints used in

> N. Leutenegger (2026). Whether untrained networks beat trained ones at V1 depends on a normalisation
> convention: evidence from two fMRI datasets. arXiv:2611.15533. https://doi.org/10.48550/arXiv.2611.15533

The networks were trained for, and first analysed in, N. Leutenegger (2026). Evaluation Resolution Confounds
Learning-Rule Comparisons in Model--Brain RSA of Early Visual Cortex. arXiv:2608.12408.
Code: https://github.com/nilsleut/ridge-readout

## Files

`model_weights_<condition>_seed<i>.pt`: PyTorch `state_dict` (saved with `torch.save`), seed index `i` = 0..4
for the seeds 42, 123, 456, 789, 1337. `SHA256SUMS.txt`: SHA-256 of every checkpoint
(`sha256sum -c SHA256SUMS.txt`).

| condition (file name) | description |
|---|---|
{rows}

## Architecture

Three convolutional blocks (3x3 convolution without bias, padding 1; BatchNorm; ReLU; 2x2 max pooling) with
32, 64 and 128 channels (Conv1, Conv2, Conv3); adaptive average pooling of Conv3 to 4x4; FC1 (2048 -> 512,
ReLU) and FC2 (512 -> 10). Backprop and the two Random Weights conditions use the class `BP_CNN` (dropout 0.3
before FC2, no parameters); Feedback Alignment uses fixed random feedback weights in the convolutions
(`FA_CNN`); Predictive Coding (`PC_CNN`) and STDP (`STDP_CNN`) use the same layer sizes with their own
parameter names. The study uses the globally average-pooled outputs of Conv1 (V1) and Conv3 (LOC).

## Training

CIFAR-10, a random subset of 8,000 training images per seed; random horizontal flip and random crop
(32 px, padding 4); normalisation with mean (0.4914, 0.4822, 0.4465) and SD (0.247, 0.243, 0.261); batch
size 128; 40 epochs. Backprop: Adam, learning rate 1e-3, weight decay 1e-4, cosine schedule. Feedback
Alignment: SGD, learning rate 5e-4, momentum 0.9, weight decay 1e-4, cosine schedule. Predictive Coding and
STDP: local learning rules with an Adam-trained readout (learning rate 1e-3); for all settings see the
training script `src/vendor/modal_src/learning_rules_v12_allseeds_modal.py` in the code repository.
Random Weights: no weight updates.

## Loading

With the code repository (https://github.com/nilsleut/ridge-readout), `src/vendor/models_v2.py` builds the
matching model class and loads a checkpoint (strict; it raises on a missing or mismatching file):

```python
import sys
sys.path.insert(0, "src/vendor")
sys.path.insert(0, "src/ridge")
from models_v2 import load_model

# rule: "random", "random_bn_calibrated", "backprop", "feedback_alignment", "predictive_coding", "stdp"
model = load_model("backprop", weights_dir="path/to/cifar_checkpoints", seed_idx=0)
model.eval()
```

The analysis pipeline loads the same files with `load_v12_model` in `src/vendor/v12_lift.py` (environment
variable `CKPT_V12_DIR` = the folder with the checkpoints). Use `model.eval()` before extracting features:
the BatchNorm running statistics are part of each condition.

## Licence

CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Please cite arXiv:2611.15533 (and arXiv:2608.12408
for the training).
"""


def main():
    src = paths.ckpt_v12_dir()
    names = [f"model_weights_{r}_seed{i}.pt" for r in RULES for i in range(5)]
    present = sorted(p.name for p in src.glob("*.pt"))
    assert sorted(names) == present, "CKPT_V12_DIR does not hold exactly the 30 expected checkpoints"
    if Z.exists():
        shutil.rmtree(Z)
    D.mkdir(parents=True)
    sums = {}
    for n in names:
        shutil.copy2(src / n, D / n)
        sums[n] = sha256(src / n)
        assert sha256(D / n) == sums[n], n
    (D / "SHA256SUMS.txt").write_text("".join(f"{sums[n]}  {n}\n" for n in names), encoding="utf8", newline="\n")
    rows = "\n".join(f"| `{r}` | {d} |" for r, d in RULES.items())
    (D / "README.md").write_text(README.replace("{rows}", rows), encoding="utf8", newline="\n")

    with zipfile.ZipFile(ZIP, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for n in ["README.md", "SHA256SUMS.txt"] + names:
            z.write(D / n, f"cifar_checkpoints/{n}")

    # byte check: zip members against SHA256SUMS and against the pipeline directory
    listed = dict(reversed(line.split("  ")) for line in (D / "SHA256SUMS.txt").read_text().splitlines())
    n_ok = 0
    with zipfile.ZipFile(ZIP) as z:
        assert z.testzip() is None
        for n in names:
            h = hashlib.sha256(z.read(f"cifar_checkpoints/{n}")).hexdigest()
            assert h == listed[n] == sha256(src / n), f"checksum mismatch: {n}"
            n_ok += 1
    print(f"checkpoints: {n_ok}/30 byte-identical (zip = SHA256SUMS.txt = CKPT_V12_DIR)")
    print(f"zip: {ZIP.relative_to(REPO)}  {ZIP.stat().st_size} bytes  sha256 {sha256(ZIP)}")


if __name__ == "__main__":
    main()
