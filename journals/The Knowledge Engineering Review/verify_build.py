#!/usr/bin/env python3
"""Rebuild the journal and check that it matches the PDF in this folder.

    python verify_build.py

Copies the sources to a temporary folder, builds them there with latexmk and
pdfLaTeX, and compares the new PDF with journal_0421052099.pdf byte for byte.
Nothing in this folder is written to.

If the two differ, the cause is the TeX installation, since the sources pin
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
MAIN = "journal_0421052099"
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
    kept = os.path.join(HERE, MAIN + ".pdf")
    if not os.path.exists(kept):
        sys.exit(f"{MAIN}.pdf is not in {HERE}")
    with tempfile.TemporaryDirectory() as tmp:
        copy_sources(tmp)
        print("Building in", tmp)
        build = run(["latexmk", "-pdf", "-interaction=nonstopmode", MAIN + ".tex"],
                    cwd=tmp)
        built = os.path.join(tmp, MAIN + ".pdf")
        if build.returncode != 0 or not os.path.exists(built):
            print(build.stdout[-4000:])
            print("The build failed. The log above says why.")
            return 2
        with open(os.path.join(tmp, MAIN + ".log"), encoding="latin-1") as f:
            engine = f.readline().strip()
        a, b = sha256(kept), sha256(built)
        print("kept  ", a)
        print("built ", b)
        if a == b:
            print("Identical. This build reproduces the PDF byte for byte.")
            return 0
        print("Different. This build used")
        print("  " + engine)
        print("The PDF here was made with pdfTeX 1.40.29 from TeX Live 2026.")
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
