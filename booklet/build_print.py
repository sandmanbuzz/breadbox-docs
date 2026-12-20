from pathlib import Path

source = Path("main.tex").read_text(encoding="utf-8")
old = r"\usepackage[a5paper,top=14mm,bottom=15mm,left=15mm,right=15mm]{geometry}"
new = r"\usepackage[paperwidth=154mm,paperheight=216mm,layoutwidth=148mm,layoutheight=210mm,top=14mm,bottom=15mm,left=15mm,right=15mm]{geometry}"
if source.count(old) != 1:
    raise SystemExit("expected exactly one reader geometry declaration")
source = source.replace(old, new, 1)

if source.count("art/cover-final-a5.pdf") != 1:
    raise SystemExit("expected exactly one reader cover reference")
source = source.replace("art/cover-final-a5.pdf", "art/cover-final-print.pdf", 1)

crop_marks = r"""
% Foreground crop marks remain visible over page backgrounds and full-bleed covers.
\AddToShipoutPictureFG{%
  \AtPageLowerLeft{%
    \ifnum\value{page}=1\relax
      \def\cropmarkcolor{white}%
    \else\ifnum\value{page}=24\relax
      \def\cropmarkcolor{white}%
    \else
      \def\cropmarkcolor{Ink}%
    \fi\fi
    \begin{tikzpicture}[x=1mm,y=1mm]
      \draw[draw=\cropmarkcolor,line width=0.25pt] (3,0)--(3,2);
      \draw[draw=\cropmarkcolor,line width=0.25pt] (0,3)--(2,3);
      \draw[draw=\cropmarkcolor,line width=0.25pt] (151,0)--(151,2);
      \draw[draw=\cropmarkcolor,line width=0.25pt] (152,3)--(154,3);
      \draw[draw=\cropmarkcolor,line width=0.25pt] (3,214)--(3,216);
      \draw[draw=\cropmarkcolor,line width=0.25pt] (0,213)--(2,213);
      \draw[draw=\cropmarkcolor,line width=0.25pt] (151,214)--(151,216);
      \draw[draw=\cropmarkcolor,line width=0.25pt] (152,213)--(154,213);
    \end{tikzpicture}%
  }%
}
"""
needle = r"\usepackage{eso-pic}"
if source.count(needle) != 1:
    raise SystemExit("expected exactly one eso-pic package declaration")
source = source.replace(needle, needle + "\n" + crop_marks, 1)

back_cover = r"\thispagestyle{empty}\pagecolor{Night}\color{Light}"
back_cover_marks = r"""
\begin{tikzpicture}[remember picture,overlay,x=1mm,y=1mm]
  \draw[draw=white,line width=0.25pt] (current page.south west) ++(0,3) -- ++(2,0);
  \draw[draw=white,line width=0.25pt] (current page.south west) ++(3,0) -- ++(0,2);
  \draw[draw=white,line width=0.25pt] (current page.south east) ++(-2,3) -- ++(2,0);
  \draw[draw=white,line width=0.25pt] (current page.south east) ++(-3,0) -- ++(0,2);
  \draw[draw=white,line width=0.25pt] (current page.north west) ++(0,-3) -- ++(2,0);
  \draw[draw=white,line width=0.25pt] (current page.north west) ++(3,0) -- ++(0,-2);
  \draw[draw=white,line width=0.25pt] (current page.north east) ++(-2,-3) -- ++(2,0);
  \draw[draw=white,line width=0.25pt] (current page.north east) ++(-3,0) -- ++(0,-2);
\end{tikzpicture}
"""
if source.count(back_cover) != 1:
    raise SystemExit("expected exactly one back-cover background declaration")
source = source.replace(back_cover, back_cover + "\n" + back_cover_marks, 1)

Path("build/main-print.tex").write_text(source, encoding="utf-8")
