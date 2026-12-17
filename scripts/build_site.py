"""Build the working-paper website (GitHub Pages) from the Markdown files in papers/ (D-104).

    python scripts/build_site.py --out _site --assets <dir with latex.css's style.min.css and fonts/> [--pdf]

Every Markdown file under papers/ becomes an HTML page in a LaTeX style (Latin Modern type,
from the latex.css package, MIT licence). Papers (not plans, notes or READMEs) also get a PDF
typeset with XeLaTeX when --pdf is given. Links between Markdown files become links between
pages; links to anything else in the repository point to the file on GitHub. Figures and other
files in papers/ are copied unchanged. The Markdown files remain the source; nothing in papers/
is modified.

Requires pandoc (3.x); --pdf also requires xelatex and the Latin Modern fonts.
"""
import argparse
import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPERS = ROOT / "papers"
REPO = "https://github.com/wanderdata/devtheory/blob/main/"
SITE = "https://wanderdata.github.io/devtheory/"
MATHJAX = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml-full.js"


def is_paper(rel: Path) -> bool:
    """Papers get a PDF and a place in the main list; other files are companion pages."""
    name, parts = rel.name, rel.parts
    if re.match(r"WP\d\d_", parts[0]) and name.startswith(parts[0][:4]) and len(parts) == 2:
        return True
    return name in {"00_synthesis.md", "01_paper.md"} or name.startswith("RG")


def title_and_line(text: str):
    """First '# ' heading and the first non-empty line after it (author, version, date)."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("# "):
            title = re.sub(r"\[\^[^\]]+\]", "", line[2:]).strip()
            rest = next((l.strip() for l in lines[i + 1:] if l.strip()), "")
            return title, rest
    return lines[0] if lines else "", ""


def plain(md: str) -> str:
    """Markdown inline text to plain text, for the index and <title>."""
    out = subprocess.run(["pandoc", "-f", "markdown+lists_without_preceding_blankline", "-t", "plain", "--wrap=none"],
                         input=md, capture_output=True, text=True, check=True).stdout
    return out.strip()


def protect_currency(text: str) -> str:
    """'US$9.9k' and similar are currency, not the start of a formula."""
    return re.sub(r"(?<![\w\\$])([A-Z]{1,3})\$(?=\s?\d)", r"\1\\$", text)


LUA_LINKS = r'''
local function resolve(target)
  if target:match("^%a[%w+.-]*:") or target:match("^#") or target:match("^/") then return nil end
  local path, frag = target:match("^([^#]*)(#?.*)$")
  if path == "" then return nil end
  local here = PANDOC_STATE.input_files[1]:match("^(.*)/[^/]*$") or "."
  local full = here .. "/" .. path
  -- normalise a/b/../c
  local parts = {}
  for seg in full:gmatch("[^/]+") do
    if seg == ".." then table.remove(parts) elseif seg ~= "." then table.insert(parts, seg) end
  end
  local norm = table.concat(parts, "/")
  if full:sub(1, 1) == "/" then norm = "/" .. norm end
  local papers = os.getenv("SITE_PAPERS")
  local inside = norm:sub(1, #papers + 1) == papers .. "/"
  local abs = os.getenv("SITE_ABS")
  local rel = norm:sub(#os.getenv("SITE_ROOT") + 2)
  if inside and path:match("%.md$") then
    if abs then return abs .. rel:gsub("%.md$", ".html") .. frag end
    return path:gsub("%.md$", ".html") .. frag
  elseif inside and not path:match("/$") then
    if abs then return abs .. rel .. frag end
    return nil
  else
    return os.getenv("SITE_REPO") .. rel .. frag
  end
end
function Link(el)
  local t = resolve(el.target)
  if t then el.target = t end
  return el
end
'''

CSS_EXTRA = """
body { max-width: 46rem; }
.wp-head { font-size: 0.85rem; margin-bottom: 2rem; }
.wp-head a { margin-right: 1.2rem; }
h1.title { font-size: 1.9rem; line-height: 1.25; margin-bottom: 0.4rem; }
table { font-size: 0.85rem; overflow-x: auto; display: block; }
figure { text-align: center; }
figure img { max-width: 100%; }
figcaption { font-size: 0.9rem; }
blockquote { font-size: 0.95rem; }
pre, code { font-size: 0.85rem; }
.index-list li { margin-bottom: 0.9rem; }
.index-meta { font-size: 0.85rem; }
.index-list li.sub { margin-left: 1.8rem; font-size: 0.95rem; }
"""

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{up}assets/style.min.css">
<link rel="stylesheet" href="{up}assets/extra.css">
<script>MathJax = {{ tex: {{ inlineMath: [['\\\\(', '\\\\)']] }} }};</script>
<script defer src="{mathjax}"></script>
</head>
<body class="latex-auto">
<div class="wp-head"><a href="{up}index.html">devtheory working papers</a>{pdf}<a href="{source}">Markdown source</a></div>
<header><h1 class="title">{title_html}</h1></header>
{body}
</body>
</html>
"""


def render_html(src: Path, out: Path, up: str, has_pdf: bool):
    text = src.read_text(encoding="utf-8")
    title, _ = title_and_line(text)
    # Drop the first-level title from the body: it is set as the page title.
    body_md = re.sub(r"^# .*\n", "", protect_currency(text), count=1, flags=re.M)
    with tempfile.TemporaryDirectory() as tmp:
        lua = Path(tmp) / "links.lua"
        lua.write_text(LUA_LINKS)
        tmp_md = src.parent / f".site_tmp_{src.name}"
        tmp_md.write_text(body_md, encoding="utf-8")
        try:
            body = subprocess.run(
                ["pandoc", str(tmp_md), "-f", "markdown+lists_without_preceding_blankline",
                 "-t", "html5", "--mathjax", "--lua-filter", str(lua), "--wrap=none",
                 "--id-prefix=", "--section-divs"],
                capture_output=True, text=True, check=True,
                env={"PATH": shutil.os.environ["PATH"], "SITE_PAPERS": str(PAPERS),
                     "SITE_ROOT": str(ROOT), "SITE_REPO": REPO}).stdout
        finally:
            tmp_md.unlink()
    rel = src.relative_to(ROOT).as_posix()
    pdf = f'<a href="{src.stem}.pdf">PDF</a>' if has_pdf else ""
    t_plain = plain(title)
    title_html = subprocess.run(["pandoc", "-f", "markdown+lists_without_preceding_blankline", "-t", "html5", "--mathjax"], input=title,
                                capture_output=True, text=True, check=True).stdout.strip()
    title_html = re.sub(r"^<p>|</p>$", "", title_html)
    out.write_text(PAGE.format(title=html.escape(t_plain), title_html=title_html, up=up, mathjax=MATHJAX,
                               pdf=pdf, source=REPO + rel, body=body), encoding="utf-8")


PDF_HEADER = r"""
\usepackage{fontspec}
\setmainfont{Latin Modern Roman}
\setsansfont{Latin Modern Sans}
\setmonofont{Latin Modern Mono}
\usepackage{newunicodechar}
\usepackage{float}
\let\origfigure\figure
\let\endorigfigure\endfigure
\renewenvironment{figure}[1][2] {\expandafter\origfigure\expandafter[H]} {\endorigfigure}
\newunicodechar{≤}{\ensuremath{\leq}}
\newunicodechar{≥}{\ensuremath{\geq}}
\newunicodechar{≈}{\ensuremath{\approx}}
\newunicodechar{×}{\ensuremath{\times}}
\newunicodechar{−}{\ensuremath{-}}
\newunicodechar{→}{\ensuremath{\rightarrow}}
\newunicodechar{±}{\ensuremath{\pm}}
\newunicodechar{κ}{\ensuremath{\kappa}}
\newunicodechar{β}{\ensuremath{\beta}}
\newunicodechar{α}{\ensuremath{\alpha}}
\newunicodechar{σ}{\ensuremath{\sigma}}
\newunicodechar{τ}{\ensuremath{\tau}}
\newunicodechar{π}{\ensuremath{\pi}}
\newunicodechar{Δ}{\ensuremath{\Delta}}
\newunicodechar{θ}{\ensuremath{\theta}}
\newunicodechar{ρ}{\ensuremath{\rho}}
\newunicodechar{λ}{\ensuremath{\lambda}}
\newunicodechar{μ}{\ensuremath{\mu}}
\newunicodechar{ε}{\ensuremath{\varepsilon}}
\newunicodechar{γ}{\ensuremath{\gamma}}
\newunicodechar{δ}{\ensuremath{\delta}}
\newunicodechar{χ}{\ensuremath{\chi}}
\newunicodechar{²}{\textsuperscript{2}}
\newunicodechar{✓}{\ensuremath{\checkmark}}
\usepackage{amssymb}
\usepackage{xurl}
\usepackage{etoolbox}
\AtBeginEnvironment{longtable}{\footnotesize}
"""


def render_pdf(src: Path, out: Path):
    text = protect_currency(src.read_text(encoding="utf-8"))
    title, _ = title_and_line(text)
    body_md = re.sub(r"^# .*\n", "", text, count=1, flags=re.M)
    with tempfile.TemporaryDirectory() as tmp:
        hdr = Path(tmp) / "header.tex"
        hdr.write_text(PDF_HEADER, encoding="utf-8")
        lua = Path(tmp) / "links.lua"
        lua.write_text(LUA_LINKS)
        md = src.parent / f".site_tmp_{src.name}"
        md.write_text(body_md, encoding="utf-8")
        cmd = ["pandoc", str(md), "-f", "markdown+lists_without_preceding_blankline", "-o", str(out), "--lua-filter", str(lua),
               "--pdf-engine=xelatex", "-H", str(hdr), "--resource-path", str(src.parent),
               "-M", f"title={title}", "-V", "geometry:margin=2.8cm", "-V", "fontsize=11pt",
               "-V", "colorlinks=true", "-V", "linkcolor=black", "-V", "urlcolor=blue!50!black",
               "-V", "documentclass=article", "-V", "papersize=a4"]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True,
                               env={**shutil.os.environ, "SITE_PAPERS": str(PAPERS), "SITE_ROOT": str(ROOT),
                                    "SITE_REPO": REPO, "SITE_ABS": SITE})
        finally:
            md.unlink()
        if r.returncode:
            print(f"PDF failed for {src.relative_to(ROOT)}:\n{r.stderr[-1500:]}", file=sys.stderr)
            return False
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="_site")
    ap.add_argument("--assets", required=True, help="folder holding latex.css's style.min.css and fonts/")
    ap.add_argument("--pdf", action="store_true")
    a = ap.parse_args()
    out = Path(a.out).resolve()
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(PAPERS, out / "papers", ignore=shutil.ignore_patterns("*.md", "__pycache__"))
    assets = out / "assets"
    assets.mkdir()
    src_assets = Path(a.assets)
    shutil.copy(src_assets / "style.min.css", assets)
    shutil.copytree(src_assets / "fonts", assets / "fonts")
    (assets / "extra.css").write_text(CSS_EXTRA)
    (out / ".nojekyll").write_text("")

    entries, failed = [], []
    for src in sorted(PAPERS.rglob("*.md")):
        rel = src.relative_to(PAPERS)
        dest = out / "papers" / rel.with_suffix(".html")
        dest.parent.mkdir(parents=True, exist_ok=True)
        up = "../" * (len(rel.parts) + 0)
        paper = is_paper(rel)
        has_pdf = False
        if paper and a.pdf:
            has_pdf = render_pdf(src, dest.with_suffix(".pdf"))
            if not has_pdf:
                failed.append(rel.as_posix())
        render_html(src, dest, up, has_pdf)
        if paper:
            title, line = title_and_line(src.read_text(encoding="utf-8"))
            entries.append((rel, title, line, has_pdf))

    items = []
    for rel, title, line, has_pdf in entries:
        href = "papers/" + rel.with_suffix(".html").as_posix()
        pdf = f' · <a href="papers/{rel.with_suffix(".pdf").as_posix()}">PDF</a>' if has_pdf else ""
        meta = plain(line)
        m = re.search(r"^.{30,}?[.)](?=\s|$)", meta)
        meta = html.escape(m.group(0) if m else meta)
        cls = ' class="sub"' if len(rel.parts) > 2 else ""
        items.append(f'<li{cls}><a href="{href}">{html.escape(plain(title))}</a>{pdf}<br>'
                     f'<span class="index-meta">{meta}</span></li>')
    index = PAGE.format(
        title="devtheory working papers", title_html="devtheory working papers", up="", mathjax=MATHJAX,
        pdf="", source=REPO + "README.md",
        body=("<p>Working papers of the research project <em>Productive development in Latin America and the "
              "Caribbean</em>, Paul Wander, Division of Production, Productivity and Management, UN-ECLAC. "
              "The papers are drafts; each page is generated from the Markdown file in the "
              '<a href="https://github.com/wanderdata/devtheory">repository</a>, which is the version of record.</p>'
              '<ul class="index-list">' + "\n".join(items) + "</ul>"))
    (out / "index.html").write_text(index, encoding="utf-8")
    print(f"{len(list(out.rglob('*.html')))} pages, {len(entries)} papers, PDF failures: {failed or 'none'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
