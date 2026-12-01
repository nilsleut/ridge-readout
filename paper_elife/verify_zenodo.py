"""
verify_zenodo.py
================
Functional gate for the Zenodo checkpoints: extracts the zip into paper_elife/zenodo/_verify/, points
CKPT_V12_DIR there, and for each of the 30 checkpoints
  1. loads it with the pipeline loader (src/vendor/v12_lift.py, load_v12_model, strict) and with
     src/vendor/models_v2.py load_model (strict; the loader named in the README);
  2. re-extracts the GAP features of all four layers at NATIVE 224 px for the 720 THINGS images exactly as
     scripts/step5_extract_gap.py does, and compares them with the stored step-5 features
     (STEP5_GAP_DIR/NATIVE/res224/seed_<i>/gap_<rule>_<layer>.npy) that the analyses use.
Prints counts and the largest absolute difference only. STOP (exit 1) on any failure.

Run from the repository root after make_zenodo.py: python paper_elife/verify_zenodo.py
"""
import os
import shutil
import sys
import zipfile
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
Z = REPO / "paper_elife" / "zenodo"
V = Z / "_verify"
if V.exists():
    shutil.rmtree(V)
with zipfile.ZipFile(Z / "cifar_checkpoints.zip") as z:
    z.extractall(V)
os.environ["CKPT_V12_DIR"] = str(V / "cifar_checkpoints")

sys.path.insert(0, str(REPO / "src" / "vendor"))
sys.path.insert(0, str(REPO / "src" / "ridge"))
sys.path.insert(0, str(REPO / "scripts"))
import torch                                                         # noqa: E402
import paths                                                         # noqa: E402
from common_up_pairs import stim_order                               # noqa: E402
from v12_lift import RULES, SEEDS, LAYERS, rule_key, namespaces, transform, load_v12_model  # noqa: E402
import models_v2                                                     # noqa: E402

V2_NAME = {"Random Weights": "random", "Random Weights (BN-calibrated)": "random_bn_calibrated",
           "Backprop": "backprop", "Feedback Alignment": "feedback_alignment",
           "Predictive Coding": "predictive_coding", "STDP": "stdp"}


def main():
    assert paths.ckpt_v12_dir() == V / "cifar_checkpoints"
    torch.set_num_threads(12)
    ns12, ns11 = namespaces()
    from PIL import Image
    imgs = [ns12["find_img"](s) for s in stim_order()]
    assert all(p is not None for p in imgs)
    X = torch.stack([transform(ns12, ns11, "NATIVE", 224)(Image.open(p).convert("RGB")) for p in imgs])
    n_load = n_cmp = n_exact = 0
    worst = 0.0
    for rule in RULES:
        for si in range(len(SEEDS)):
            torch.manual_seed(SEEDS[si])
            m = load_v12_model(ns12, rule, si)
            models_v2.load_model(V2_NAME[rule], weights_dir=paths.ckpt_v12_dir(), seed_idx=si)
            n_load += 1
            feats = ns12["extract_features"](m, list(range(len(imgs))), X)
            for layer, f in zip(LAYERS, feats):
                ref = np.load(paths.step5_gap_dir() / "NATIVE" / "res224" / f"seed_{si}"
                              / f"gap_{rule_key(rule)}_{layer}.npy")
                new = np.asarray(f, np.float32)
                if new.shape != ref.shape:
                    raise SystemExit(f"STOP: shape {rule} s{si} {layer}")
                d = float(np.max(np.abs(new - ref)))
                worst = max(worst, d)
                n_cmp += 1
                n_exact += int(np.array_equal(new, ref))
                if not np.allclose(new, ref, rtol=1e-5, atol=1e-6):
                    raise SystemExit(f"STOP: {rule} s{si} {layer}: max abs diff {d:.3e}")
    print(f"loaded {n_load}/30 checkpoints with v12_lift.load_v12_model and models_v2.load_model (strict)")
    print(f"features: {n_cmp} (checkpoint, layer) arrays compared with step 5, {n_exact} bitwise identical, "
          f"max abs diff {worst:.3e}")
    shutil.rmtree(V)


if __name__ == "__main__":
    main()
