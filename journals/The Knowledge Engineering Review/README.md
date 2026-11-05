# Knowledge Graph Navigation and Structural Claim Verification for Multi-Hop Question Answering

Md. Sakif Khan and Sadia Sharmin. The two-column journal version of the
first author's M.Sc. Engg. (CSE) thesis.

This folder is a complete LaTeX project. It reads nothing outside itself, and
building it reproduces `journal_0421052099.pdf` byte for byte.

## What is here

| File | Role |
| --- | --- |
| `journal_0421052099.tex` | The main file. |
| `preamble.tex` | Packages, page layout and type sizes. |
| `sections/*.tex` | The nine sections. |
| `figures/*.tex` | The four figures, drawn with TikZ and pgfplots. |
| `references.bib` | The references. |
| `IEEEtran.bst` | The bibliography style, version 1.14, as in TeX Live. |
| `journal_0421052099.pdf` | The built paper. |
| `texlive-files.txt` | The 260 TeX Live files the build reads, with their SHA-256. |
| `verify_build.py` | Rebuilds the paper elsewhere and compares it with the PDF. |
| `templates/` | The journal's templates. These are Maximum Academic Press's manuscript template in Word and LaTeX, and KER's back-matter statements. The build does not read them. |
| `CHECKLIST.md` | What must change before the paper goes to the journal, kept as a running checklist. |

## Building

On a computer with TeX Live:

    latexmk -pdf journal_0421052099.tex

Without latexmk, run `pdflatex journal_0421052099`, then
`bibtex journal_0421052099`, then `pdflatex journal_0421052099` twice more.

On Overleaf, choose New Project, then Upload Project, and give it the zip of
this folder. Then open the Menu and set Compiler to pdfLaTeX, TeX Live version
to 2026, and Main document to `journal_0421052099.tex`. Use the Normal compile
mode, not Fast (draft).

To make the zip, zip this folder. The build outputs that latexmk leaves next to
the sources do no harm. `latexmk -c` removes them first and keeps the PDF.

## Byte for byte

pdfTeX stamps every PDF with the time of the build. It writes that time as the
creation and modification dates, and it seeds the file's ID with it and the
output file's name. The main file pins all three to the values of the build
kept here, made on 6 November 2026 at 01:01:17, UTC+6. A build at any time, in
any folder and under any output name then gives the same file. Overleaf names
its output `output.pdf`, and that file is the same too.

The SHA-256 of `journal_0421052099.pdf` is

    230f1789f7bcc96395ae20ec887bd562dcf7d3a4a471fd0cf5512d3a465a4dc5

To check a build, compare its hash with that one. Use `sha256sum` on Linux,
`shasum -a 256` on macOS, or `certutil -hashfile output.pdf SHA256` on
Windows. Or run

    python verify_build.py

which builds a copy in a temporary folder and compares the two files.

The bytes also depend on the TeX installation. The PDF was made with pdfTeX
1.40.29 from TeX Live 2026, with LaTeX 2026-06-01 and the files listed in
`texlive-files.txt`. Another engine writes its own version into the PDF, so
TeX Live 2025, MiKTeX or a later TeX Live gives different bytes even when the
pages are the same. A TeX Live 2026 updated after July 2026 may hold newer
packages. When a build differs, `verify_build.py` names the files that differ
from the list.

## Changing the paper

Edit the sources and rebuild as above. The pinned date and ID stay as they
are, so every build of the new version is still reproducible. To give the new
PDF its own date, change the date in the three places near the top of
`journal_0421052099.tex`, keeping the form `D:YYYYMMDDhhmmss+06'00'`, and
build again. Then the new PDF's hash replaces the one above.
