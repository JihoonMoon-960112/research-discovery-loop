#!/usr/bin/env python3
"""Build an Apple-DESIGN.md-styled summary deck from research-loop report slides.

Logo is NEVER generated — each slide carries a text placeholder "[LOGO]" (top-left)
for the user to replace with their own image.

Usage:
    python3 build_report_ppt.py slides.json out.pptx

slides.json = list of slide objects:
  {"type":"title","canvas":"parchment","title":"...","subtitle":"..."}
  {"type":"content","canvas":"white|parchment|dark","title":"...","bullets":["...","..."]}

Tokens (Apple DESIGN.md): accent #0066cc / on-dark #2997ff, ink #1d1d1f,
canvas #ffffff / parchment #f5f5f7 / dark #1d1d1f. Font SF Pro Display/Text
(PowerPoint substitutes system-ui if unavailable).

Requires python-pptx:  pip install python-pptx
"""
import sys, json

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
except ImportError:
    sys.exit("python-pptx not installed — run: pip install python-pptx")

# Apple DESIGN.md tokens
ACCENT      = RGBColor(0x00, 0x66, 0xcc)
ACCENT_DARK = RGBColor(0x29, 0x97, 0xff)
INK         = RGBColor(0x1d, 0x1d, 0x1f)
INK_MUTED   = RGBColor(0x7a, 0x7a, 0x7a)
WHITE       = RGBColor(0xff, 0xff, 0xff)
PARCHMENT   = RGBColor(0xf5, 0xf5, 0xf7)
DARK_TILE   = RGBColor(0x1d, 0x1d, 0x1f)
BODY_MUTED_DARK = RGBColor(0xcc, 0xcc, 0xcc)
FONT_DISPLAY = "SF Pro Display"
FONT_TEXT    = "SF Pro Text"

CANVAS = {"white": WHITE, "parchment": PARCHMENT, "dark": DARK_TILE}


def _fill(slide, color):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color


def _box(slide, l, t, w, h):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tb.text_frame.word_wrap = True
    return tb.text_frame


def _set(p, text, size, color, font=FONT_TEXT, bold=False, spacing=None):
    p.text = text
    r = p.runs[0]
    r.font.size = Pt(size); r.font.color.rgb = color
    r.font.name = font; r.font.bold = bold


def _logo(slide, on_dark):
    tf = _box(slide, 0.45, 0.35, 2.2, 0.5)
    _set(tf.paragraphs[0], "[LOGO]", 14,
         BODY_MUTED_DARK if on_dark else INK_MUTED, font=FONT_TEXT, bold=True)


def add_title(prs, s):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    canvas = CANVAS.get(s.get("canvas", "parchment"), PARCHMENT)
    on_dark = s.get("canvas") == "dark"
    _fill(slide, canvas)
    _logo(slide, on_dark)
    tf = _box(slide, 1.0, 2.6, 11.3, 2.8)
    _set(tf.paragraphs[0], s.get("title", ""), 54, WHITE if on_dark else INK,
         font=FONT_DISPLAY, bold=True)
    if s.get("subtitle"):
        p = tf.add_paragraph()
        _set(p, s["subtitle"], 26, BODY_MUTED_DARK if on_dark else INK_MUTED,
             font=FONT_DISPLAY)
    return slide


def add_content(prs, s):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    on_dark = s.get("canvas") == "dark"
    _fill(slide, CANVAS.get(s.get("canvas", "white"), WHITE))
    _logo(slide, on_dark)
    ink = WHITE if on_dark else INK
    muted = BODY_MUTED_DARK if on_dark else INK_MUTED
    accent = ACCENT_DARK if on_dark else ACCENT
    # title
    th = _box(slide, 1.0, 1.0, 11.3, 1.3)
    _set(th.paragraphs[0], s.get("title", ""), 34, ink, font=FONT_DISPLAY, bold=True)
    # bullets
    bf = _box(slide, 1.0, 2.7, 11.3, 4.4)
    first = True
    for b in s.get("bullets", []):
        p = bf.paragraphs[0] if first else bf.add_paragraph()
        first = False
        p.space_after = Pt(14)
        _set(p, "— " + b, 18, ink, font=FONT_TEXT)
    if s.get("note"):
        nf = _box(slide, 1.0, 6.7, 11.3, 0.6)
        _set(nf.paragraphs[0], s["note"], 14, muted, font=FONT_TEXT)
    return slide


def main(argv):
    slides = json.load(open(argv[0]))
    out = argv[1]
    prs = Presentation()
    prs.slide_width = Inches(13.333)   # 16:9
    prs.slide_height = Inches(7.5)
    for s in slides:
        (add_title if s.get("type") == "title" else add_content)(prs, s)
    prs.save(out)
    print(f"wrote {out} ({len(slides)} slides, Apple DESIGN.md style, [LOGO] placeholders)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__); sys.exit(1)
    main(sys.argv[1:])
