"""Builds the booklet from src/*.md into:
  README.md     readable directly on GitHub (right-to-left text, left-to-right code)
  jozveh.html   one self-contained page (fonts embedded), also the print source
  The PDF is made from jozveh.html by make_pdf.js.

Run:  python build.py [path-to-Vazirmatn-webfonts-dir]
"""
import base64
import pathlib
import re
import sys

import markdown
from bs4 import BeautifulSoup, NavigableString

HERE = pathlib.Path(__file__).parent
SRC = sorted((HERE / "src").glob("*.md"))
TITLE = "جزوه‌ی نهایی: مهندس نرم‌افزار اکوسیستم‌های داده"

LABELS = {"تعریف.": "def", "توضیح.": "exp", "انواع.": "kinds", "ربط به شغل.": "job",
          "مثال.": "ex", "نکته‌ی مصاحبه.": "tip", "آلمانی.": "de", "اجرای واقعی.": "run"}

# a parenthesised group without Persian letters, e.g. (Data Space)
PAREN = re.compile(r"\((?=[^()\u0600-\u06FF]*[A-Za-z\u00C0-\u024F])[^()\u0600-\u06FF]+\)")
# a bare run of Latin text that starts and ends with a letter, digit or closing bracket
LATIN = re.compile(r"[A-Za-z\u00C0-\u024F0-9»„“][A-Za-z\u00C0-\u024F0-9 \-_/.:,;+#&'\"=%@*!?|→<>{}\[\]»«„“”’–—]*[A-Za-z\u00C0-\u024F0-9\]}%«”]|[A-Za-z\u00C0-\u024F]")


def isolate_latin(soup):
    """Wrap Latin runs in <bdi> so mixed Persian/Latin lines keep the right order."""
    for node in list(soup.find_all(string=True)):
        if not isinstance(node, NavigableString) or node.find_parent(["pre", "code", "style", "script", "bdi"]):
            continue
        if node.find_parent(class_="ltr"):          # a block that is already left-to-right as a whole
            continue
        text = str(node)
        if not re.search(r"[A-Za-z]", text):
            continue
        pieces, pos = [], 0
        for m in re.finditer(f"{PAREN.pattern}|{LATIN.pattern}", text):
            if not re.search(r"[A-Za-z]", m.group(0)):
                continue
            pieces.append(text[pos:m.start()])
            tag = soup.new_tag("bdi", dir="ltr")
            if len(m.group(0)) <= 42:
                tag["class"] = "nw"                 # short terms stay on one line
            tag.string = m.group(0)
            pieces.append(tag)
            pos = m.end()
        if not pieces:
            continue
        pieces.append(text[pos:])
        new_nodes = [NavigableString(x) if isinstance(x, str) else x for x in pieces if x != ""]
        node.replace_with(new_nodes[0])
        prev = new_nodes[0]
        for new in new_nodes[1:]:
            prev.insert_after(new)
            prev = new


def mark_ltr_blocks(soup):
    """Blocks without any Persian letters (English quotes, Latin-only cells) read left-to-right."""
    for el in soup.find_all(["p", "li", "td", "th"]):
        text = el.get_text()
        if re.search(r"[A-Za-z]", text) and not re.search(r"[\u0600-\u06FF]", text):
            el["dir"] = "ltr"
            el["class"] = el.get("class", []) + ["ltr"]


def label_paragraphs(soup):
    for p in soup.find_all("p"):
        first = p.find(True)
        if first and first.name == "strong" and p.contents and p.contents[0] is first:
            cls = LABELS.get(first.get_text().strip())
            if cls:
                p["class"] = p.get("class", []) + ["lbl", "lbl-" + cls]


def build_html(text, font_dir):
    counter = {"n": 0}

    def slug(value, sep):
        counter["n"] += 1
        return f"s{counter['n']}"

    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists", "attr_list"],
                           extension_configs={"toc": {"slugify": slug, "toc_depth": "1-2"}})
    body = md.convert(text.replace("[[TOC]]", "[TOC]"))
    soup = BeautifulSoup(body, "html.parser")
    label_paragraphs(soup)
    for table in soup.find_all("table"):
        wrap = soup.new_tag("div", **{"class": "tablewrap"})
        table.wrap(wrap)
    mark_ltr_blocks(soup)
    isolate_latin(soup)
    for code in soup.find_all("code"):              # short inline code stays on one line
        if not code.find_parent("pre") and len(code.get_text()) <= 36:
            code["class"] = code.get("class", []) + ["nw"]

    fonts = ""
    if font_dir:
        for weight, name in ((400, "Regular"), (600, "SemiBold"), (700, "Bold")):
            data = base64.b64encode((pathlib.Path(font_dir) / f"Vazirmatn-{name}.woff2").read_bytes()).decode()
            fonts += (f"@font-face{{font-family:'Vazirmatn';font-weight:{weight};font-style:normal;"
                      f"src:url(data:font/woff2;base64,{data}) format('woff2');}}\n")
    css = (HERE / "style.css").read_text(encoding="utf-8")
    return (f'<!doctype html>\n<html lang="fa" dir="rtl">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{TITLE}</title>\n'
            f"<style>\n{fonts}{css}\n</style>\n</head>\n<body>\n<main>\n{soup}\n</main>\n</body>\n</html>\n")


def build_github(text):
    """GitHub renders Markdown left-to-right. Wrap Persian blocks in rtl divs; keep code blocks and
    blocks without Persian letters (English quotes, Latin-only tables) outside so they read normally."""
    text = text.replace("[[TOC]]", "")
    out, rtl = [], []

    def flush():
        if rtl:
            out.append('<div dir="rtl">\n\n' + "\n\n".join(rtl) + "\n\n</div>")
            rtl.clear()

    for part in re.split(r"(^```.*?^```[ \t]*$)", text, flags=re.S | re.M):
        if part.startswith("```"):
            flush()
            out.append(part)
            continue
        for block in re.split(r"\n\s*\n", part):
            if not block.strip():
                continue
            if re.search(r"[\u0600-\u06FF]", block) or block.lstrip().startswith("#"):
                rtl.append(block.strip("\n"))
            else:
                flush()
                out.append(block.strip("\n"))
    flush()
    return "\n\n".join(out) + "\n"


if __name__ == "__main__":
    font_dir = sys.argv[1] if len(sys.argv) > 1 else None
    text = "\n\n".join(p.read_text(encoding="utf-8").strip() for p in SRC) + "\n"
    (HERE / "jozveh.html").write_text(build_html(text, font_dir), encoding="utf-8")
    (HERE / "README.md").write_text(build_github(text), encoding="utf-8")
    words = len(text.split())
    print(f"built from {len(SRC)} files, {words} words -> jozveh.html, README.md")
