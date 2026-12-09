"""Build paper_jnm/build/jnm_source.zip: LaTeX sources of manuscript and supplement, self-contained.

Requires a full build first (main.bbl, supplement.bbl). Run: python paper_jnm/make_source_zip.py
"""
import re
import subprocess
import zipfile
from pathlib import Path

E = Path(__file__).resolve().parent
OUT = E / "build" / "jnm_source.zip"


def kpse(name):
    return Path(subprocess.run(["kpsewhich", name], capture_output=True, text=True, check=True).stdout.strip())


files = {}
for f in ["main.tex", "supplement.tex", "numbers.tex", "refs.bib", "main.bbl", "supplement.bbl"]:
    files[f] = E / f
for p in sorted((E / "drafts").rglob("*.tex")):
    files[p.relative_to(E).as_posix()] = p
figs = set()
for f in ["main.tex", "supplement.tex"] + [k for k in files if k.startswith("drafts/")]:
    txt = (E / f).read_text(encoding="utf8")
    figs.update(re.findall(r"\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}", txt))
for g in sorted(figs):
    assert (E / g).exists(), g
    files[g] = E / g
files["elsarticle.cls"] = kpse("elsarticle.cls")
files["elsarticle-harv.bst"] = kpse("elsarticle-harv.bst")
files["README.txt"] = None

readme = """LaTeX sources: Journal of Neuroscience Methods submission

main.tex        manuscript (elsarticle; Appendix A included)
supplement.tex  supplementary material S1-S15 (separate PDF)
drafts/         text blocks included by main.tex and supplement.tex
numbers.tex     numerical macros
refs.bib        references; main.bbl and supplement.bbl are the generated bibliographies
figures/        figures (PDF, fonts embedded)
elsarticle.cls, elsarticle-harv.bst  Elsevier template files

The two documents cross-reference each other (package xr-hyper). Build order:
  pdflatex supplement; pdflatex main; bibtex supplement; bibtex main;
  then pdflatex supplement; pdflatex main  (repeat this pair three times)
"""
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for arc, src in sorted(files.items()):
        if src is None:
            z.writestr(arc, readme)
        else:
            z.write(src, arc)
print(len(files), "files,", len(figs), "figures,", OUT.stat().st_size, "bytes")
