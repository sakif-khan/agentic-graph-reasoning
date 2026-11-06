#!/usr/bin/env python3
"""Rebuild the paper and its supplement and check them against the PDFs here.

    python verify_build.py

Copies the sources to a temporary folder, builds journal_0421052099.tex and
supplement_0421052099.tex there with latexmk and pdfLaTeX, and compares each
new PDF with the one in this folder byte for byte. It also checks that
supplement-refs.tex and main-refs.tex, the numbers each document prints for
the other, match the fresh build. Nothing in this folder is written to.

If a PDF differs, the cause is the TeX installation, since the sources pin
everything else. The script then names the engine it used and lists the files
from texlive-files.txt that this installation lacks or holds in another
version.

Needs Python 3 and a TeX distribution with latexmk and kpsewhich on the PATH.
"""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DOCUMENTS = ("journal_0421052099", "supplement_0421052099")
OUTPUTS = (".aux", ".bbl", ".blg", ".fdb_latexmk", ".fls", ".log", ".out",
           ".synctex.gz", ".pdf")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def copy_sources(dst):
    for root, dirs, files in os.walk(HERE):
        dirs[:] = [d for d in dirs if not d.startswith((".", "__"))]
        for name in files:
            if name.endswith(OUTPUTS):
                continue
            rel = os.path.relpath(os.path.join(root, name), HERE)
            os.makedirs(os.path.join(dst, os.path.dirname(rel)), exist_ok=True)
            shutil.copy2(os.path.join(root, name), os.path.join(dst, rel))


def run(args, cwd=None):
    return subprocess.run(args, cwd=cwd, capture_output=True, text=True,
                          errors="replace")


def installation_differences():
    """Files of texlive-files.txt that are missing here or differ."""
    found = []
    for line in open(os.path.join(HERE, "texlive-files.txt"), encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        digest, rel = line.split(None, 1)
        rel = rel.strip()
        path = run(["kpsewhich", os.path.basename(rel)]).stdout.strip()
        if not path:
            found.append(("missing", rel))
        elif sha256(path) != digest:
            found.append(("differs", rel))
    return found


def main():
    for doc in DOCUMENTS:
        if not os.path.exists(os.path.join(HERE, doc + ".pdf")):
            sys.exit(f"{doc}.pdf is not in {HERE}")
    differ = []
    with tempfile.TemporaryDirectory() as tmp:
        copy_sources(tmp)
        print("Building in", tmp)
        for doc in DOCUMENTS:
            build = run(["latexmk", "-pdf", "-interaction=nonstopmode",
                         doc + ".tex"], cwd=tmp)
            built = os.path.join(tmp, doc + ".pdf")
            if build.returncode != 0 or not os.path.exists(built):
                print(build.stdout[-4000:])
                print(f"The build of {doc}.tex failed. The log above says why.")
                return 2
            a, b = sha256(os.path.join(HERE, doc + ".pdf")), sha256(built)
            print(f"{doc}.pdf")
            print("  kept  ", a)
            print("  built ", b)
            if a != b:
                differ.append(doc)
        with open(os.path.join(tmp, DOCUMENTS[0] + ".log"), encoding="latin-1") as f:
            engine = f.readline().strip()
        refs = run([sys.executable, os.path.join(HERE, "crossrefs.py"),
                    "--check", "--aux-dir", tmp])
    print(refs.stdout.strip())
    if not differ:
        print("Identical. This build reproduces both PDFs byte for byte.")
        return 0 if refs.returncode == 0 else 1
    print("Different:", ", ".join(d + ".pdf" for d in differ) + ". This build used")
    print("  " + engine)
    print("The PDFs here were made with pdfTeX 1.40.29 from TeX Live 2026.")
    diffs = installation_differences()
    if diffs:
        print(f"{len(diffs)} of the files in texlive-files.txt are missing "
              "or differ here:")
        for kind, rel in diffs:
            print(f"  {kind:8} {rel}")
    else:
        print("Every file in texlive-files.txt matches, so the engine or "
              "the format differs.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
