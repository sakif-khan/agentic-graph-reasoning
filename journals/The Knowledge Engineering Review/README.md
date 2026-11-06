# Knowledge Graph Navigation and Structural Claim Verification for Multi-Hop Question Answering

Md. Sakif Khan and Sadia Sharmin. The version of the first author's M.Sc.
Engg. (CSE) thesis for *The Knowledge Engineering Review*.

The journal limits a research article to 6,500 words and 8 tables and figures.
So the work is two documents. `journal_0421052099.tex` is the paper, and
`supplement_0421052099.tex` is its Electronic Supplementary Information, which
holds the rest of the method, the setup, the results, and the failure census.
The supplement's sections, tables, figures, and algorithms carry the prefix S.

This folder is a complete LaTeX project. It reads nothing outside itself, and
building it reproduces both PDFs byte for byte.

## What is here

| File | Role |
| --- | --- |
| `journal_0421052099.tex` | The paper's main file. |
| `sections/*.tex` | The paper's five sections. |
| `supplement_0421052099.tex` | The supplement's main file. |
| `supplement/*.tex` | The supplement's eight sections. |
| `preamble.tex` | Packages and the layout of the journal's template, 12 pt in one column with line and page numbers, shared by both. |
| `figures/*.tex` | The four figures, drawn with TikZ and pgfplots. Three are in the paper and one in the supplement. |
| `supplement-refs.tex` | The supplement's numbers that the paper prints, as in Table S3. |
| `main-refs.tex` | The paper's numbers that the supplement prints. |
| `crossrefs.py` | Writes the two files above from the two `.aux` files, and checks them. |
| `references.bib` | The references, with a DOI wherever one exists. |
| `ker.bst` | The reference style of the journal's template, written for this paper because the journal supplies only an EndNote style. |
| `journal_0421052099.pdf` | The built paper. |
| `supplement_0421052099.pdf` | The built supplement. |
| `texlive-files.txt` | The 254 TeX Live files the two builds read, with their SHA-256. |
| `verify_build.py` | Rebuilds both documents elsewhere and compares them with the PDFs. |
| `templates/` | The journal's templates. These are Maximum Academic Press's manuscript template in Word and LaTeX, and KER's back-matter statements. The build does not read them. |
| `submission/` | The cover letter, and a template for the rebuttal letter of a revision. Both are plain text for pasting into the submission form. The cover letter has one line per paragraph, for the form's rich text editor. The build does not read them. |
| `CHECKLIST.md` | What must change before the paper goes to the journal, kept as a running checklist. |

## Building

On a computer with TeX Live:

    latexmk -pdf journal_0421052099.tex
    latexmk -pdf supplement_0421052099.tex

Without latexmk, run `pdflatex`, then `bibtex`, then `pdflatex` twice more on
each of the two files.

On Overleaf, choose New Project, then Upload Project, and give it the zip of
this folder. Then open the Menu and set Compiler to pdfLaTeX, TeX Live version
to 2026, and Main document to `journal_0421052099.tex`. Use the Normal compile
mode, not Fast (draft). To build the supplement, set Main document to
`supplement_0421052099.tex` and compile again.

To make the zip, zip this folder. The build outputs that latexmk leaves next to
the sources do no harm. `latexmk -c` removes them first and keeps the PDFs.

## Cross-references between the two documents

LaTeX cannot resolve a reference from one document to another. So the paper
writes `\Sref{tab:s-mcnemar}` for a table of the supplement, and the
supplement writes `\Mref{tab:main}` for a table of the paper. Each prints the
number it reads from `supplement-refs.tex` or `main-refs.tex`. After a change
that renumbers either document, build both, run

    python crossrefs.py

and build both again. `python crossrefs.py --check` reports any number that is
out of date, any label one document cites and the other lacks, and any
supplementary table or figure that the paper does not cite in numbered order.

## Byte for byte

pdfTeX stamps every PDF with the time of the build. It writes that time as the
creation and modification dates, and it seeds the file's ID with it and the
output file's name. Each main file pins all three to the values of the build
kept here, made on 6 November 2026 at 23:25:24, UTC+6. A build at any time, in
any folder and under any output name then gives the same file. Overleaf names
its output `output.pdf`, and that file is the same too.

The SHA-256 of `journal_0421052099.pdf` is

    f279ccaae29f421e358104c62fbc296b7987014f7e1e91a171591f4c3d5ea315

and the SHA-256 of `supplement_0421052099.pdf` is

    b1a8b220b625f683dd9f2ab9321d59a1229ace8cc94b7a6e53ec666708f2f342

To check a build, compare its hashes with those. Use `sha256sum` on Linux,
`shasum -a 256` on macOS, or `certutil -hashfile output.pdf SHA256` on
Windows. Or run

    python verify_build.py

which builds a copy of both documents in a temporary folder, compares the
files, and checks the cross-references.

The bytes also depend on the TeX installation. The PDFs were made with pdfTeX
1.40.29 from TeX Live 2026, with LaTeX 2026-06-01 and the files listed in
`texlive-files.txt`. Another engine writes its own version into the PDF, so
TeX Live 2025, MiKTeX or a later TeX Live gives different bytes even when the
pages are the same. A TeX Live 2026 updated after July 2026 may hold newer
packages. When a build differs, `verify_build.py` names the files that differ
from the list.

## Changing the paper

Edit the sources and rebuild as above. The pinned dates and IDs stay as they
are, so every build of the new version is still reproducible. To give the new
PDFs their own date, change the date in the three places near the top of each
main file, keeping the form `D:YYYYMMDDhhmmss+06'00'`, and build again. Then
the new hashes replace the ones above.
