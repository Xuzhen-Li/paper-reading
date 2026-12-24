"""Draw the paper-reading L1/L2/L3 workflow schematic.

Original schematic for the paper-reading repository.
License: CC0 1.0 (Original schematic generated for this repository).
Usage: python3 make_reading_levels_workflow.py OUTPUT.png
The output path must not already exist.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
if os.path.exists(OUT):
    sys.exit(f"refusing to overwrite {OUT}")

W, H = 1800, 1180
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
f_title = ImageFont.truetype(BOLD, 44)
f_head = ImageFont.truetype(BOLD, 32)
f_box = ImageFont.truetype(BOLD, 28)
f_txt = ImageFont.truetype(REG, 24)
f_small = ImageFont.truetype(REG, 21)

img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)

INK = (34, 40, 49)
LINE = (90, 99, 112)
BLUE = (222, 235, 247)
GREEN = (224, 240, 226)
AMBER = (252, 238, 214)
GREY = (240, 241, 243)


def box(x0, y0, x1, y1, fill, title, lines=(), tfont=f_box):
    d.rounded_rectangle([x0, y0, x1, y1], radius=16, fill=fill, outline=LINE, width=3)
    cx = (x0 + x1) / 2
    y = y0 + 18
    d.text((cx, y), title, font=tfont, fill=INK, anchor="ma")
    y += tfont.size + 12
    for ln in lines:
        d.text((cx, y), ln, font=f_txt, fill=INK, anchor="ma")
        y += f_txt.size + 8


def arrow(x0, y0, x1, y1):
    d.line([x0, y0, x1, y1], fill=LINE, width=4)
    import math
    ang = math.atan2(y1 - y0, x1 - x0)
    L = 18
    p1 = (x1 - L * math.cos(ang - 0.45), y1 - L * math.sin(ang - 0.45))
    p2 = (x1 - L * math.cos(ang + 0.45), y1 - L * math.sin(ang + 0.45))
    d.polygon([(x1, y1), p1, p2], fill=LINE)


d.text((W / 2, 36), "paper-reading: from one PDF to one reading note", font=f_title, fill=INK, anchor="ma")

# top row
box(80, 120, 520, 250, GREY, "One research PDF", ["text layer, main figures,", "optional supplements"])
box(680, 120, 1120, 250, BLUE, "Option card first", ["level, sections,", "depth, extras"])
box(1280, 120, 1720, 250, GREY, "Check the DOI", ["stop if a note for", "this DOI already exists"])
arrow(520, 185, 680, 185)
arrow(1120, 185, 1280, 185)

# branch
arrow(900, 250, 900, 330)
d.line([300, 330, 1500, 330], fill=LINE, width=4)

cols = [
    (80, 520, "L1 skim", GREEN, ["Claim and evidence only", "", "What the authors report,", "how far the data go,", "what the note infers"]),
    (680, 1120, "L2 standard", AMBER, ["Skim card with authors", "Short guide: background,", "design, 2-3 main results", "Number lookup", "Judgment", "No separate supplements", "unless asked"]),
    (1280, 1720, "L3 close reading", BLUE, ["Skim card, term table", "Full walkthrough in paper", "order, 3-6 main figures", "Methods flowchart", "Number lookup, judgment", "Excerpts, writing notes", "Related papers with DOI", "Panel crops under", "detail headings"]),
]
for x0, x1, title, fill, lines in cols:
    cx = (x0 + x1) / 2
    arrow(cx, 330, cx, 380)
    box(x0, 380, x1, 860, fill, title, lines, tfont=f_head)

# bottom
for x0, x1, *_ in cols:
    cx = (x0 + x1) / 2
    arrow(cx, 860, cx, 930)
d.line([300, 930, 1500, 930], fill=LINE, width=4)
arrow(900, 930, 900, 970)
box(480, 970, 1320, 1090, GREY, "Gate and preview", ["prose audit, figure count equals image links,", "open the preview and check captions"])

d.text((W - 30, H - 28), "Schematic drawn for this repository from paper-reading/SKILL.md. Not a paper figure.", font=f_small, fill=LINE, anchor="rs")

with open(OUT, "xb") as fh:
    img.save(fh, format="PNG")
print("wrote", OUT)
