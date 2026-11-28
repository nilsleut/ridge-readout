"""
make_figure_separation_tmlr.py
==============================
Regenerate the figure separation.pdf for the anonymised TMLR version: identical to
scripts/make_figures.py fig5() (same data, same code path), with the displayed label "own CNN"
shown as "CIFAR CNN". The output goes to paper_tmlr/figures/; paper/figures/ is not touched.

Run: python paper_tmlr/make_figure_separation_tmlr.py
"""
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "scripts"))
import make_figures as MF                          # noqa: E402
from matplotlib.axes import Axes                   # noqa: E402

MF.OUT = REPO / "paper_tmlr" / "figures"
_orig = Axes.set_yticks


def _set_yticks(self, ticks, labels=None, **kw):
    if labels is not None:
        labels = ["CIFAR CNN" if str(x) == "own CNN" else x for x in labels]
    return _orig(self, ticks, labels, **kw)


Axes.set_yticks = _set_yticks
MF.fig5()
print("wrote", MF.OUT / "separation.pdf")
