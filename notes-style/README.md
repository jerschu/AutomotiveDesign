# notes-style — shared formatting for every notes book

One style library drives all three books. Fix or restyle something here
once and every book picks it up on the next build.

| Book | Main file | Style path |
|---|---|---|
| The Engineer's Guide (undergrad) | `Engineer_s_Guide/main.tex` | `../notes-style` |
| Graduate Notes: Statistics (Part I) and Linear Control Systems (Part II) | `Engineers_Guide_return_of_the_engineer/main.tex` | `../notes-style` |
| Automotive Design | `AutomotiveDevelopement/main.tex` | `../notes-style` |

The former standalone `GRAD NOTES` books were merged into the graduate notes
and archived in `_archive/GRAD NOTES`. Edit the chapters under
`Engineers_Guide_return_of_the_engineer/` only.

## Using it in a book

Every `main.tex` starts the same way; only the relative path changes:

```latex
\def\NotesStyleDir{../notes-style}       % path from main.tex to this folder
\documentclass[12pt]{article}
\usepackage[glossary]{\NotesStyleDir/notesstyle}   % drop [glossary] if the book has none
\BookCover[...]                          % in the body: cover + title page
```

After that a book only keeps what is truly its own: the cover keys, glossary
entry files, `\title`/`\author`, and the part list. A starting point is in
`book-template/main.tex`.

**Nothing else belongs in a `main.tex`.** Colours, `\tikzset` styles and
lengths go in the library (`colors.tex`, `tikz_styles.tex`, `notesstyle.sty`),
so the three books cannot drift apart. `build.ps1` fails if a `main.tex`
defines a style itself.

### Cover

Every book draws its cover with the same command, so the three are one set (the
Automotive replaces the drawn page with a hand-drawn one -- see the end of this
section):

```latex
\BookCover[art=mech]                                  % mech | auto | controls
\BookCover[art=auto, title={AUTOMOTIVE DESIGN}]
\BookCover[title={AUTOMOTIVE DESIGN}]                 % type only, no photographs
\BookCover[image={cover.png}]                         % full-bleed picture instead
\BookCover[..., notitlepage]                          % cover only
```

The command clears the cover page and restores the margins itself, then sets
the standard title page from `\title`/`\author`/`\date` (`notitlepage` skips it;
one cover per book, so a second cover in the same file gets no title page).
The page is warm paper
in three parts, top to bottom: a full-width photograph bled off the top, a solid
ink band holding the title, rule, subtitle and author, and a pile of fourteen
overlapping photographic prints over the lower page -- different sizes (4.7 to
10.9 cm wide), angles from -27 to +26 degrees, packed so the paper only shows
in slivers, running under the band and off the page edges.

The photographs live in `covers/art/` and are produced by
`python covers/art/make-covers.py`, which crops each shot to the print it
becomes and maps it to a two-ink duotone (navy shadow, paper highlight), so the
three covers share one palette whatever the raw photographs looked like. A new
book adds its shots and card table there, then one line in
`\notes@cover@artwork`.

Cover colours are `coverPaper`, `coverInk`, `coverOxide` and `coverPaperDim` in
`colors.tex`. The band is measured from its contents, so a one-line and a
three-line title both sit centred with the same padding. Line breaks in a title
(`\\` or `\\[..]`) are accepted and set at the band's left margin.

After regenerating the photographs, delete each book's `main.memo.dir`: the
cover picture is cached and would otherwise keep the old files.

One book can also carry a cover drawn by hand. The Automotive cover is
`AutomotiveDevelopement/drawing-1.svg`, an Inkscape page at exactly 8.5 x 11 in;

```
python notes-style/covers/drawings/render.py \
    AutomotiveDevelopement/drawing-1.svg notes-style/covers/drawings/auto-cover.jpg
```

renders it at 300 dpi (2550 x 3300, JPEG quality 95) through headless Chrome or
Edge, and the book prints it full-page with `\BookCover[image=...]`, which skips
the drawn band and prints. Re-render and delete that book's `main.memo.dir`
after editing the drawing. The drawn title is part of the picture, so keep it
and the `title=` key -- which feeds the title page -- saying the same thing.

### Options

| Option | Effect |
|---|---|
| `glossary` | Loads glossaries-extra, the shared glossary layout, `\CourseGlossaryEntry`, `\FinalizeCourseGlossaries` and `\printbookglossary[Title]` |
| `bib` | Loads biblatex (biber backend). The book adds `\addbibresource{...}` and `\printbookbibliography`; `build.ps1` runs biber automatically |
| `nologo` | Leaves the JS logo out of the footer |

### Glossaries

Every book has a glossary. Each course or part folder has its own
`glossary.tex` holding only entries:

```latex
\CourseGlossaryEntry{Calculus 3}{level-curve}{name={level curve},
    description={...}, seealso={contour-plot}}
```

The first argument is the course or part title as it appears in the book.
Keys are lowercase, hyphenated, singular term names without a course prefix,
so the same term in two courses merges into one entry (first definition wins)
and lists every course under "Course(s)". `main.tex` inputs every
`<Course>/glossary` in the preamble, calls `\FinalizeCourseGlossaries`, and
ends the book with `\printbookglossary[Combined Glossary]`.

Link a term with `\gls{key}` where it is defined. Don't put `\gls` in
headings, captions, box titles or math.

## What lives where

| File | Contents |
|---|---|
| `notesstyle.sty` | Entry point. Fonts, page layout, packages, numbering, listings, note/example boxes, header/footer, hyperref, glossary option, `\BookCover` |
| `colors.tex` | Palette `col1`–`col7`, `colg`, plus box roles `col_note`, `col_ex`, `col_base`, `col_dev` and the cover colours `coverPaper`, `coverInk`, `coverOxide`, `coverPaperDim` |
| `cover.tex` | `\BookCover[key=value]`: the one cover page for every book (paper, photograph, ink band, prints), plus the optional standard title page |
| `covers/drawings/` | Hand-drawn covers: `auto-cover.jpg`, the 300 dpi render a book includes with `image=`, and `render.py`, which re-renders an Inkscape page at Letter size |
| `cover-art.tex` | The cover photographs: `\coverprint`, `\CoverHero`, and `\input` of the generated card table |
| `covers/art/` | Raw shots in `src/`, the duotoned JPEGs the covers include, `make-covers.py` that produces them, and the `scenes.tex` it writes |
| `tikz_styles.tex` | Figure hub: line weights, arrowheads, semantic colours. Inputs `tikz_mechanics`, `tikz_circuits`, `tikz_controls`, `tikz_plots`, `tikz_elements`, `tikz_elements_systems` |
| `Thermo_styles.tex` | Thermodynamic components and flowchart blocks |
| `ELEMENTS.md` | Catalogue of every reusable figure element |
| `JS.png` | Footer logo |

## Writing content

```latex
\begin{note}[Optional title] ... \end{note}
\begin{example}[Optional title] ... \end{example}   % "Example 3.2: title"
\begin{lstlisting}[style=Matlab] ... \end{lstlisting}  % also C, Python
\begin{lstlisting}[style=matlaboutput] ... \end{lstlisting}
\outputtext{result}   \autorefequation{eq:label}   \eqcell{math}
\statstopic{Title}{label}
\begin{derivation}[Optional title] ... \end{derivation}  % purple, unnumbered
\begin{examplecont}[Title] ... \end{examplecont}  % "Example 3.2 (cont.)"
```

### Figures and tables

Use the width presets instead of hard-coded sizes:

| Preset | Width |
|---|---|
| `\FigureSmallWidth` / `\TableSmallWidth` | 0.50 / 0.5 `\linewidth` |
| `\FigureMediumWidth` / `\TableMediumWidth` | 0.75 / 0.8 `\linewidth` |
| `\FigureLargeWidth` / `\TableLargeWidth` | `\linewidth` |

```latex
\begin{figure}[H]
    \centering
    \includegraphics[width=\FigureMediumWidth]{Course/figures/pic.png}
    \caption{...}\label{fig:...}
\end{figure}

\begin{ScaledTikz}[\FigureLargeWidth][tikz options] ... \end{ScaledTikz}

\begin{tabularx}{\TableMediumWidth}{@{}LYT@{}}\toprule ... \bottomrule\end{tabularx}
```

Column types: `Y` centred, `T` ragged right and `U` ragged left (all
stretching X columns), `L` centred fixed, `Z{w}` centred fixed width `w`.
End a row with `\TableRowSpace` to add space after tall math. Side-by-side
images keep their minipage widths and use `width=\linewidth` inside.

Figures and tables are always placed here (`[H]`), and captions read
**Figure 1:** with a bold label.

### Plots from data

Plots are drawn with pgfplots from data files, not PNGs. Put the generator next
to the figure as `figures/<name>.py` (numpy/scipy, with a docstring). It writes
`<name>.dat` with a header row, and the tex reads it with
`\addplot table[x=t,y=y]{Course/figures/<name>.dat};`. Rerun the script only
when the data should change.

A box stays whole on one page and moves to the next page if needed. Only a
box taller than 90% of the page breaks across pages. This applies to every box
in all three books (`note`, `example`, `examplecont`, `derivation`) and to the
thin black frame around code listings, including `lstlisting` inside a box.

## Building

`latexmk` needs Perl, which isn't installed, so use the build script from the
`notes` folder. The normal build is `.\build.ps1 -Parallel`, which builds all
three books at the same time; use the other switches only when they are needed.

```powershell
.\build.ps1 -Parallel       # normal build: all three books at once
.\build.ps1                 # all three books, one after another
.\build.ps1 Grad            # one book (EG, Grad or Auto)
```

`-Passes` (3 by default) is a maximum, not a count -- except that a pass which
had to draw diagrams is followed by one more, because the PDF it wrote still
carries those pictures as loose pages and the next pass uses the extracted
copies instead. After every pass the script hashes everything the next pass
reads back -- `main.aux` and every part `.aux`, `main.toc`, `.lof`/`.lot`,
`.out`, `.bbl`/`.bcf`, the index `.ind` and the glossary files -- and stops as
soon as a pass left all of it unchanged and drew no new diagrams: the next
pass could only repeat the same work and write the same PDF. A first build,
or an edit that moves later pages, still needs two or three passes; an edit
that moves nothing finishes in one. With the diagram cache filled, the
Engineer's Guide takes

| Changed since the last build | Passes | Time |
|---|---|---|
| nothing | 1 | 45-135 s |
| text that shifts later pages | 2 | 100 s |
| `.aux`/`.toc` deleted | 3 | 130 s |
| diagram cache cleared (redraws ~970 pictures) | 2 | 300 s |
| `-Fast` (diagrams skipped) | 2 at most | 73 s |

All three books together take about 105 s one after another, or about 50 s
with `-Parallel` -- which is why it is the default. The pass count is what the
script controls; the seconds move
with disk and antivirus load, so read them as typical rather than exact. The
cache row is the one to remember: `-ClearCache` redraws every picture and takes
about five minutes, so only clear it when a shared TikZ style or macro really
changed.

It passes `-extra-mem-top=10000000` because the books have thousands of
TikZ/pgfplots figures and sit right at pdflatex's default 5M-word memory limit,
and runs biber after the first pass for books with a bibliography. The VS Code
LaTeX Workshop recipe in `notes/.vscode/settings.json` uses the same settings
(and does not stop early, so it always runs its three passes). The script
deletes each book's old `main.log`/`main.pdf` first, prints Book, Pages, Errors,
UndefRefs, Overfull, Drawn, Passes, Seconds and Ok, and exits with code 1 if any
book fails. `Ok` means pdflatex exited cleanly, with no errors, no undefined
references, a PDF on disk and a clean diagram extraction: a PDF with `??` in it
counts as a failure too.

### Quick check builds

Without the diagram cache (below), a full build of the Engineer's Guide
redraws about 970 pictures and takes about five minutes (299 s measured).
With the cache filled it takes under a minute (45-50 s measured); before the
build stopped after a converged pass it was three passes, about 175 s, every
time. While editing, a quick build is faster still:

```powershell
.\build.ps1 -Fast -Parallel          # every book, diagrams skipped
.\build.ps1 -Only ME354              # one part, with its diagrams
.\build.ps1 -Only ME354,ME315 -Fast  # two parts, diagrams skipped
.\build.ps1 -Only Statistics -Fast   # works in any book (crash_mech, ...)
```

- `-Fast` turns every `tikzpicture`, `circuitikz` and `ScaledTikz` in the text
  into a small "diagram skipped" box and draws images as draft frames.
  Inline `\tikz`, `\outputtext`, chemistry and the box frames still draw, and
  the cover is always drawn in full (skipping it aborts the whole run).
- `-Only` builds just the named `\include` parts (folder or file name). Only
  the books that contain them are built. Links into the other parts still
  resolve from their `.aux` files once the book has been built in full.
- Quick builds write `main-quick.pdf`/`main-quick.log`, so the last full
  `main.pdf` stays untouched, and allow two passes unless `-Passes` is given;
  the early stop usually turns that into a single pass.
- They still report errors, undefined references and glossary problems.
  Page counts and overfull boxes only mean something in a full build, so
  finish with a full `.\build.ps1 -Parallel` before calling a change done.
- Every pass costs about 5.5 s of fixed start-up before any text is set:
  1.4 s loading the packages (TikZ, pgfplots, tcolorbox, listings, ...), 1.6 s
  the glossary entries and 2.2 s memoize. Everything after that is the content.

The switches are plain TeX macros defined before `main.tex` is read
(`\def\NotesFast{}`, `\def\NotesOnly{ME354/ME354}`), handled at the end of
`notesstyle.sty`, so the books themselves need no changes.

### Diagram cache

Every `tikzpicture`, `circuitikz` and `ScaledTikz` is drawn once by the
[memoize](https://ctan.org/pkg/memoize) package, saved as a small PDF in the
book's `main.memo.dir` folder and reused in later builds. After each pass
`build.ps1` copies newly drawn diagrams into the folder
(`memoize-extract.py`) and, if the last pass drew any, runs one more pass, so
the PDF never ends with leftover diagram pages. The `Drawn` column shows how
many diagrams were (re)drawn; `-Fast` and `-NoCache` report 0, since they do
not use the cache at all.

- A diagram is redrawn when its own code changes, the text width or font size
  around it changes, or a `.dat` file it plots is saved again.
- Changes to shared definitions, such as a style in `tikz_styles.tex` or a
  macro used inside pictures, are **not** noticed. Run
  `.\build.ps1 -ClearCache` (or delete `main.memo.dir`) after changing them.
- `.\build.ps1 -NoCache` draws everything from scratch without touching the
  cache, e.g. for a final copy to hand out.
- `-Fast` never uses the cache; `-Only` builds share it with full builds.
- The first build after clearing the cache redraws every picture, about five
  minutes for the Engineer's Guide; after that a pass takes about 45-135 s.
  With the early stop an unchanged book needs one such pass, and `-Parallel`
  builds the three books at the same time.
- Inline `\tikz` (including `\outputtext`), chemistry (chemfig), the box
  frames, code listings and the title pages (`remember picture`) are always
  drawn normally. Pictures inside `tabularx` are cached, but its trial runs
  only read the cache, so a picture there is cached in the final run.
- Requires the Python `pdfrw` module (`pip install pdfrw`), which
  `memoize-extract.py` uses; Perl isn't needed. Builds outside `build.ps1`
  (e.g. the VS Code recipe) use the cache too: diagrams drawn in one pass are
  extracted at the start of the next, so finish with at least two passes.
- Overleaf compiles with job name `output` and cannot run the extraction
  script, so the cache is off there and the book compiles the way `-Fast`
  does: text, tables and figure images, diagrams as placeholders.  A PDF
  with the drawn diagrams needs a local build.
- `main.memo.dir` and `*.mmz` are build output and can be deleted at any time.

The grad books need `arydshln` (dashed table rules) and `mathdots` (`\iddots`).
`notesstyle` patches both so the undergrad content still compiles. Table
`\multicolumn` cells may contain blank lines, and `\vdots` works in text mode.

## Look decisions (applied to every book)

The Engineer's Guide was the reference look. The grad notes adopted it, and
the grad-only features were added to the library.

- Article class at 12pt with Latin Modern, US Letter, 1 in margins, no paragraph indent
  and 0.5em paragraph spacing.
- Every book is split into parts, one per course or topic: `\part{Course}`, then
  `\section` and `\subsection` inside it. Sections restart in each part and are
  numbered within it (Part II, Section 3 is II.3). The library sets this up, so
  a book's `main.tex` just lists its parts.
- Equations, figures, tables and examples are numbered within sections.
- The bibliography (`\printbookbibliography[Title]`) and the combined glossary
  (`\printbookglossary[Title]`) are unnumbered parts at the end of the book.
- Note boxes are light blue, example boxes light grey and derivation boxes
  light purple, all with a 2pt frame. An untitled note shows no title bar.
- Every code listing sits in a thin black frame. Matlab output is shaded with
  an "Output" title.
- The header shows the section name (not uppercased, so glossary links in
  titles work). The footer shows the JS logo and the page number.
- Figures use a 0.5 mm stroke, `\small` text and Stealth arrowheads. Floors
  are solid black, and springs and dampers are grey.
- `\emph` is italic.
- Links (cross-references, TOC entries, URLs) carry no coloured border or colour
  (`hyperref` `hidelinks`); they are still clickable.
- A glossary term (`\gls`, `\glspl`, ...) is bold the first time it is linked
  in a book and plain after that. Bold is otherwise reserved for box titles.
- Glossary entries show Course(s), See also and Referenced on.
- Every cover comes from `\BookCover`; a book's `main.tex` never draws one.
- A part file holds only `\part{...}` and its `\input` list. Each leaf file
  starts with exactly one `\section`, so sections restart per part and a
  part's outline is simply the order of its leaves.
- Figures and plot data are referenced from the book root, never through
  `\graphicspath`: `Course/figures/<name>.png` and
  `Course/figures/<name>.dat`, with the folder named `figures` (lower case).
