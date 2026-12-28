"""Writes the CVs to site/docs (three in English, one in Spanish), each as a one-page A4 PDF and Word file.
Needs: python-docx, Playwright for Node with Chromium, LibreOffice (only to count the Word pages).
The PDF carries the photo; the Word file leaves it out, for forms that ask for a plain CV.
Fonts: python scripts/cv/build.py FONT_DIR, where FONT_DIR holds @fontsource/dm-sans and @fontsource/plus-jakarta-sans."""
import re, sys, html, subprocess, pathlib, tempfile
from content import *
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
ROOT = pathlib.Path(__file__).resolve().parents[2]; OUT = ROOT / "site/docs"; FONTS = pathlib.Path(sys.argv[1]).resolve(); TMP = pathlib.Path(tempfile.mkdtemp())
HEADS = ("Profile", "Skills"); MARK = re.compile(r"\*\*(.+?)\*\*|\[([^\]]+)\]\(([^)]+)\)")

def parts(text):
    at = 0
    for m in MARK.finditer(text):
        if m.start() > at: yield text[at:m.start()], "", None
        yield (m[1], "b", None) if m[1] else (m[2], "a", m[3]); at = m.end()
    if at < len(text): yield text[at:], "", None

def rich(text): return "".join(f"<b>{html.escape(t)}</b>" if k == "b" else f'<a href="{html.escape(u)}">{html.escape(t)}</a>' if k == "a" else html.escape(t) for t, k, u in parts(text))

def page(cv):
    face = "".join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url('file://{FONTS}/{d}/files/{d}-latin-{w}-normal.woff2')}}" for n, d, ws in (("DM Sans", "dm-sans", (400, 500, 700)), ("Jakarta", "plus-jakarta-sans", (700,))) for w in ws)
    out = [f"""<!doctype html><html lang="{cv.get('lang', 'en')}"><meta charset="utf-8"><title>{NAME} CV: {cv['title']}</title><style>{face}
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;width:210mm;padding:13mm 16mm 0;font:400 {SIZE}pt/1.36 'DM Sans';color:#1d1d1f}}a{{color:#0066cc;text-decoration:none}}
h1{{font:700 23pt/1.1 Jakarta;margin:0;letter-spacing:-.02em}}.t{{color:#0066cc;font-weight:500;font-size:12pt;margin:1mm 0 1.4mm}}.c{{font-size:9.4pt;color:#48484a}}
h2{{font:700 9pt/1 Jakarta;letter-spacing:.09em;text-transform:uppercase;margin:3.6mm 0 1.8mm;padding-bottom:1.2mm;border-bottom:.3mm solid #d2d2d7}}p{{margin:0 0 .5mm}}
h3{{font:700 {SIZE}pt/1.36 'DM Sans';margin:0;display:flex;justify-content:space-between;gap:5mm}}h3 span{{font-weight:400;color:#6e6e73;white-space:nowrap}}.s{{color:#6e6e73;font-size:9.4pt}}.j{{margin-bottom:1.9mm}}
ul{{margin:.4mm 0 0;padding-left:4.2mm}}li{{margin:0 0 .35mm}}.ph{{position:absolute;top:0;right:0;width:43mm;height:46mm;background:#e4edf8;border-radius:0 0 0 4mm;padding:7mm 7mm 0 6.5mm}}.ph img{{width:28.5mm;height:34mm;object-fit:cover;object-position:50% 12%;border-radius:2mm;display:block}}</style><body><div class="ph"><img src="file://{ROOT}/site/img/joshua-bankole-portrait.jpg" alt="{NAME}"></div><h1>{NAME}</h1><p class="t">{cv['title']}</p><p class="c">{cv.get('place', PLACE)}</p><p class="c">{rich(CONTACT)}</p><p class="c">{rich(cv['links'])}</p>
<h2>{cv.get('heads', HEADS)[0]}</h2><p>{rich(cv['profile'])}</p><h2>{cv.get('heads', HEADS)[1]}</h2>"""]
    out += [f"<p><b>{html.escape(a)}:</b> {html.escape(b)}</p>" for a, b in cv["skills"]]
    for head, jobs in cv["sections"] + [cv.get("education", EDUCATION)]:
        out.append(f"<h2>{head}</h2>")
        for t, when, sub, pts in jobs:
            out.append(f'<div class="j"{"" if pts else " style=margin-bottom:.4mm"}><h3>{html.escape(t)}<span>{when}</span></h3>' + (f'<p class="s">{rich(sub)}</p>' if sub else "") + ("<ul>" + "".join(f"<li>{rich(p)}</li>" for p in pts) + "</ul>" if pts else "") + "</div>")
    return "".join(out) + "</body></html>"

def word(cv, path):
    d = Document(); s = d.sections[0]; s.page_width, s.page_height = Mm(210), Mm(297); s.left_margin = s.right_margin = Mm(17); s.top_margin = Mm(13); s.bottom_margin = Mm(11)
    st = d.styles["Normal"]; st.font.name = "Calibri"; st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri"); st.font.size = Pt(11); st.paragraph_format.space_after = Pt(1); st.paragraph_format.space_before = Pt(0); st.paragraph_format.line_spacing = 1.0
    for n, z in (("Title", 22), ("Heading 1", 10.5), ("Heading 2", 11)):
        h = d.styles[n]; h.font.name = "Calibri"; h.font.size = Pt(z); h.font.bold = True; h.font.color.rgb = RGBColor(0x1D, 0x1D, 0x1F); f = h.element.rPr.rFonts
        for k in list(f.attrib): del f.attrib[k]
        for k in ("ascii", "hAnsi", "eastAsia", "cs"): f.set(qn("w:" + k), "Calibri")
        h.paragraph_format.space_before = Pt(7 if n == "Heading 1" else 0); h.paragraph_format.space_after = Pt(3 if n == "Heading 1" else 0); h.paragraph_format.line_spacing = 1.0
        for b in h.element.pPr.findall(qn("w:pBdr")): h.element.pPr.remove(b)
    def line(p):
        b = OxmlElement("w:pBdr"); x = OxmlElement("w:bottom")
        for k, v in (("val", "single"), ("sz", "4"), ("space", "2"), ("color", "D2D2D7")): x.set(qn("w:" + k), v)
        b.append(x); p._p.get_or_add_pPr().insert_element_before(b, "w:shd", "w:tabs", "w:suppressAutoHyphens", "w:spacing", "w:ind", "w:jc", "w:rPr")
    def put(p, text, size=None, grey=False):
        for t, k, u in parts(text):
            r = p.add_run(t); r.bold = True if k == "b" else None
            if size: r.font.size = Pt(size)
            if grey: r.font.color.rgb = RGBColor(0x5A, 0x5A, 0x5F)
            if k == "a":
                r.font.color.rgb = RGBColor(0, 0x66, 0xCC); a = OxmlElement("w:hyperlink"); a.set(qn("r:id"), p.part.relate_to(u, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)); a.append(r._r); p._p.append(a)
        return p
    d.core_properties.title = f"{NAME} CV: {cv['title']}"; d.core_properties.author = NAME
    d.add_paragraph(NAME, "Title"); p = d.add_paragraph(); r = p.add_run(cv["title"]); r.font.size = Pt(12); r.font.color.rgb = RGBColor(0, 0x66, 0xCC)
    for t in (cv.get("place", PLACE), CONTACT, cv["links"]): put(d.add_paragraph(), t, 10, True)
    def head(t): line(d.add_paragraph(t.upper(), "Heading 1"))
    head(cv.get("heads", HEADS)[0]); put(d.add_paragraph(), cv["profile"]); head(cv.get("heads", HEADS)[1])
    for a, b in cv["skills"]: put(d.add_paragraph(), f"**{a}:** {b}")
    for name, jobs in cv["sections"] + [cv.get("education", EDUCATION)]:
        head(name)
        for i, (t, when, sub, pts) in enumerate(jobs):
            p = d.add_paragraph(style="Heading 2"); p.add_run(t); p.paragraph_format.tab_stops.add_tab_stop(Mm(176), WD_TAB_ALIGNMENT.RIGHT); r = p.add_run("\t" + when); r.bold = False; r.font.color.rgb = RGBColor(0x5A, 0x5A, 0x5F)
            if i and pts: p.paragraph_format.space_before = Pt(5)
            if sub: put(d.add_paragraph(), sub, 10, True)
            for x in pts: q = put(d.add_paragraph(style="List Bullet"), x); q.paragraph_format.space_after = Pt(1); q.paragraph_format.left_indent = Mm(5); q.paragraph_format.first_line_indent = Mm(-4)
    d.save(path)

SIZE = 10.5; names = []
for key, cv in CVS.items():
    n = cv.get("file", f"Joshua_Bankole_{key}_CV"); names.append(n); (TMP / f"{n}.html").write_text(page(cv)); word(cv, OUT / f"{n}.docx")
js = f"""const{{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();for(const n of {names!r}){{const p=await b.newPage({{viewport:{{width:794,height:1123}}}});await p.goto('file://{TMP}/'+n+'.html');await p.evaluate(()=>document.fonts.ready);console.log(n,'text ends at',Math.round(await p.evaluate(()=>document.body.lastElementChild.getBoundingClientRect().bottom)),'of 1123');await p.pdf({{path:'{OUT}/'+n+'.pdf',preferCSSPageSize:true,printBackground:true,tagged:true}})}}await b.close()}})()"""
subprocess.run(["node", "-e", js], check=True); subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", TMP, *[OUT / f"{n}.docx" for n in names]], check=True, capture_output=True)
for n in names:
    for kind, f in (("PDF", OUT / f"{n}.pdf"), ("Word", TMP / f"{n}.pdf")): print(n, kind, re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", f], capture_output=True, text=True).stdout)[1], "page(s)")
print(TMP)
