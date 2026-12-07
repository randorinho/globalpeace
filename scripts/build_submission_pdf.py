"""Submission PDF builder — renders an application doc to a page-capped PDF.

Takes a Markdown file from docs/applications/, strips every block fenced as
`not-submitted` (internal status headers, compliance checklists, notes to
ourselves), renders the rest with print CSS, and prints it through headless
Chrome. No pandoc, no LaTeX, no pip install: the only dependency is a Chrome
or Chromium binary, which the submitting machine already has.

    python3 scripts/build_submission_pdf.py docs/applications/<file>.md
    python3 scripts/build_submission_pdf.py <file>.md --max-pages 5
    python3 scripts/build_submission_pdf.py <file>.md --keep-html

**The page cap is enforced, not advised.** Award regulations impose hard page
limits — APDSI's Prémio Transformação Digital allows 5 A4 pages (Art. 4.º,
n.º 3) — and a submission silently one page over is a submission at risk of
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
CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "google-chrome",
    "chromium",
    "chromium-browser",
]

# Print CSS. Dense but readable: an A4 page of 10.5pt Georgia at these margins
# holds a submission without looking like it is hiding from a page limit.
CSS = """
@page { size: A4; margin: 15mm 16mm; }
* { box-sizing: border-box; }
body { font: 10.5pt/1.42 Georgia, "Times New Roman", serif; color: #14181d;
       margin: 0; -webkit-print-color-adjust: exact; }
h1 { font-size: 17pt; line-height: 1.2; margin: 0 0 2mm; letter-spacing: -0.2pt; }
h2 { font-size: 12.5pt; margin: 5mm 0 1.5mm; padding-bottom: 1mm;
     border-bottom: 0.6pt solid #c8d0d8; break-after: avoid; }
h3 { font-size: 11pt; margin: 4mm 0 1.2mm; color: #1d4f6c; break-after: avoid; }
p { margin: 0 0 2.2mm; text-align: justify; hyphens: auto; }
ul, ol { margin: 0 0 2.2mm; padding-left: 5mm; }
li { margin-bottom: 1mm; }
strong { color: #0d1117; }
code { font: 9pt/1.3 "SF Mono", Menlo, Consolas, monospace; background: #eef2f5;
       padding: 0.3mm 0.9mm; border-radius: 1.2pt; }
pre { font: 8.6pt/1.35 "SF Mono", Menlo, Consolas, monospace; background: #f4f7f9;
      border-left: 2pt solid #1d4f6c; padding: 2mm 2.5mm; margin: 0 0 2.4mm;
      white-space: pre-wrap; break-inside: avoid; }
pre code { background: none; padding: 0; font-size: inherit; }
table { width: 100%; border-collapse: collapse; margin: 0 0 2.8mm;
        font-size: 9.2pt; break-inside: avoid; }
th { background: #eaeff3; text-align: left; font-weight: 700; }
th, td { border: 0.4pt solid #c8d0d8; padding: 1.1mm 1.6mm; vertical-align: top; }
hr { border: none; border-top: 0.6pt solid #c8d0d8; margin: 4mm 0; }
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
    """Minimal Markdown → HTML for the subset these documents use."""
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
            body = [r for r in rows if not all(set(c) <= {"-", ":"} and c for c in r)]
            has_head = len(rows) > 1 and rows[1] is not body[1 if len(body) > 1 else 0]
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


def find_chrome(explicit: str | None) -> str:
    for cand in ([explicit] if explicit else []) + CHROME_CANDIDATES:
        if cand and (Path(cand).exists() or shutil.which(cand)):
            return cand
    sys.exit("✗ no Chrome/Chromium binary found — pass --chrome /path/to/binary")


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
    ap.add_argument("--keep-html", action="store_true", help="keep the intermediate HTML")
    args = ap.parse_args()

    src = args.source if args.source.is_absolute() else ROOT / args.source
    if not src.exists():
        sys.exit(f"✗ not found: {src}")
    out = args.out or src.with_suffix(".pdf")

    body = render(strip_internal(src.read_text(encoding="utf-8")))
    title = html.escape(src.stem)
    page = (f"<!doctype html><html lang=pt><head><meta charset=utf-8>"
            f"<title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>")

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
              f"Cut text in the source and rebuild — do not submit this file.", file=sys.stderr)
        return 1
    print(f"✓ within the {args.max_pages}-page limit")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
