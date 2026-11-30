"""
wordcount.py
============
Word count of the eLife version as rendered (macro values, citations as printed).

Builds a variant of main.tex without figures, tables and line numbers into paper_elife/wordcount/,
extracts its text with pdftotext and counts whitespace-separated tokens
  - abstract: between "Abstract" and "1 Introduction";
  - main text: from "1 Introduction" up to "Methods" (section 4), i.e. Introduction, Results and
    Discussion (including its closing paragraph), without Methods, figure legends, tables and references,
    as eLife counts the main text.
Lines that contain only a page number are dropped. Words hyphenated at a line end are joined.
Requires a prior full build of main.tex (main.bbl is reused for the citations).

Run from the repository root: python paper_elife/wordcount.py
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


abstract = between("Abstract", "1\nIntroduction") if "1\nIntroduction" in text else between("Abstract", "1 Introduction")
start = text.index("Introduction", text.index("Abstract"))
end = re.search(r"\n4\s*\n?Methods\n", text[start:])
main = text[start:start + end.start()]
n_abs = len(abstract.split())
n_main = len(main.split())
print(f"abstract words: {n_abs}")
print(f"main text words (Introduction to Discussion, without legends, tables, Methods, references): {n_main}")
