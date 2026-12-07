"""
make_key_evidence.py
====================
Figure "Key evidence" of the Imaging Neuroscience version, drawn only from stored aggregated results
(differences of RSA or ridge scores per subject or per seed, and counts of analyses); no voxel- or RDM-level
values, no recomputation. Writes paper_imagneuro/figures/key_evidence.pdf and key_evidence_sources.txt.
Prints no values.

The figure is drawn at the text width of main.tex (A4, 2.5 cm margins: 160 mm) and included at
width=\\textwidth, so it is not scaled; all text is at least 8.5 pt at print size.

  (a) NSD, V1, paper cell, k = 1: Delta per subject under raw betas (N-raw) and the NSD standard
      (N-session)                                  results/step48/conventions.csv, kind == 'nsd_subject'
  (b) NSD, N-raw, V1, k = 1: Delta per subject before and after the two-sided partial on the amplitude RDMs
      (sum form)                                   results/step48b/partial.csv, kind == 'subject_delta'
  (c) ridge readout, V1: THINGS Delta per seed (mean over subjects) at g = 1, 2, 4, 8 and NSD Delta per
      subject at g = 1, 4, 8                       results/prereg/signflip.csv (kind == 'contrast'),
                                                   results/step47/nsd_ridge.csv (kind == 'subject')
  (d) distinct analyses of the V1 multiverse with interval above 0, including 0, below 0
                                                   results/step28/distinct_summary.csv,
                                                   results/step43/multiverse_nsd.csv,
                                                   results/step48/conventions.csv (summary rows)

Run from the repository root: python paper_imagneuro/make_key_evidence.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt                                      # noqa: E402
import numpy as np                                                   # noqa: E402
import pandas as pd                                                  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
RES = REPO / "results"
OUT = REPO / "paper_imagneuro" / "figures"
OI = {"orange": "#E69F00", "skyblue": "#56B4E9", "green": "#009E73", "blue": "#0072B2",
      "vermillion": "#D55E00", "grey": "#999999", "black": "#000000"}
TEXTWIDTH_IN = 160 / 25.4   # text width of main.tex
FS = 8.5                    # pt at print size
plt.rcParams.update({"font.family": "Arial", "font.size": FS, "axes.titlesize": 9, "axes.labelsize": FS,
                     "xtick.labelsize": FS, "ytick.labelsize": FS, "legend.fontsize": FS,
                     "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42})
SOURCES = []


def read(rel, query):
    df = pd.read_csv(RES / rel, float_precision="round_trip").query(query)
    if df.empty:
        raise SystemExit(f"STOP: no rows in {rel} for {query}")
    SOURCES.append(f"{rel} | {query} | {len(df)} rows")
    return df


def summary(rel, query, labels):
    df = read(rel, query)
    out = {}
    for key, q in labels.items():
        row = df[df.quantity == q]
        if len(row) != 1:
            raise SystemExit(f"STOP: {rel}: quantity {q!r} not unique")
        out[key] = int(row.value.iloc[0])
    return out


def paired(ax, a, b, cols, labels):
    """a, b: Series indexed by subject; one line per subject."""
    subs = sorted(a.index)
    for s in subs:
        ax.plot([0, 1], [a[s], b[s]], color=OI["grey"], lw=0.7, zorder=1)
    ax.scatter(np.zeros(len(subs)), a[subs], s=18, color=cols[0], zorder=2, lw=0)
    ax.scatter(np.ones(len(subs)), b[subs], s=18, color=cols[1], zorder=2, lw=0, marker="D")
    ax.set_xticks([0, 1])
    ax.set_xticklabels(labels)
    ax.set_xlim(-0.5, 1.5)
    ax.axhline(0, color="k", lw=0.6)


def main():
    fig, grid = plt.subplots(2, 2, figsize=(TEXTWIDTH_IN, 5.8))
    axes = grid.ravel()
    ylab = r"$\Delta$ = untrained $-$ Backprop (V1)"

    # (a) pre-specified NSD prediction
    q = ("kind == 'nsd_subject' and roi == 'V1' and k == 1 and units == 'raw' and distance == 'correlation' "
         "and convention in ('N-raw', 'N-session')")
    a = read("step48/conventions.csv", q)
    raw = a[a.convention == "N-raw"].set_index("subject").delta
    ses = a[a.convention == "N-session"].set_index("subject").delta
    assert len(raw) == 8 and len(ses) == 8
    paired(axes[0], ses, raw, (OI["blue"], OI["vermillion"]),
           ["N-session\n(NSD standard)", "N-raw\n(raw betas)"])
    axes[0].set_ylabel(ylab)
    axes[0].set_title("(a) NSD: prediction fixed before the analysis", loc="left")

    # (b) two-sided partial on the amplitude RDMs
    q = ("kind == 'subject_delta' and dataset == 'nsd515' and convention == 'N-raw' and roi == 'V1' and k == 1 "
         "and form in ('none', 'sum')")
    b = read("step48b/partial.csv", q)
    before = b[b.form == "none"].set_index("subject").delta
    after = b[b.form == "sum"].set_index("subject").delta
    assert len(before) == 8 and len(after) == 8
    paired(axes[1], before, after, (OI["vermillion"], OI["black"]),
           ["before\npartial", "after\npartial"])
    axes[1].set_title("(b) NSD, N-raw: amplitude removed", loc="left")
    axes[1].sharey(axes[0])

    # (c) ridge readout
    ax = axes[2]
    t = read("prereg/signflip.csv", "kind == 'contrast' and quantity == 'Random Weights - Backprop'")
    t = t.set_index("grid").sort_index()
    assert list(t.index) == [1, 2, 4, 8]
    for i, g in enumerate(t.index):
        v = t.loc[g, [f"seed{s}" for s in range(5)]].to_numpy(float)
        ax.scatter(np.full(5, i) + np.linspace(-0.12, 0.12, 5), v, s=14, color=OI["orange"], lw=0,
                   label="THINGS (seeds)" if i == 0 else None)
    n = read("step47/nsd_ridge.csv", "kind == 'subject' and roi == 'V1'")
    grids = sorted(n.grid.unique())
    assert grids == [1, 4, 8]
    for j, g in enumerate(grids):
        v = n[n.grid == g].delta.to_numpy(float)
        assert len(v) == 8
        ax.scatter(np.full(8, 4.6 + j) + np.linspace(-0.15, 0.15, 8), v, s=14, color=OI["blue"], lw=0,
                   label="NSD (subjects)" if j == 0 else None)
    ax.axhline(0, color="k", lw=0.6)
    ax.set_xticks(list(range(4)) + [4.6, 5.6, 6.6])
    ax.set_xticklabels([str(int(g)) for g in t.index] + [str(int(g)) for g in grids])
    ax.set_xlabel("pooling grid $g$ (THINGS | NSD)")
    ax.set_ylabel(r"$\Delta$ median $r$ (V1)")
    ax.set_title("(c) Pre-specified ridge readout", loc="left")
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.24), ncol=2)

    # (d) multiverse counts
    ax = axes[3]
    lab = {"above": "distinct analyses, interval above 0", "incl": "distinct analyses, interval includes 0",
           "below": "distinct analyses, interval below 0"}
    th = summary("step28/distinct_summary.csv", "kind == 'summary'",
                 {"above": "distinct analyses, CI above 0", "incl": "distinct analyses, CI includes 0",
                  "below": "distinct analyses, CI below 0"})
    ns = summary("step43/multiverse_nsd.csv", "kind == 'summary'", lab)
    nr = summary("step48/conventions.csv", "kind == 'nsd_multiverse_summary'", lab)
    rows = [("THINGS-720", th), ("NSD, N-session", ns), ("NSD, N-raw", nr)]
    for i, (name, c) in enumerate(rows):
        left = 0
        for key, col, lbl in (("above", OI["vermillion"], "favours untrained"),
                              ("incl", OI["grey"], "includes 0"),
                              ("below", OI["blue"], "favours trained")):
            ax.barh(i, c[key], left=left, color=col, height=0.6, label=lbl if i == 0 else None)
            if c[key] >= 2:
                ax.text(left + c[key] / 2, i, str(c[key]), ha="center", va="center", fontsize=FS, color="white")
            elif c[key]:
                ax.text(left + c[key] / 2, i - 0.32, str(c[key]), ha="center", va="bottom", fontsize=FS)
            left += c[key]
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r[0] for r in rows])
    ax.invert_yaxis()
    ax.set_xlabel("analyses (95% interval)")
    ax.set_title("(d) V1 multiverse: distinct analyses", loc="left")
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.4, -0.24), ncol=2, columnspacing=1.0,
              handlelength=1.2)

    fig.tight_layout(h_pad=1.2, w_pad=1.5)
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / "key_evidence.pdf")
    (OUT / "key_evidence_sources.txt").write_text("\n".join(SOURCES) + "\n", encoding="utf8", newline="\n")
    print("wrote", (OUT / "key_evidence.pdf").relative_to(REPO), f"({len(SOURCES)} sources)")


if __name__ == "__main__":
    main()
