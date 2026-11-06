# Submission checklist for The Knowledge Engineering Review

The changes this paper needs before it goes to *The Knowledge Engineering
Review* (KER). The rules come from the journal's site,
https://www.maxapress.com/ker, under About the Journal and For Authors, and
from the files in `templates/`. They were read on 6 November 2026.

Tick an item by changing `[ ]` to `[x]`. A number always names the same item,
so a new item takes the next free number.

## Decide first

- [ ] **1. Earlier submission.** The first version of the paper, now in
  `../Knowledge-Based Systems/`, was prepared for Elsevier's
  *Knowledge-Based Systems* or *Information Processing & Management*. If it
  was ever submitted, it must not still be under review. KER takes only work
  that is not under consideration elsewhere.
- [x] **2. Public copies.** The thesis and this paper are public on GitHub.
  KER rejects a manuscript whose similarity to existing text passes 15%,
  references excluded, even when the overlap is with the authors' own work.
  It also says that distribution on the internet may count as prior
  publication. Preprints on servers such as arXiv are accepted. Decide what
  stays public, and name the thesis in the cover letter.
  *Found on 6 November 2026.* GitHub sets visibility for a whole repository, so
  making it private hides the code together with the thesis and the paper. The
  department's website already shows the thesis abstract, from the seminar of
  29 August 2026. The repository also tracks four other authors' papers in
  `thesis_templates/references/`. *Decided on 6 November 2026.* The code and
  run records are public on Zenodo (item 19), and that record holds no thesis,
  paper, slides or poster. The paper cites Zenodo, not GitHub, so it does not
  depend on the repository's visibility. The cover letter names the thesis.
- [ ] **3. AI use.** The journal allows AI help in writing only to improve
  readability and language. Every use must be disclosed, whether in writing,
  data analysis or figures, with the tool, its version or date of use, and
  the purpose. The current statement says that Claude drafted and revised the
  prose. Settle this with the supervisor before item 18.

## Content and structure

- [x] **4. Length.** Cut the body from about 13,700 words to the 6,500 the
  journal gives as guidance for a research article. The count leaves out the
  abstract, references, tables, figures and captions. Move detail to the
  supplementary file. *Done on 6 November 2026.* The main text prints at
  6,479 words, counted as a word processor counts and with all the closing
  statements of items 15 to 20 included. That leaves 21 words for the DOI of
  item 19. The detail is in `supplement_0421052099.tex`.
- [x] **5. Tables and figures.** Keep at most 8 tables and figures in the
  main text. It now has 23 floats, which are 17 tables, 4 figures and 2
  algorithms. The rest go to the supplementary file. *Done.* The paper keeps
  5 tables and 3 figures. The other 12 tables, the accuracy-cost figure and
  both algorithms are in the supplement as Tables S1 to S12, Figure S1, and
  Algorithms S1 and S2, numbered in the order the paper cites them.
- [x] **6. Sections.** Regroup the body into the template's sections. The
  Introduction takes in Related Work as its literature review. Materials and
  methods takes the environment, the framework and the setup. Results takes
  in the error analysis. The Discussion keeps the threats to validity, and
  Conclusions closes the body. *Done.* The headings keep Title Case until
  item 14.
- [x] **7. Introduction.** Take the results out of the Introduction. These
  are the paragraph that opens "The headline results are these" and the
  findings in contributions 3 and 4. The journal says the Introduction must
  not contain results or conclusions. Then update the paragraph that outlines
  the paper. *Done.*
- [x] **8. Statistical analysis.** Give the methods a subsection named
  Statistical analysis. The bootstrap intervals and the exact McNemar tests
  now sit under Metrics. *Done, as Section 2.9.*
- [x] **9. Models.** Name the maker of every model the method uses. OpenAI
  makes gpt-5.4-mini-2026-03-17, which also serves as the judge. Give the
  source of all-MiniLM-L6-v2 too. The journal asks for the name, version and
  maker of any AI tool in the research. *Done in Section 2.6 and in the
  supplement.*
- [x] **10. Discussion.** Do not restate the results. Recall them only where
  they answer a research question. *Done.*

## Front matter

- [x] **11. Abstract.** Remove the abbreviations AGR, API and Hits@1. WebQSP
  is the dataset's own name, so it can stay. Keep the abstract unstructured
  and free of references. The journal allows 250 words, and the paper keeps
  to 200. *Done.* The abstract names Agentic Graph Reasoning in full. It says
  deterministic tools for the tool API, and accuracy for Hits@1, as the book
  also does. It has 199 words. If an editor reads WebQSP as an abbreviation,
  the dataset's full name is WebQuestionsSP.
- [x] **12. Title page.** Add the postcode to the affiliation. Give the
  corresponding author's institutional email in place of the Gmail address.
  *Done in both documents.* The affiliation reads Dhaka-1000, and the note
  names Md. Sakif Khan with `0421052099@grad.cse.buet.ac.bd`.
- [x] **13. Keywords.** Separate the keywords with semicolons, capitalise the
  first letter of each, and end without a full stop. *Done, in the PDF's
  metadata too.*
- [x] **14. Headings.** Use sentence case for every heading and italics for
  third-level headings. No full stop follows a heading number. *Done for all
  52 headings of the paper and the supplement.* Names keep their capitals, as
  in Think-on-Graph and the Structural Verification Layer. Neither document
  has a third-level heading, but `preamble.tex` now sets one in italics.

## Closing statements

- [x] **15. Order.** Place the closing statements after the Conclusions. They
  run Electronic supplementary information, Author contributions,
  Acknowledgments, Ethical statement, Conflict of interest and Data
  availability, with the References last. The template marks the ethical
  statement optional, but its text says a manuscript without one is
  returned, and it holds the disclosure of AI use. *Done.* The statements are
  Sections 6 to 11 and the References Section 12, numbered as the template
  lists them. The ethical statement says the data are published public
  datasets, so no approval was needed. The template also asks for the
  supplementary paragraph just before the References. Its list of twelve
  sections puts it at 6, and the paper follows the list.
- [x] **16. Author contributions.** Write each name as surname and initials,
  as in Khan MS and Sharmin S. Keep the journal's set wording. *Done.*
- [x] **17. Acknowledgments.** Use the journal's sentence for unfunded work
  as it stands. It reads "This research did not receive any specific grant
  from funding agencies in the public, commercial, or not-for-profit
  sectors." *Done.* The disclosure of AI use moved to the ethical statement.
- [x] **18. AI statement.** Write the disclosure in the journal's template
  wording once item 3 is settled. It names the tool, its version or date of
  use and the purpose, and it says that the authors take responsibility for
  the content. *Done on 6 November 2026, before item 3, at the first
  author's word.* It names Anthropic's Claude, July to November 2026, for
  drafting and revising the prose, helping to write the analysis scripts,
  and drawing the figures. The dates span the repository's history, from its
  first commit on 7 July 2026. Revise the statement if item 3 settles
  otherwise. The journal's extra rules for AI-assisted figures are written
  for image tools. The figures are drawn in TikZ from code, so the statement
  adds no figure block. Raise that with the supervisor too.
- [x] **19. Data availability.** Archive the code and the run records in a
  repository that issues a DOI, such as Zenodo, and cite that. The journal
  does not accept data kept only on the authors' own pages. The statement
  now uses the template's wording for data derived from public resources,
  with the GitHub link. It still needs the DOI. Zenodo can reserve a DOI for
  a draft deposit before it is published. The thesis, the paper, the slides and
  the poster should stay out of the archive. The code, results and tests alone
  come to 277 files and about 52 MB, which fits one Zenodo upload. *Done on 6
  November 2026.* The record is https://doi.org/10.5281/zenodo.24015660, version
  1.0.0, under the MIT licence, with one file, `agr-code-v1.0.0.zip`. Its
  concept DOI, which always points to the latest version, is
  10.5281/zenodo.24015659. Data availability now cites the record in place of
  the GitHub link. The main text stays at 6,479 words.
- [x] **20. Supplementary file.** Add a short paragraph headed Electronic
  supplementary information that names the supplementary PDF. Upload that
  PDF as a separate file. *Done.* Section 6 names
  `supplement_0421052099.pdf` and lists what it holds. With it and the other
  statements, the main text prints at 6,479 words.

## References

- [x] **21. Style.** Change from IEEE style to the journal's. An entry reads
  like `Sun Q, Csorba T, et al. 2013. Title. Journal 340:619–621`, with the
  DOI at the end. The journal supplies only an EndNote style, so BibTeX needs
  a custom `.bst`. *Done on 6 November 2026.* `ker.bst` replaces
  `IEEEtran.bst`. An entry now reads `Huang L, Yu W, Ma W, Zhong W, Feng Z,
  et al. 2025. Title. ACM Transactions on Information Systems 43(2):1–55.
  https://doi.org/10.1145/3703155`, with the journal in italics. A
  proceedings reads `Proc. 2020 Conference on Empirical Methods in Natural
  Language Processing. pp. 6769–6781.` Entries are numbered `[1].` and so on,
  in order of first citation, as the LaTeX template numbers them. The
  template's text asks for shortened page ranges, as in 100–9, but its own
  examples give them in full, and so does the paper.
- [x] **22. Authors and DOIs.** For six or more authors, list the first five
  and then "et al.". The current style prints "et al." after the first author
  once there are more than three. The `.bib` already holds the full lists.
  Add a DOI wherever one exists. *Done.* 21 of the 28 cited works now carry a
  DOI, each matched in Crossref or DataCite by title, author list and year.
  The NeurIPS 2023 and 2024 papers have DOIs from their Curran Associates
  proceedings, and the arXiv-only works have arXiv's DOIs. The ICLR and ICML
  papers, the NeurIPS 2020 paper and Pearl's 1984 book have none, so the ICLR
  and ICML entries keep their arXiv numbers. The check also found two errors
  in the `.bib`. Generate-on-Graph lacked its author Guang Liu, and StructGPT's
  title says "Large Language Model", singular. Both are fixed, and four
  missing page ranges are added.
- [x] **23. Citations.** Cite a list as [2, 3] and a range as [4–7]. *Done,
  with the cite package's space option.*

## Tables and figures

- [x] **24. Placement.** Place each table and figure after its first mention,
  on the same page or the next. Captions go above tables and below figures.
  *Done.* Each float follows the paragraph that first cites it, and the
  flafter package stops it rising above that point. A check of the PDFs finds
  all 8 floats of the paper and all 15 of the supplement on the page of their
  first mention in the text or on the next. Captions were already above
  tables and below figures.
- [x] **25. Figure lettering.** Set lettering in Times New Roman, not bold,
  at 8 to 10 pt at the printed size. Lines must be at least 0.4 pt. Label
  panels a, b and c, and cite them as Figure 1a. *Done.* The PDFs' fonts show
  every figure lettered in Times at 8 pt to 10 pt, with nothing bold, sans or
  typewriter. Tick numbers print as Times text rather than maths. The
  thinnest line is 0.4 pt. Figure 3 and Figure S1 have two panels each,
  lettered a and b, and the text cites Figure 3b. The two generated figures
  were edited after generation, and their headers say so.
- [x] **26. Tables.** Use no vertical rules and no shading. The tables have
  none now. Explain any bold entry in the caption. *Done.* Four captions now
  say what the bold marks. In Table 1 it is each dataset's best value, in
  Table 4 the one significant ablation, in Table S8 the frozen configuration,
  and in Table S12 the best scores of each stratum. Table S12's bold followed
  no rule before. It now follows that one, which adds Vector-RAG's 0.82 and
  two F1 cells.

## The submission file

- [x] **27. Layout.** Build the manuscript in the journal's single-column
  12 pt template, with continuous line numbers and page numbers. Submit one
  file of at most 20 MB, with the tables and figures in the text. *Done.*
  Both documents follow `templates/Latex Format.tex`, in 12 pt on A4 in one
  column with 1 in margins and the template's section heads, with line and
  page numbers throughout. The title page adds the running title "Graph
  navigation and claim verification", which the LaTeX template asks for. The
  main text starts on page 2, as in the template. Tables 1 and 4 are stacked
  by dataset to fit one column. The paper is 18 pages and 0.25 MB, and the
  supplement 23 pages. The site also suggests appending supplementary
  material after the References in a first submission. The submission system
  joins the uploaded files into one PDF for review anyway.

## Cover letter and submission form

- [ ] **28. Cover letter.** Give the title and say that this is an original
  submission. Add 3 to 5 highlight sentences. State that all authors agree,
  and that the work is not published or under review elsewhere, naming the
  thesis. Declare any reproduced figure or table, though none was found. Say
  whether the word counts meet the limits, and add the conflict-of-interest
  statement. *Drafted* in `submission/cover_letter.txt`, dated 7 November 2026,
  with each paragraph on one line, because the site has a rich text editor and
  no upload. Change the date if you submit on another day. It stays unticked
  until item 1 is settled.
- [ ] **29. ScholarOne.** Enter both authors in the manuscript's order, with
  institutions, addresses and official emails. Dr. Sharmin receives a
  confirmation email and must approve the submission. *Under way.* The account
  was made with a personal email, and the institutional one is added as the
  second. Make the institutional one the primary, since the site wants official
  addresses and the proofs go to the primary one. The form's Special Collection
  question has no matching collection, so choose N/A.
- [ ] **30. Fee waiver.** Ask for the waiver for Least Developed Countries in
  the submission form. The journal asks for the request at the point of
  submission. The fee is US$2,750, due on acceptance.

## After review

- [ ] **31. Revision and acceptance.** A revision needs a rebuttal letter, a
  marked-up manuscript and a clean one. The journal asks for the marked-up
  copy in Word. Figures then go as separate files at 300 dpi, or 600 dpi for
  line art. Proofs are due within 3 days of acceptance, and the License to
  Publish must be signed. A template for the rebuttal letter is in
  `submission/rebuttal_template.md`. The site says its LaTeX template must not
  be used for revised manuscripts, so the marked-up and clean copies of a
  revision have to be Word files. Each figure and table also goes as an
  individual file, and the tables must be editable.

## Housekeeping

- [x] **32. Reproducible build.** After the change of template, re-pin the
  PDF's date, update the hash in README.md and regenerate texlive-files.txt.
  The folder then still rebuilds byte for byte. *Done on 6 November 2026.*
  Both PDFs are pinned to 23:25:24, README.md has their hashes, and
  texlive-files.txt lists the 254 files the new layout reads.
  `verify_build.py` reproduces both byte for byte.
