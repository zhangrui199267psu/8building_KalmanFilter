"""Build the Elsevier elsarticle LaTeX version from the same sources as the Word file.

    python make_latex.py            -> latex/main.tex (+ latex/figures/), compiled with pdflatex if available

The text, result numbers (build_tables.json), equation numbers and reference order are identical
to Main_Document_v6.docx. Requires pandoc; elsarticle.cls is part of TeX Live (package elsarticle).
"""
import json, re, shutil, subprocess, sys
from pathlib import Path

H = Path(__file__).parent
CAS = "--cas" in sys.argv                    # Elsevier CAS template (cas-sc.cls), from els-cas-templates.zip
if CAS:
    sys.argv.remove("--cas")
SUPPL = "--supp" in sys.argv                 # Supplementary Material -> latex_supp/supp.tex
if SUPPL:
    sys.argv.remove("--supp")
OUT = H / ("latex_supp" if SUPPL else "latex_cas" if CAS else "latex"); FIG = OUT / "figures"
shutil.rmtree(FIG, ignore_errors=True); FIG.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- reference database (shared with build.py)
code = open(H / "build.py", encoding="utf8").read()
exec(code[:code.index("SUPP =")])           # defines DB (refs) exactly as for the Word build
subprocess.run([sys.executable, str(H / "gen_tables.py")], check=True, capture_output=True)
TOK = json.load(open(H / "build_tables.json", encoding="utf8"))

def tokens(s):
    for k in sorted(TOK, key=len, reverse=True):
        s = s.replace(k, TOK[k])
    return s

p1 = open(H / "part1.md", encoding="utf8").read()
p2 = open(H / "part2.md", encoding="utf8").read()
p3 = open(H / "part3.md", encoding="utf8").read()
abstract = tokens(p1[p1.index("# Abstract") + len("# Abstract"):p1.index("**Keywords:**")]).strip()
keywords = p1[p1.index("**Keywords:**") + len("**Keywords:**"):p1.index("# 1. Introduction")].strip().split("; ")
body_md = p1[p1.index("# 1. Introduction"):] + "\n\n" + p2
app_md = p3[:p3.index("# CRediT")]
end_md = p3[p3.index("# CRediT"):p3.index("# References")]
highlights = [l[2:].strip() for l in open(H / "Highlights.md", encoding="utf8") if l.startswith("- ")]

# ---------------------------------------------------------------- citations in order of first appearance (same as Word)
order = []
def cite(m):
    keys = [k.strip().lstrip("@") for k in m.group(1).split(";")]
    for k in keys:
        if k not in DB:
            sys.exit(f"unknown citation {k}")
        if k not in order:
            order.append(k)
    return "\\cite{" + ",".join(keys) + "}"
CITE = re.compile(r"\[(@[^\]]+)\]")
# Fix the numbering from the full text in reading order first, exactly as build.py does, so that
# captions and tables converted out of order (e.g. Table 1 citing the design report) cannot jump ahead.
if SUPPL:
    supp_src = open(H / "Supplementary_Material.md", encoding="utf8").read()
for _m in CITE.finditer(tokens(supp_src if SUPPL else p1 + "\n" + p2 + "\n" + p3)):
    for _k in _m.group(1).split(";"):
        _k = _k.strip().lstrip("@")
        if _k in DB and _k not in order:
            order.append(_k)

# ---------------------------------------------------------------- inline escaping for hand-built LaTeX (tables, captions)
def esc(s):
    s = CITE.sub(cite, s)
    out = []
    for i, part in enumerate(re.split(r"(\$[^$]+\$|\\cite\{[^}]*\})", s)):
        if part.startswith("$") or part.startswith("\\cite"):
            out.append(part)
        else:
            part = part.replace("\\", "")  # markdown escapes
            for a, b in (("%", r"\%"), ("&", r"\&"), ("#", r"\#"), ("_", r"\_")):
                part = part.replace(a, b)
            part = re.sub(r"\*([^*]+)\*", r"\\textit{\1}", part)
            part = re.sub(r'"([^"]+)"', r"``\1''", part)
            out.append(part)
    return "".join(out)

def raw(tex):
    return "\n\n```{=latex}\n" + tex + "\n```\n\n"

# ---------------------------------------------------------------- figures, tables, equations -> raw LaTeX blocks
def figure(m):
    num, cap, path, width = m.group(1), m.group(2), m.group(3), m.group(4)
    src = (H / path) if (H / path).exists() else (H.parent / "analysis" / path)
    if src.suffix == ".png" and src.with_suffix(".pdf").exists() and src.parent.name != "media":
        src = src.with_suffix(".pdf")
    dst = FIG / (f"figS{int(num[1:]):02d}" if num.startswith("S") else f"fig{int(num):02d}") .__add__(src.suffix.lower())
    shutil.copy(src, dst)
    w = float(width)
    wtex = r"\textwidth" if w >= 6 else f"{w / 6.5:.2f}\\textwidth"
    return raw("\\begin{figure}[!tbp]\n\\centering\n\\includegraphics[width=" + wtex + "]{figures/" + dst.name + "}\n"
               "\\caption{" + esc(cap) + "}\n\\label{fig:" + num + "}\n\\end{figure}")

def table(cap, num, rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows if not re.match(r"^\|[\s:|-]+\|$", r.strip())]
    n = len(cells[0])
    first = ">{\\raggedright\\arraybackslash}X" if max(len(r[0]) for r in cells) > 16 else "l"
    spec = "@{}" + first + ">{\\raggedright\\arraybackslash}X" * (n - 1) + "@{}"
    lines = ["\\begin{table}[!tbp]", "\\centering", "\\caption{" + esc(cap) + "}", "\\label{tab:" + num + "}",
             ("\\scriptsize" if sum(len(c) for r in cells for c in r) > 1000 else "\\footnotesize" if n >= 7 else "\\small"), "\\setlength{\\tabcolsep}{" + ("2.5" if n >= 9 else "4") + "pt}\\renewcommand{\\arraystretch}{1.0}", "\\begin{tabularx}{\\textwidth}{" + spec + "}", "\\toprule",
             " & ".join(esc(c) for c in cells[0]) + " \\\\", "\\midrule"]
    lines += [" & ".join(esc(c) for c in r) + " \\\\" for r in cells[1:]]
    lines += ["\\bottomrule", "\\end{tabularx}", "\\end{table}"]
    return raw("\n".join(lines))

def split_long(eq):
    """Long display equations: break at top-level \\quad / \\qquad separators into a gathered block."""
    if len(eq) < 120:
        return eq
    parts, depth, cur, i = [], 0, "", 0
    while i < len(eq):
        c = eq[i]
        if eq.startswith("\\begin{", i): depth += 1
        if eq.startswith("\\end{", i): depth -= 1
        if c in "{": depth += 1
        if c in "}": depth -= 1
        m = re.match(r",?\s*\\q?quad\b\s*", eq[i:])
        if depth == 0 and m:
            parts.append(cur.strip().rstrip(",") + ","); cur = ""; i += m.end(); continue
        cur += c; i += 1
    parts.append(cur.strip())
    parts = [p for p in parts if p not in (",", "")]
    if len(parts) < 2:
        return eq
    parts[-1] = parts[-1].rstrip(",")
    return "\\begin{gathered}\n" + " \\\\\n".join(parts) + "\n\\end{gathered}"


def convert(md, appendix=False):
    md = tokens(md)
    md = re.sub(r"\$\$(.+?)\\qquad \(((?:S|[A-I]\.)?\d+)\)\s*\$\$",
                lambda m: raw("\\begin{equation}\n" + split_long(" ".join(m.group(1).split())) + "\n\\tag{" + m.group(2) + "}\\label{eq:" + m.group(2) + "}\n\\end{equation}"),
                md, flags=re.S)
    md = re.sub(r"^!\[Figure (S?\d+)\. (.*?)\]\(([^)]+)\)\{width=([\d.]+)in\}\s*$", figure, md, flags=re.M)
    blocks = re.split(r"\n\s*\n", md)
    out, i = [], 0
    while i < len(blocks):
        b = blocks[i].strip()
        m = re.match(r"^Table (S?\d+)\. (.*)$", b, flags=re.S)
        if m and i + 1 < len(blocks) and blocks[i + 1].strip().startswith("|"):
            out.append(table(m.group(2), m.group(1), blocks[i + 1].strip().split("\n"))); i += 2; continue
        if b.startswith("|"):
            sys.exit("table without caption: " + b[:60])
        b = re.sub(r"^(#+) (?:Appendix [A-I]\.|\d+(?:\.\d+)*\.?) ", r"\1 ", b)
        out.append(CITE.sub(cite, b)); i += 1
    return "\n\n".join(out)

def pandoc(md):
    r = subprocess.run(["pandoc", "-f", "markdown+raw_tex-auto_identifiers", "-t", "latex", "--wrap=preserve"],
                       input=md, capture_output=True, text=True, check=True)
    return r.stdout

if SUPPL:
    sb = supp_src[supp_src.index("The main text is complete in itself"):supp_src.index("# References")]
    stex = pandoc(convert(sb))
    bib = "\n".join(f"\\bibitem{{{k}}} " + re.sub(r"\*([^*]+)\*", r"\\textit{\1}", DB[k]).replace("&", r"\&").replace("%", r"\%") for k in order)
    UNI = {"η": r"\ensuremath{\eta}", "σ": r"\ensuremath{\sigma}", "→": r"\ensuremath{\rightarrow}", "−": r"\ensuremath{-}",
           "≈": r"\ensuremath{\approx}", "≥": r"\ensuremath{\geq}", "≤": r"\ensuremath{\leq}", "τ": r"\ensuremath{\tau}",
           "ζ": r"\ensuremath{\zeta}", "μ": r"\ensuremath{\mu}", "Δ": r"\ensuremath{\Delta}", "⁸": r"\textsuperscript{8}", "‰": r"\textperthousand{}"}
    stex_doc = (r"""\documentclass[preprint,times,12pt]{elsarticle}
\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{newunicodechar}\usepackage{amsmath}\usepackage{txfonts}\usepackage{bm}
\usepackage{graphicx}\usepackage{booktabs,tabularx}\usepackage[hidelinks]{hyperref}\renewcommand{\ttdefault}{txtt}
\usepackage{setspace}\AtBeginDocument{\onehalfspacing}\usepackage[a4paper,margin=2.5cm]{geometry}
\biboptions{sort&compress}
""" + "\n".join(f"\\newunicodechar{{{c}}}{{{t}}}" for c, t in UNI.items()) + r"""
\setlength{\emergencystretch}{3em}\setcounter{secnumdepth}{0}
\renewcommand{\thefigure}{S\arabic{figure}}\renewcommand{\thetable}{S\arabic{table}}
\renewcommand{\topfraction}{0.9}\renewcommand{\bottomfraction}{0.8}\renewcommand{\textfraction}{0.07}\renewcommand{\floatpagefraction}{0.75}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\begin{document}
\begin{center}{\Large\bfseries Supplementary Material for\\[4pt] Bayesian Forensic Assessment of an Oil-Damped Steel Building in the 2011 Great East Japan Earthquake\par}
\vspace{8pt}Rui Zhang, Songtao Xue, Kangqian Xu, Zhuoran Yi, Liyu Xie\end{center}
\vspace{6pt}
""" + stex + r"""
\begin{thebibliography}{99}
""" + bib + r"""
\end{thebibliography}
\end{document}
""")
    stex_doc = re.sub(r"\\mathbf\{\s*(\\(?:Gamma|Delta|Theta|Lambda|Xi|Pi|Sigma|Upsilon|Phi|Psi|Omega|alpha|beta|gamma|delta|epsilon|varepsilon|zeta|eta|theta|lambda|mu|nu|xi|pi|rho|sigma|tau|phi|varphi|chi|psi|omega))\s*\}", r"\\boldsymbol{\1}", stex_doc)
    open(OUT / "supp.tex", "w", encoding="utf8").write(stex_doc)
    for _ in range(3):
        rr = subprocess.run(["pdflatex", "-interaction=nonstopmode", "supp.tex"], cwd=OUT, capture_output=True, text=True)
    errs = [l for l in rr.stdout.splitlines() if l.startswith("!")]
    print("supp pdflatex:", "OK" if not errs else errs[:10], "refs", len(order))
    sys.exit(0)
body = pandoc(convert(body_md))
app = pandoc(convert(app_md))
end = re.sub(r"^# (.+)$", lambda m: raw("\\section*{" + m.group(1) + "}"), end_md, flags=re.M)
end = pandoc(convert(end))
abstract_tex = pandoc(CITE.sub(cite, abstract))

def bibtext(t):
    t = re.sub(r"\*([^*]+)\*", r"\\textit{\1}", t)
    for a, b in (("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#")):
        t = t.replace(a, b)
    return t
bib = "\n".join(f"\\bibitem{{{k}}} {bibtext(DB[k])}" for k in order)

UNI = {"η": r"\ensuremath{\eta}", "σ": r"\ensuremath{\sigma}", "⁸": r"\textsuperscript{8}", "→": r"\ensuremath{\rightarrow}",
       "−": r"\ensuremath{-}", "≈": r"\ensuremath{\approx}", "≥": r"\ensuremath{\geq}", "≤": r"\ensuremath{\leq}",
       "τ": r"\ensuremath{\tau}", "ζ": r"\ensuremath{\zeta}", "μ": r"\ensuremath{\mu}", "Δ": r"\ensuremath{\Delta}", "‰": r"\textperthousand{}"}
unicode_defs = "\n".join(f"\\newunicodechar{{{c}}}{{{t}}}" for c, t in UNI.items())

tex = r"""\documentclass[preprint,times,12pt]{elsarticle}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{newunicodechar}
\usepackage{amsmath}
\usepackage{txfonts}  % Times text and math with bold Greek (mathptmx has none)
\usepackage{bm}
\usepackage{graphicx}
\usepackage{booktabs,tabularx}
\usepackage[hidelinks]{hyperref}
\usepackage{setspace}\AtBeginDocument{\doublespacing}
\usepackage[a4paper,margin=2.5cm]{geometry}
\renewcommand{\ttdefault}{txtt}  % outline typewriter font (e-mail address)
\biboptions{sort&compress}
""" + unicode_defs + r"""
\setlength{\emergencystretch}{3em}
\renewcommand{\topfraction}{0.9}\renewcommand{\bottomfraction}{0.8}
\renewcommand{\textfraction}{0.07}\renewcommand{\floatpagefraction}{0.75}
\setcounter{topnumber}{3}\setcounter{totalnumber}{4}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\journal{Engineering Structures}

\begin{document}

\begin{frontmatter}

\title{Bayesian Forensic Assessment of Stroke-Limited Oil-Damper Failure and Distributed Stiffness Loss in a Steel Building during the 2011 Great East Japan Earthquake}

\author[a,b]{Rui Zhang}
\author[a,c]{Songtao Xue}
\author[d]{Kangqian Xu\corref{cor1}}
\ead{xukangqian@qut.edu.cn}
\author[a,e]{Zhuoran Yi}
\author[a]{Liyu Xie}
\cortext[cor1]{Corresponding author: Kangqian Xu, School of Civil Engineering, Qingdao University of Technology, 777 Jialingjiang East Road, Huangdao District, Qingdao 266520, China.}

\address[a]{Department of Disaster Mitigation for Structures, Tongji University, 1239 Siping Road, Shanghai 200092, China}
\address[b]{Institute of Mechanics, Materials and Civil Engineering (iMMC), Universit\'e catholique de Louvain (UCLouvain), Place du Levant 1, 1348 Louvain-la-Neuve, Belgium}
\address[c]{Department of Architecture, Tohoku Institute of Technology, 35-1 Yagiyama Kasumi-cho, Taihaku-ku, Sendai 982-8577, Japan}
\address[d]{School of Civil Engineering, Qingdao University of Technology, 777 Jialingjiang East Road, Huangdao District, Qingdao 266520, China}
\address[e]{Department of Architecture and Building Science, Tohoku University, 6-6 Aramaki Aza Aoba, Aoba-ku, Sendai 980-8579, Japan}

\begin{abstract}
""" + abstract_tex + r"""\end{abstract}


\begin{keyword}
""" + " \\sep ".join(esc(k) for k in keywords) + r"""
\end{keyword}

\end{frontmatter}

""" + body + r"""
\appendix

""" + app + "\n" + end + r"""
\begin{thebibliography}{99}

""" + bib + r"""

\end{thebibliography}

\end{document}
"""
# Bold upright Greek has no glyph in the times font set (shows a black box); use \boldsymbol instead.
tex = re.sub(r"\\mathbf\{\s*(\\(?:Gamma|Delta|Theta|Lambda|Xi|Pi|Sigma|Upsilon|Phi|Psi|Omega|alpha|beta|gamma|delta|epsilon|varepsilon|zeta|eta|theta|lambda|mu|nu|xi|pi|rho|sigma|tau|phi|varphi|chi|psi|omega))\s*\}",
             r"\\boldsymbol{\1}", tex)
open(OUT / "main.tex", "w", encoding="utf8").write(tex)
CLS = sys.argv[1] if len(sys.argv) > 1 else "preprint,times,12pt"
if CLS != "preprint,times,12pt":
    tex = tex.replace("\\documentclass[preprint,times,12pt]{elsarticle}", "\\documentclass[" + CLS + "]{elsarticle}")
    open(OUT / "main.tex", "w", encoding="utf8").write(tex)
open(OUT / "highlights.tex", "w", encoding="utf8").write(
    "\\documentclass[12pt]{article}\n\\usepackage[T1]{fontenc}\n\\usepackage[utf8]{inputenc}\n\\usepackage{mathptmx}\n"
    "\\begin{document}\n\\section*{Highlights}\n\\begin{itemize}\n" + "\n".join("\\item " + esc(h) for h in highlights)
    + "\n\\end{itemize}\n\\end{document}\n")
print("wrote", OUT / "main.tex", "with", len(order), "references and", len(list(FIG.iterdir())), "figure files")
if shutil.which("pdflatex"):
    for _ in range(3):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "main.tex"], cwd=OUT, capture_output=True, text=True)
    errs = [l for l in r.stdout.splitlines() if l.startswith("!")]
    print("pdflatex:", "OK" if not errs else errs[:10])
