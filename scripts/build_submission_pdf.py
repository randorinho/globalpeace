"""Submission PDF builder: renders an application doc to a page-capped PDF.

Takes a Markdown file from docs/applications/, strips every block fenced as
`not-submitted` (internal status headers, compliance checklists, notes to
ourselves), renders the rest with print CSS, and prints it through headless
Chrome. No pandoc, no LaTeX, no pip install: the only dependency is a Chrome
or Chromium binary, which the submitting machine already has.

    python3 scripts/build_submission_pdf.py docs/applications/<file>.md
    python3 scripts/build_submission_pdf.py <file>.md --max-pages 5
    python3 scripts/build_submission_pdf.py <file>.md --keep-html

**The page cap is enforced, not advised.** Award regulations impose hard page
limits (APDSI's Prémio Transformação Digital allows 5 A4 pages, Art. 4.º,
n.º 3) and a submission silently one page over is a submission at risk of
rejection. This script counts the pages in the produced PDF and exits non-zero
if the cap is exceeded, so the limit fails loudly at build time rather than
quietly at the secretariat.

Fenced blocks look like this, and nest nothing:

    <!-- not-submitted:start -->
    ...internal notes...
    <!-- not-submitted:end -->
"""
import argparse
import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FENCE = re.compile(
    r"<!--\s*not-submitted:start\s*-->.*?<!--\s*not-submitted:end\s*-->",
    re.DOTALL,
)
SANS = '"Helvetica Neue", Helvetica, Arial, sans-serif'
CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "google-chrome",
    "chromium",
    "chromium-browser",
]

# Print CSS, on the brand palette in docs/BRANDBOOK.md: green #2B8C72 for
# accents, dark slate #2A353D for ink, slate grey for secondary text. Serif
# body with sans headings, open-table rules rather than a full grid: an
# institutional submission should read as a document, not as a web page.
CSS_TEMPLATE = """
@page {{
  size: A4; margin: 16mm 17mm 17mm;
  @bottom-left  {{ content: "{footer}"; font: 7.4pt {sans}; color: #8b959b;
                   vertical-align: top; padding-top: 4mm; }}
  @bottom-right {{ content: counter(page) " / " counter(pages); font: 7.4pt {sans};
                   color: #8b959b; vertical-align: top; padding-top: 4mm; }}
}}
* {{ box-sizing: border-box; }}
body {{ font: 10.4pt/1.46 "Iowan Old Style", Georgia, "Times New Roman", serif;
        color: #22282e; margin: 0; -webkit-print-color-adjust: exact;
        orphans: 2; widows: 2; }}

/* Title block */
.masthead {{ border-bottom: 1.8pt solid #2B8C72; padding-bottom: 3mm; margin-bottom: 4mm; }}
.masthead svg {{ height: 9mm; width: auto; display: block; margin-bottom: 3.4mm; }}
h1 {{ font: 700 19pt/1.15 {sans}; color: #2A353D; margin: 0; letter-spacing: -0.45pt; }}
h2.subtitle {{ font: 400 11.4pt/1.3 "Iowan Old Style", Georgia, serif; color: #41484C;
               margin: 1.6mm 0 0; border: none; padding: 0; }}

h2 {{ font: 700 12pt/1.25 {sans}; color: #2A353D; margin: 5mm 0 1.8mm;
      padding-bottom: 1.2mm; border-bottom: 0.7pt solid #2B8C72; break-after: avoid; }}
h3 {{ font: 700 10.4pt/1.3 {sans}; color: #2B8C72; margin: 3.8mm 0 1.3mm;
      letter-spacing: 0.1pt; break-after: avoid; }}
h3 em {{ color: #41484C; font-weight: 400; }}
p {{ margin: 0 0 2.1mm; text-align: justify; hyphens: auto; }}
ul, ol {{ margin: 0 0 2.3mm; padding-left: 5mm; }}
li {{ margin-bottom: 1.1mm; }}
strong {{ color: #1b2026; font-weight: 700; }}
em {{ color: #2d343a; }}

code {{ font: 8.8pt/1.3 "SF Mono", Menlo, Consolas, monospace; color: #37675D;
        background: #f1f6f4; padding: 0.2mm 0.5mm; border-radius: 1.4pt; }}
pre {{ font: 8.5pt/1.4 "SF Mono", Menlo, Consolas, monospace; color: #2A353D;
       background: #f4f8f7; border-left: 2.2pt solid #2B8C72; padding: 2.2mm 3mm;
       margin: 0.6mm 0 2.8mm; white-space: pre-wrap; break-inside: avoid; }}
pre code {{ background: none; padding: 0; color: inherit; font-size: inherit; }}

/* Open tables: horizontal rules only, no boxes. */
table {{ width: 100%; border-collapse: collapse; margin: 1mm 0 3.2mm;
         font-size: 9.1pt; line-height: 1.32; break-inside: avoid; }}
th {{ font: 700 8.2pt/1.3 {sans}; color: #2A353D; text-align: left;
      text-transform: uppercase; letter-spacing: 0.45pt;
      border-bottom: 0.9pt solid #2A353D; padding: 0 2mm 1.3mm 0; }}
td {{ border-bottom: 0.35pt solid #d6dee2; padding: 1.3mm 2mm 1.3mm 0;
      vertical-align: top; hyphens: none; }}
th:last-child, td:last-child {{ padding-right: 0; }}
tr:last-child td {{ border-bottom: 0.7pt solid #b9c4ca; }}

/* The identity block (a–e) reads as a key/value list, not a grid. */
body > table:first-of-type {{ font-size: 9.4pt; margin-top: 0; }}
body > table:first-of-type td:first-child {{ font: 700 8.6pt/1.4 {sans};
      color: #2B8C72; width: 26mm; text-transform: uppercase; letter-spacing: 0.3pt;
      padding-top: 1.7mm; }}
body > table:first-of-type td:first-child strong {{ color: inherit; }}

hr {{ border: none; border-top: 0.5pt solid #d6dee2; margin: 4mm 0; }}
a {{ color: #37675D; text-decoration: none; }}
"""


def strip_internal(md: str) -> str:
    return FENCE.sub("", md).strip()


def inline(text: str) -> str:
    """Escape, then apply the inline Markdown this corpus actually uses."""
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", out)
    return out


def render(md: str) -> str:
    """Minimal Markdown to HTML, for the subset these documents use."""
    lines, out, i = md.split("\n"), [], 0
    para: list[str] = []

    def flush() -> None:
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):                       # fenced code
            flush()
            i += 1
            block = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                block.append(html.escape(lines[i], quote=False))
                i += 1
            out.append("<pre><code>" + "\n".join(block) + "</code></pre>")
        elif not stripped:
            flush()
        elif stripped.startswith("#"):                       # heading
            flush()
            level = len(stripped) - len(stripped.lstrip("#"))
            out.append(f"<h{level}>{inline(stripped[level:].strip())}</h{level}>")
        elif set(stripped) <= {"-"} and len(stripped) >= 3:  # horizontal rule
            flush()
            out.append("<hr>")
        elif stripped.startswith("|"):                       # table
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            i -= 1
            # A separator row (---|---) marks the row above it as the header.
            # A header whose cells are all empty is a layout table, not a
            # headed one: render every row as a body row so no blank band
            # appears above it.
            body = [r for r in rows if not all(set(c) <= {"-", ":"} and c for c in r)]
            has_head = (len(rows) > 1 and rows[1] is not body[1 if len(body) > 1 else 0]
                        and any(c for c in body[0]))
            if body and not has_head and not any(c for c in body[0]):
                body = body[1:]
            cells = []
            for n, row in enumerate(body):
                tag = "th" if (n == 0 and has_head) else "td"
                cells.append("<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in row) + "</tr>")
            out.append("<table>" + "".join(cells) + "</table>")
        elif re.match(r"^[-*] ", stripped) or re.match(r"^\d+\. ", stripped):
            flush()
            ordered = bool(re.match(r"^\d+\. ", stripped))
            items: list[str] = []
            while i < len(lines):
                s = lines[i].strip()
                if re.match(r"^[-*] ", s) or re.match(r"^\d+\. ", s):
                    items.append(re.sub(r"^([-*]|\d+\.) ", "", s))
                elif s and lines[i].startswith(("  ", "\t")):
                    items[-1] += " " + s                     # continuation line
                else:
                    break
                i += 1
            i -= 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
        else:
            para.append(stripped)
        i += 1

    flush()
    return "\n".join(out)


def first_tag(markup: str, tag: str) -> str:
    m = re.search(rf"<{tag}\b[^>]*>(.*?)</{tag}>", markup, re.DOTALL)
    return m.group(1) if m else ""


def strip_tags(markup: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", markup)).strip()


def css_string(text: str) -> str:
    """Quote a CSS string literal for a @page margin box."""
    return text.replace("\\", "\\\\").replace('"', '\\"')


def masthead(markup: str, logo: Path | None) -> str:
    """Wrap the opening <h1> (+ an immediately following <h2> used as the
    subtitle) in a title block, with the brand lockup inlined above it."""
    m = re.match(r"\s*(<h1>.*?</h1>)\s*(<h2>.*?</h2>)?", markup, re.DOTALL)
    if not m:
        return markup
    svg = ""
    if logo is not None:
        path = logo if logo.is_absolute() else ROOT / logo
        if path.exists():
            # Strip any XML prolog; an inline <svg> element is what we want.
            svg = re.sub(r"<\?xml.*?\?>", "", path.read_text(encoding="utf-8")).strip()
    subtitle = m.group(2) or ""
    if subtitle:  # the subtitle is prose, not a section heading
        subtitle = subtitle.replace("<h2>", '<h2 class="subtitle">', 1)
    block = f'<div class="masthead">{svg}{m.group(1)}{subtitle}</div>'
    return block + markup[m.end():]


def find_chrome(explicit: str | None) -> str:
    for cand in ([explicit] if explicit else []) + CHROME_CANDIDATES:
        if cand and (Path(cand).exists() or shutil.which(cand)):
            return cand
    sys.exit("✗ no Chrome/Chromium binary found. Pass --chrome /path/to/binary")


def page_count(pdf: Path) -> int:
    """Count pages without a PDF library: /Type /Page objects, minus /Pages."""
    raw = pdf.read_bytes()
    counts = re.findall(rb"/Count\s+(\d+)", raw)
    if counts:
        return max(int(c) for c in counts)
    return len(re.findall(rb"/Type\s*/Page[^s]", raw))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("source", type=Path, help="Markdown file to render")
    ap.add_argument("-o", "--out", type=Path, help="output PDF (default: alongside source)")
    ap.add_argument("--max-pages", type=int, default=5, help="hard page cap (default: 5)")
    ap.add_argument("--chrome", help="path to a Chrome/Chromium binary")
    ap.add_argument("--logo", type=Path, default=Path("brand/logo.svg"),
                    help="SVG inlined above the title (default: brand/logo.svg if present)")
    ap.add_argument("--footer", help="running footer text (default: the document title)")
    ap.add_argument("--keep-html", action="store_true", help="keep the intermediate HTML")
    args = ap.parse_args()

    src = args.source if args.source.is_absolute() else ROOT / args.source
    if not src.exists():
        sys.exit(f"✗ not found: {src}")
    out = args.out or src.with_suffix(".pdf")

    body = render(strip_internal(src.read_text(encoding="utf-8")))
    title = strip_tags(first_tag(body, "h1")) or src.stem
    body, css = masthead(body, args.logo), CSS_TEMPLATE.format(
        sans=SANS, footer=css_string(args.footer or title))
    page = (f"<!doctype html><html lang=pt><head><meta charset=utf-8>"
            f"<title>{html.escape(title)}</title><style>{css}</style>"
            f"</head><body>{body}</body></html>")

    workdir = Path(tempfile.mkdtemp(prefix="gpai-submission-"))
    html_path = (src.with_suffix(".html") if args.keep_html else workdir / "submission.html")
    html_path.write_text(page, encoding="utf-8")

    chrome = find_chrome(args.chrome)
    proc = subprocess.run(
        [chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer",
         f"--user-data-dir={workdir / 'profile'}",
         f"--print-to-pdf={out}", html_path.as_uri()],
        capture_output=True, text=True, timeout=180,
    )
    if not out.exists():
        sys.exit(f"✗ Chrome produced no PDF\n{proc.stderr.strip()[:800]}")

    pages = page_count(out)
    size_kb = out.stat().st_size / 1024
    rel = out.relative_to(ROOT) if out.is_relative_to(ROOT) else out
    print(f"→ {rel}  ({pages} page(s), {size_kb:.0f} KB)")
    if args.keep_html:
        print(f"→ {html_path}")

    if pages > args.max_pages:
        print(f"✗ OVER THE LIMIT: {pages} pages > {args.max_pages} allowed. "
              f"Cut text in the source and rebuild. Do not submit this file.", file=sys.stderr)
        return 1
    print(f"✓ within the {args.max_pages}-page limit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
