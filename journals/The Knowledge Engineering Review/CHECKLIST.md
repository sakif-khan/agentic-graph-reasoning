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
- [ ] **2. Public copies.** The thesis and this paper are public on GitHub.
  KER rejects a manuscript whose similarity to existing text passes 15%,
  references excluded, even when the overlap is with the authors' own work.
  It also says that distribution on the internet may count as prior
  publication. Preprints on servers such as arXiv are accepted. Decide what
  stays public, and name the thesis in the cover letter.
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
  6,396 words, counted as a word processor counts and with the closing
  statements included. The detail is in `supplement_0421052099.tex`.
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

- [ ] **11. Abstract.** Remove the abbreviations AGR, API and Hits@1. WebQSP
  is the dataset's own name, so it can stay. Keep the abstract unstructured
  and free of references. The journal allows 250 words, and the paper keeps
  to 200.
- [ ] **12. Title page.** Add the postcode to the affiliation. Give the
  corresponding author's institutional email in place of the Gmail address.
- [ ] **13. Keywords.** Separate the keywords with semicolons, capitalise the
  first letter of each, and end without a full stop.
- [ ] **14. Headings.** Use sentence case for every heading and italics for
  third-level headings. No full stop follows a heading number.

## Closing statements

- [ ] **15. Order.** Place the closing statements after the Conclusions. They
  run Electronic supplementary information, Author contributions,
  Acknowledgments, Conflict of interest and Data availability, with the
  References last. The ethical statement is optional and does not apply.
- [ ] **16. Author contributions.** Write each name as surname and initials,
  as in Khan MS and Sharmin S. Keep the journal's set wording.
- [ ] **17. Acknowledgments.** Use the journal's sentence for unfunded work
  as it stands. It reads "This research did not receive any specific grant
  from funding agencies in the public, commercial, or not-for-profit
  sectors."
- [ ] **18. AI statement.** Write the disclosure in the journal's template
  wording once item 3 is settled. It names the tool, its version or date of
  use and the purpose, and it says that the authors take responsibility for
  the content.
- [ ] **19. Data availability.** Archive the code and the run records in a
  repository that issues a DOI, such as Zenodo, and cite that. The journal
  does not accept data kept only on the authors' own pages.
- [ ] **20. Supplementary file.** Add a short paragraph headed Electronic
  supplementary information that names the supplementary PDF. Upload that
  PDF as a separate file. The supplement now exists as
  `supplement_0421052099.pdf`. The paragraph is still to write, and its words
  count towards item 4.

## References

- [ ] **21. Style.** Change from IEEE style to the journal's. An entry reads
  like `Sun Q, Csorba T, et al. 2013. Title. Journal 340:619–621`, with the
  DOI at the end. The journal supplies only an EndNote style, so BibTeX needs
  a custom `.bst`.
- [ ] **22. Authors and DOIs.** For six or more authors, list the first five
  and then "et al.". The current style prints "et al." after the first author
  once there are more than three. The `.bib` already holds the full lists.
  Add a DOI wherever one exists.
- [ ] **23. Citations.** Cite a list as [2, 3] and a range as [4–7].

## Tables and figures

- [ ] **24. Placement.** Place each table and figure after its first mention,
  on the same page or the next. Captions go above tables and below figures.
- [ ] **25. Figure lettering.** Set lettering in Times New Roman, not bold,
  at 8 to 10 pt at the printed size. Lines must be at least 0.4 pt. Label
  panels a, b and c, and cite them as Figure 1a.
- [ ] **26. Tables.** Use no vertical rules and no shading. The tables have
  none now. Explain any bold entry in the caption.

## The submission file

- [ ] **27. Layout.** Build the manuscript in the journal's single-column
  12 pt template, with continuous line numbers and page numbers. Submit one
  file of at most 20 MB, with the tables and figures in the text.

## Cover letter and submission form

- [ ] **28. Cover letter.** Give the title and say that this is an original
  submission. Add 3 to 5 highlight sentences. State that all authors agree,
  and that the work is not published or under review elsewhere, naming the
  thesis. Declare any reproduced figure or table, though none was found. Say
  whether the word counts meet the limits, and add the conflict-of-interest
  statement.
- [ ] **29. ScholarOne.** Enter both authors in the manuscript's order, with
  institutions, addresses and official emails. Dr. Sharmin receives a
  confirmation email and must approve the submission.
- [ ] **30. Fee waiver.** Ask for the waiver for Least Developed Countries in
  the submission form. The journal asks for the request at the point of
  submission. The fee is US$2,750, due on acceptance.

## After review

- [ ] **31. Revision and acceptance.** A revision needs a rebuttal letter, a
  marked-up manuscript and a clean one. The journal asks for the marked-up
  copy in Word. Figures then go as separate files at 300 dpi, or 600 dpi for
  line art. Proofs are due within 3 days of acceptance, and the License to
  Publish must be signed.

## Housekeeping

- [ ] **32. Reproducible build.** After the change of template, re-pin the
  PDF's date, update the hash in README.md and regenerate texlive-files.txt.
  The folder then still rebuilds byte for byte.
