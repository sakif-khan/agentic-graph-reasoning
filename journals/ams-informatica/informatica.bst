%% informatica.bst -- references as Informatica's LaTeX sample paper lists
%% them (InformaticaPaper.zip, linked from the journal's Guide for Authors),
%% and as the journal prints them in its 2026 issues. For example
%%
%%   Author (year) Title of the paper, \textit{Title of the journal},
%%   Publisher, pp. nn--mm.
%%
%%   Audrin, C. and Audrin, B. (2022) Key factors in digital literacy ...,
%%   Education and Information Technologies, 27(6), pp. 7395--7419.
%%   https://doi.org/10.1007/s10639-021-10832-5
%%
%% Authors are written surname first with initials. Up to three are listed,
%% joined by commas and a final "and". With four or more, the first is
%% followed by "et al.", as in the paper's earlier style. The year follows
%% the authors in parentheses. The title keeps the capitals of the .bib file.
%% The journal, proceedings, or book title is in italics, then the volume,
%% issue, and pages. The entry ends with a full stop. A note, here an arXiv
%% number, follows as its own sentence, and the DOI comes last as a link. An
%% entry with a DOI drops its note. Entries are numbered in the order they
%% are first cited, which the journal's own checklist asks for. The journal
%% does not supply a BibTeX style, so this file was written for the paper
%% from the one written for The Knowledge Engineering Review.

ENTRY
  { address author booktitle doi edition editor howpublished institution
    journal note number organization pages publisher school series title
    type url volume year }
  {}
  { label }

INTEGERS { nameptr namesleft numnames longest.label.width number.label
  multiresult }

STRINGS { s t blk longest.label }

FUNCTION {not}
{ { #0 } { #1 } if$ }

FUNCTION {and}
{ 'skip$ { pop$ #0 } if$ }

FUNCTION {or}
{ { pop$ #1 } 'skip$ if$ }

FUNCTION {emphasize}
{ duplicate$ empty$
    { pop$ "" }
    { "\textit{" swap$ * "}" * }
  if$
}

%% A list of names, as "Surname, I. I., Surname, I. and Surname, I.". Four or
%% more names, or a trailing "and others", give "Surname, I. et al.".
FUNCTION {format.names}
{ 's :=
  s num.names$ 'numnames :=
  numnames #3 >
    { s #1 "{vv~}{ll}{, f.}{, jj}" format.name$ " et~al." * }
    { #1 'nameptr :=
      numnames 'namesleft :=
      { namesleft #0 > }
      { s nameptr "{vv~}{ll}{, f.}{, jj}" format.name$ 't :=
        nameptr #1 >
          { namesleft #1 >
              { ", " * t * }
              { s nameptr "{ll}" format.name$ "others" =
                  { " et~al." * }
                  { " and " * t * }
                if$
              }
            if$
          }
          't
        if$
        nameptr #1 + 'nameptr :=
        namesleft #1 - 'namesleft :=
      }
      while$
    }
  if$
}

%% A missing field becomes an empty string, which a variable can hold.
FUNCTION {field.or.null}
{ duplicate$ empty$
    { pop$ "" }
    'skip$
  if$
}

%% Appends a block to the entry after a comma, or starts the entry with it.
FUNCTION {add.comma}
{ field.or.null 'blk :=
  blk empty$
    'skip$
    { duplicate$ empty$
        { pop$ blk }
        { ", " * blk * }
      if$
    }
  if$
}

%% Appends a block to the entry after a space.
FUNCTION {add.space}
{ field.or.null 'blk :=
  blk empty$
    'skip$
    { duplicate$ empty$
        { pop$ blk }
        { " " * blk * }
      if$
    }
  if$
}

%% Ends the entry's main sentence with a full stop.
FUNCTION {end.sentence}
{ duplicate$ empty$
    'skip$
    { add.period$ }
  if$
}

FUNCTION {n.dashify}
{ 't :=
  ""
  { t empty$ not }
  { t #1 #1 substring$ "-" =
      { t #1 #2 substring$ "--" = not
          { "--" *
            t #2 global.max$ substring$ 't :=
          }
          { { t #1 #1 substring$ "-" = }
              { "-" *
                t #2 global.max$ substring$ 't :=
              }
            while$
          }
        if$
      }
      { t #1 #1 substring$ *
        t #2 global.max$ substring$ 't :=
      }
    if$
  }
  while$
}

%% Whether the pages field holds a range or a list.
FUNCTION {multi.page.check}
{ 't :=
  #0 'multiresult :=
  { multiresult not
    t empty$ not
    and
  }
  { t #1 #1 substring$
    duplicate$ "-" =
    swap$ duplicate$ "," =
    swap$ "+" =
    or or
      { #1 'multiresult := }
      { t #2 global.max$ substring$ 't := }
    if$
  }
  while$
  multiresult
}

%% "Surname, I. and Surname, I. (2022)", or the editors when there is no
%% author.
FUNCTION {format.authors.year}
{ author empty$
    { editor empty$
        { "" }
        { editor format.names " (eds.)" * }
      if$
    }
    { author format.names }
  if$
  year empty$
    'skip$
    { "(" year * ")" * add.space }
  if$
}

FUNCTION {format.pages}
{ pages empty$
    { "" }
    { pages multi.page.check
        { "pp.~" pages n.dashify * }
        { "p.~" pages * }
      if$
    }
  if$
}

%% "27(6)" for a journal's volume and issue.
FUNCTION {format.vol.num}
{ volume empty$
    { "" }
    { volume
      number empty$
        'skip$
        { "(" * number * ")" * }
      if$
    }
  if$
}

FUNCTION {format.edition}
{ edition empty$
    { "" }
    { edition " edn." * }
  if$
}

FUNCTION {format.note}
{ note empty$ doi empty$ not or
    { "" }
    { note add.period$ }
  if$
}

FUNCTION {format.doi}
{ doi empty$
    { url empty$
        { "" }
        { "\url{" url * "}" * }
      if$
    }
    { "\url{https://doi.org/" doi * "}" * }
  if$
}

FUNCTION {output.bibitem}
{ newline$
  "\bibitem{" cite$ * "}" * write$
  newline$
}

FUNCTION {fin.entry}
{ write$
  newline$
}

%% Author (year) Title, \textit{Journal}, 27(6), pp. 1--55.
FUNCTION {article}
{ output.bibitem
  format.authors.year
  title add.space
  journal emphasize add.comma
  format.vol.num add.comma
  format.pages add.comma
  end.sentence
  format.note add.space
  format.doi add.space
  fin.entry
}

%% Author (year) Title, \textit{Proceedings}, vol. 33, Publisher, Location,
%% pp. nn--mm.
FUNCTION {inproceedings}
{ output.bibitem
  format.authors.year
  title add.space
  booktitle emphasize add.comma
  volume empty$
    { "" }
    { "vol.~" volume * }
  if$
  add.comma
  publisher add.comma
  address add.comma
  format.pages add.comma
  end.sentence
  format.note add.space
  format.doi add.space
  fin.entry
}

FUNCTION {conference} { inproceedings }

%% Author (year) \textit{Title of the book}, 2nd edn., Publisher.
FUNCTION {book}
{ output.bibitem
  format.authors.year
  title emphasize add.space
  volume empty$
    { "" }
    { "vol.~" volume * }
  if$
  add.comma
  format.edition add.comma
  publisher add.comma
  address add.comma
  end.sentence
  format.note add.space
  format.doi add.space
  fin.entry
}

%% Author (year) Title, in \textit{Book}, Editor (ed.), Publisher, pp. nn--mm.
FUNCTION {incollection}
{ output.bibitem
  format.authors.year
  title add.space
  booktitle empty$
    { "" }
    { "in " booktitle emphasize * }
  if$
  add.comma
  editor empty$
    { "" }
    { editor format.names
      editor num.names$ #1 >
        { " (eds.)" * }
        { " (ed.)" * }
      if$
    }
  if$
  add.comma
  publisher add.comma
  address add.comma
  format.pages add.comma
  end.sentence
  format.note add.space
  format.doi add.space
  fin.entry
}

FUNCTION {thesis}
{ output.bibitem
  format.authors.year
  title emphasize add.space
  type empty$
    { "Thesis" }
    { type }
  if$
  add.comma
  school add.comma
  address add.comma
  end.sentence
  format.note add.space
  format.doi add.space
  fin.entry
}

FUNCTION {phdthesis} { thesis }

FUNCTION {mastersthesis} { thesis }

FUNCTION {misc}
{ output.bibitem
  format.authors.year
  title add.space
  howpublished add.comma
  institution empty$
    { organization }
    { institution }
  if$
  add.comma
  publisher add.comma
  end.sentence
  format.note add.space
  format.doi add.space
  fin.entry
}

FUNCTION {techreport} { misc }

FUNCTION {manual} { misc }

FUNCTION {unpublished} { misc }

FUNCTION {booklet} { misc }

FUNCTION {inbook} { incollection }

FUNCTION {default.type} { misc }

READ

FUNCTION {initialize.longest.label}
{ "" 'longest.label :=
  #1 'number.label :=
  #0 'longest.label.width :=
}

FUNCTION {longest.label.pass}
{ number.label int.to.str$ 'label :=
  number.label #1 + 'number.label :=
  label width$ longest.label.width >
    { label 'longest.label :=
      label width$ 'longest.label.width :=
    }
    'skip$
  if$
}

EXECUTE {initialize.longest.label}

ITERATE {longest.label.pass}

FUNCTION {begin.bib}
{ preamble$ empty$
    'skip$
    { preamble$ write$ newline$ }
  if$
  "\begin{thebibliography}{" longest.label * "}" * write$
  newline$
}

EXECUTE {begin.bib}

ITERATE {call.type$}

FUNCTION {end.bib}
{ newline$
  "\end{thebibliography}" write$
  newline$
}

EXECUTE {end.bib}
