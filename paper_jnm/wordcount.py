"""
wordcount.py
============
Word count of the Journal of Neuroscience Methods version as rendered (macro values, citations as printed).

Builds a variant of main.tex without figures, tables and line numbers into paper_jnm/wordcount/,
extracts its text with pdftotext and counts whitespace-separated tokens
  - abstract: between "Abstract" and "Keywords:";
  - main text: from "1 Introduction" up to the end section "Data availability", i.e.
    Introduction, Materials and methods, Results, Discussion and Conclusions, without figure legends, tables, end
    sections, references, appendix and supplementary material; the Methods share is reported separately.
Lines that contain only a page number are dropped. Words hyphenated at a line end are joined.
Requires a prior full build of main.tex (main.bbl is reused for the citations).

Run from the repository root: python paper_jnm/wordcount.py
"""
import re
import shutil
import subprocess
from pathlib import Path

E = Path(__file__).resolve().parent
W = E / "wordcount"
W.mkdir(exist_ok=True)

def inline(s):
    """Inline \\input{drafts/...} recursively (numbers.tex stays an \\input)."""
    def rep(m):
        return inline((E / (m.group(1) + ".tex")).read_text(encoding="utf8"))
    return re.sub(r"\\input\{(drafts/[^}]+)\}", rep, s)


src = inline((E / "main.tex").read_text(encoding="utf8"))
src = src.replace("\\linenumbers\n", "")
n_before = len(re.findall(r"\\begin\{(figure|table)\*?\}", src))
src = re.sub(r"\\begin\{(figure|table)(\*?)\}.*?\\end\{\1\2\}", "", src, flags=re.S)
assert not re.search(r"\\begin\{(figure|table)", src)
print(f"removed {n_before} figure/table environments")
(W / "wc.tex").write_text(src, encoding="utf8", newline="\n")
shutil.copy2(E / "main.bbl", W / "wc.bbl")
for _ in range(2):
    subprocess.run(["pdflatex", "-interaction=nonstopmode", "-output-directory=wordcount", "wordcount/wc.tex"],
                   cwd=E, stdout=subprocess.DEVNULL, check=False)
subprocess.run(["pdftotext", "-nopgbrk", str(W / "wc.pdf"), str(W / "wc.txt")], check=True)
text = (W / "wc.txt").read_text(encoding="utf8", errors="replace")
lines = [ln for ln in text.splitlines() if not re.fullmatch(r"\s*\d+\s*", ln)]
text = "\n".join(lines)
text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)


def between(a, b):
    i = text.index(a)
    j = text.index(b, i + len(a))
    return text[i + len(a):j]


abstract = between("Abstract", "Keywords:")
start = text.index("Introduction", text.index("Keywords:"))
end = text.index("\nData availability\n", start)
main = text[start:end]
m0 = re.search(r"\n2\.\s*\n?Materials and methods\n", main)
m1 = re.search(r"\n3\.\s*\n?Results\n", main)
n_abs = len(abstract.split())
n_main = len(main.split())
n_methods = len(main[m0.start():m1.start()].split())
print(f"abstract words: {n_abs}")
print(f"main text words (Introduction to Conclusions, without legends, tables, end sections, references): {n_main}")
print(f"  of which Methods: {n_methods}; without Methods: {n_main - n_methods}")
