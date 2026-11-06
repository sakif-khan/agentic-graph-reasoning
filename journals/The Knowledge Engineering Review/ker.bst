%% ker.bst -- references as Maximum Academic Press's manuscript template for
%% The Knowledge Engineering Review lists them (templates/Latex Format.tex
%% and templates/MAP_Manuscript_Submission_Template.docx). For example
%%
%%   Sun Q, Csorba T, Skourti-Stathaki K, Proudfoot NJ, Dean C, et al. 2013.
%%   R-loop stabilization represses antisense transcription at the
%%   Arabidopsis FLC locus. \textit{Science} 340:619--621.
%%   https://doi.org/10.xxxx
%%
%% Authors are written surname first with initials and no full stops, five at
%% most. With six or more, the first five are followed by "et al.". The year
%% follows the authors. The journal or proceedings is in italics, then the
%% volume, issue, and pages. The DOI comes last, as a link. An entry with a
%% DOI drops its note, which here only ever gives an arXiv number. Entries are
%% numbered in the order they are first cited. The journal supplies only an
%% EndNote style, so this file was written for the paper.

ENTRY
  { address author booktitle doi edition editor howpublished institution
    journal note number organization pages publisher school series title
    type url volume year }
  {}
  { label }

INTEGERS { nameptr namesleft numnames longest.label.width number.label }

STRINGS { s t u z blk longest.label }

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

%% Deletes every full stop from the string, for initials such as "J.".
FUNCTION {remove.dots}
{ 'z :=
  ""
  { z empty$ not }
  { z #1 #1 substring$
    z #2 global.max$ substring$ 'z :=
    duplicate$ "." =
      'pop$
      { * }
    if$
  }
  while$
}

%% Deletes full stops and hyphens, which leaves bare initials: "J.-R." -> "JR".
FUNCTION {bare.initials}
{ 'z :=
  ""
  { z empty$ not }
  { z #1 #1 substring$
    z #2 global.max$ substring$ 'z :=
    duplicate$ duplicate$ "." = swap$ "-" = or
      'pop$
      { * }
    if$
  }
  while$
}

%% One name, as "Surname AB" or "van der Surname AB Jr". Initials are capitals
%% even where a given name is not, so "Wen-tau" gives "WT".
FUNCTION {format.one.name}
{ 'nameptr :=
  's :=
  s nameptr "{vv~}{ll}" format.name$ 't :=
  s nameptr "{f{}}" format.name$ bare.initials "u" change.case$ 'u :=
  u empty$
    'skip$
    { t " " * u * 't := }
  if$
  s nameptr "{jj}" format.name$ 'u :=
  u empty$
    'skip$
    { t " " * u * 't := }
  if$
  t
}

%% A list of names: all of them if there are five or fewer, otherwise the
%% first five and "et al.". A trailing "and others" also reads "et al.".
FUNCTION {format.names}
{ 's :=
  s num.names$ 'numnames :=
  numnames #5 >
    { #5 'namesleft := }
    { numnames 'namesleft := }
  if$
  #1 'nameptr :=
  ""
  { namesleft #0 > }
  { s nameptr "{ll}" format.name$ "others" =
      { numnames #5 >
          'skip$
          { ", et al." * }
        if$
      }
      { nameptr #1 >
          { ", " * }
          'skip$
        if$
        s nameptr format.one.name *
      }
    if$
    nameptr #1 + 'nameptr :=
    namesleft #1 - 'namesleft :=
  }
  while$
  numnames #5 >
    { ", et al." * }
    'skip$
  if$
}

%% Appends a block to the entry, with one space before it.
FUNCTION {add.block}
{ 'blk :=
  blk empty$
    'skip$
    { duplicate$ empty$
        { pop$ blk }
        { " " * blk * }
      if$
    }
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

FUNCTION {format.authors}
{ author empty$
    { editor empty$
        { "" }
        { editor format.names " (Eds.)" * add.period$ }
      if$
    }
    { author format.names add.period$ }
  if$
}

FUNCTION {format.year}
{ year empty$
    { "" }
    { year add.period$ }
  if$
}

FUNCTION {format.title}
{ title empty$
    { "" }
    { title "t" change.case$ add.period$ }
  if$
}

%% "Journal 43(2):1--55." with the journal in italics.
FUNCTION {format.journal}
{ journal emphasize
  volume empty$
    'skip$
    { " " * volume *
      number empty$
        'skip$
        { "(" * number * ")" * }
      if$
    }
  if$
  pages empty$
    'skip$
    { volume empty$
        { ", pp. " * pages n.dashify * }
        { ":" * pages n.dashify * }
      if$
    }
  if$
  duplicate$ empty$
    'skip$
    { add.period$ }
  if$
}

%% A proceedings named in its own words: "Proceedings of the X" becomes
%% "Proc. X", as in the template, and a name without "Proceedings" gains
%% "Proc.", except a Findings volume, which is named as it is.
FUNCTION {proc.name}
{ 't :=
  t #1 #19 substring$ "Proceedings of the " =
    { "Proc. " t #20 global.max$ substring$ * }
    { t #1 #15 substring$ "Proceedings of " =
        { "Proc. " t #16 global.max$ substring$ * }
        { t #1 #8 substring$ "Findings" =
            { t }
            { "Proc. " t * }
          if$
        }
      if$
    }
  if$
}

%% "\textit{Proc. Name, Place.}" with the full stop inside the italics, as in
%% the template.
FUNCTION {format.proc}
{ booktitle empty$
    { "" }
    { booktitle proc.name
      address empty$
        'skip$
        { ", " * address * }
      if$
      add.period$ emphasize
    }
  if$
}

%% A proceedings that is a numbered series, such as Advances in Neural
%% Information Processing Systems, is cited like a journal.
FUNCTION {format.series.volume}
{ booktitle emphasize
  " " * volume *
  pages empty$
    'skip$
    { ":" * pages n.dashify * }
  if$
  add.period$
}

FUNCTION {format.publisher}
{ publisher empty$
    { "" }
    { address empty$
        { publisher }
        { address ": " * publisher * }
      if$
      add.period$
    }
  if$
}

FUNCTION {format.pages}
{ pages empty$
    { "" }
    { "pp. " pages n.dashify * add.period$ }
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

FUNCTION {article}
{ output.bibitem
  ""
  format.authors add.block
  format.year add.block
  format.title add.block
  format.journal add.block
  format.note add.block
  format.doi add.block
  fin.entry
}

FUNCTION {inproceedings}
{ output.bibitem
  ""
  format.authors add.block
  format.year add.block
  format.title add.block
  volume empty$
    { format.proc add.block
      format.publisher add.block
      format.pages add.block
    }
    { format.series.volume add.block }
  if$
  format.note add.block
  format.doi add.block
  fin.entry
}

FUNCTION {conference} { inproceedings }

FUNCTION {book}
{ output.bibitem
  ""
  format.authors add.block
  format.year add.block
  title empty$
    { "" }
    { title "t" change.case$ add.period$ emphasize }
  if$
  add.block
  volume empty$
    { "" }
    { "Vol. " volume * add.period$ }
  if$
  add.block
  format.publisher add.block
  format.note add.block
  format.doi add.block
  fin.entry
}

FUNCTION {incollection}
{ output.bibitem
  ""
  format.authors add.block
  format.year add.block
  format.title add.block
  booktitle empty$
    { "" }
    { "In " booktitle emphasize *
      editor empty$
        'skip$
        { editor num.names$ #1 >
            { ", eds. " * }
            { ", ed. " * }
          if$
          editor format.names *
        }
      if$
      add.period$
    }
  if$
  add.block
  format.publisher add.block
  format.pages add.block
  format.doi add.block
  fin.entry
}

FUNCTION {thesis}
{ output.bibitem
  ""
  format.authors add.block
  format.year add.block
  title empty$
    { "" }
    { title "t" change.case$ add.period$ emphasize }
  if$
  add.block
  "Thesis." add.block
  school empty$
    { "" }
    { address empty$
        { school }
        { school ", " * address * }
      if$
      add.period$
    }
  if$
  add.block
  format.doi add.block
  fin.entry
}

FUNCTION {phdthesis} { thesis }

FUNCTION {mastersthesis} { thesis }

FUNCTION {misc}
{ output.bibitem
  ""
  format.authors add.block
  format.year add.block
  format.title add.block
  howpublished empty$
    { "" }
    { howpublished add.period$ }
  if$
  add.block
  institution empty$
    { organization empty$
        { "" }
        { organization add.period$ }
      if$
    }
    { institution add.period$ }
  if$
  add.block
  format.note add.block
  format.doi add.block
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
