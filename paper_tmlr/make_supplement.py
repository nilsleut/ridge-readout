"""
make_supplement.py
==================
Build paper_tmlr/build/supplement.zip, the anonymised supplementary material of the TMLR
submission, from the tracked files of the repository (git ls-files):

  src/, scripts/, tests/          code (text files only)
  config*.yaml, config.lock       configurations
  PREREGISTRATION.md, amendments/ analysis plan and all amendments
  reports/                        step reports
  results/                        aggregated CSVs only (download and processing logs excluded)
  PREDICTIONS_LEDGER.csv          from paper/
  LICENSE                         copyright line anonymised
  README_ANON.md                  from paper_tmlr/
  requirements.txt

Not included: .git, data, NSD derivatives (never tracked), logs, paper/ and paper/build contents,
CITATION.cff, README.md, PROVENANCE.md, the TMLR folders.

Anonymisation (text replacements, longest first): author name, e-mail, GitHub user name,
repository names, local paths, the identifier of the non-anonymous preprint of this work.
Commit hashes in amendments and reports are kept.

Run: python paper_tmlr/make_supplement.py
"""
import re
import subprocess
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "paper_tmlr" / "build" / "supplement.zip"

REPL = [
    (r"nils\.leutenegger@gmail\.com", "anonymous@example.org"),
    (r"https?://github\.com/nilsleut/[A-Za-z0-9_.\-]+(\.git)?", "<anonymised repository URL>"),
    (r"github\.com/nilsleut", "<anonymised GitHub account>"),
    (r"nilsleut", "anonymous"),
    (r"Nils Leutenegger", "Anonymous author"),
    (r"Leutenegger, N(\.|ils)", "Anonymous, A."),
    (r"Leutenegger", "Anonymous"),
    (r"\bNils\b", "Anonymous"),
    (r"Kartik Pradeepan", "a colleague"),
    (r"Pradeepan", "a colleague"),
    (r"Independent researcher, Zug, Switzerland", "anonymous affiliation"),
    (r"\bZug\b", "<city>"),
    (r"[A-Za-z]:[/\\]+Users[/\\]+[^/\\\s\"'`]+", "<HOME>"),
    (r"/(home|Users)/[A-Za-z0-9_.\-]+", "<HOME>"),
    (r"Projekte_[12]", "<workspace>"),
    (r"\bnilsl\b", "<user>"),
    (r"arXiv:2611\.15533", "[anonymised preprint of this work]"),
    (r"(https?://)?arxiv\.org/abs/2611\.15533(v\d)?", "[anonymised preprint of this work]"),
    (r"2611\.15533", "[anonymised preprint of this work]"),
    (r"ridge-readout", "this-repository"),
    (r"learning-rules-rsa", "prior-repository-A"),
    (r"evaluation-resolution-rsa", "prior-repository-B"),
]
TEXT = {".py", ".md", ".yaml", ".yml", ".csv", ".txt", ".lock", ".toml", ".cfg", ".json", ".sh", ".ini", ""}


def tracked():
    out = subprocess.run(["git", "-C", str(REPO), "ls-files"], capture_output=True, text=True, check=True).stdout.splitlines()
    keep = []
    for f in out:
        top = f.split("/")[0]
        name = f.split("/")[-1]
        if top in ("src", "scripts", "tests", "amendments", "reports"):
            keep.append(f)
        elif top == "results" and f.endswith(".csv") and not (name.startswith("fetch_") or "log" in name):
            keep.append(f)
        elif f in ("PREREGISTRATION.md", "config.lock", "requirements.txt", "LICENSE", ".env.example") or re.fullmatch(r"config(_step\w+)?\.yaml", f):
            keep.append(f)
    return keep


def anonymise(text):
    for pat, rep in REPL:
        text = re.sub(pat, rep, text)
    return text


def main():
    files = tracked()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    n_text = n_skip = 0
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            p = REPO / f
            if p.suffix.lower() not in TEXT:
                n_skip += 1
                continue
            t = p.read_text(encoding="utf-8", errors="strict")
            if f == "LICENSE":
                t = re.sub(r"Copyright \(c\) .*", "Copyright (c) 2026 Anonymous authors", t)
            z.writestr(f, anonymise(t))
            n_text += 1
        z.writestr("PREDICTIONS_LEDGER.csv", anonymise((REPO / "paper" / "PREDICTIONS_LEDGER.csv").read_text(encoding="utf-8")))
        z.writestr("paper/PREDICTIONS_LEDGER.csv", anonymise((REPO / "paper" / "PREDICTIONS_LEDGER.csv").read_text(encoding="utf-8")))
        z.writestr("paper/drafts/app_failed.tex", anonymise((REPO / "paper_tmlr" / "drafts" / "app_failed.tex").read_text(encoding="utf-8")))
        z.writestr("README_ANON.md", (REPO / "paper_tmlr" / "README_ANON.md").read_text(encoding="utf-8"))
    print(f"{OUT}: {n_text + 2} files ({n_skip} non-text tracked files skipped), {OUT.stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
