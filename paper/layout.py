"""Vector typography and figure primitives. Distances are points from the top left."""

import math
import re
from pathlib import Path
from xml.sax.saxutils import escape

import matplotlib
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

from .metadata import APP, BASE

W, H = 612, 792
L, R = 46, 566
B = R - L
INK = "#142e36"
TEXT = "#1a333c"
SLATE = "#425e68"
LIGHT = "#d5e1e0"
PALE = "#eff5f3"
WHITE = "#ffffff"
TEAL = "#006d62"
GOLD = "#99501e"
PURPLE = "#65468b"
SEA = "#e6f4ef"
SAND = "#fcf1e7"
SEX = {"men": TEAL, "women": PURPLE}
S = "LWC-Sans"
SB = "LWC-SansBold"
T = "LWC-Serif"
TB = "LWC-SerifBold"
TI = "LWC-SerifItalic"
M = "LWC-Mono"


def fonts():
    folder = Path(matplotlib.get_data_path()) / "fonts" / "ttf"
    for face, file in [
        (S, "DejaVuSans"),
        (SB, "DejaVuSans-Bold"),
        (T, "STIXGeneral"),
        (TB, "STIXGeneralBol"),
        (TI, "STIXGeneralItalic"),
        (M, "DejaVuSansMono"),
    ]:
        pdfmetrics.registerFont(TTFont(face, str(folder / (file + ".ttf"))))
    pdfmetrics.registerFontFamily(T, normal=T, bold=TB, italic=TI)


def width(txt, font, size):
    return pdfmetrics.stringWidth(str(txt), font, size)


def wrap(s, w, font, size):
    words = s.split()
    current = []
    result = []
    line = 0
    space = width(" ", font, size)
    for word in words:
        dx = width(word, font, size)
        if dx > w + 0.1:
            raise ValueError(f"Line cannot fit {word}")
        if current and dx + space + line > w:
            result.append(" ".join(current))
            current = []
            line = 0
        if current:
            line += space
        current.append(word)
        line += dx
    if current:
        result.append(" ".join(current))
    return result


class Document:
    def __init__(self, path, info, total, sections=()):
        fonts()
        path.parent.mkdir(exist_ok=True, parents=True)
        self.c = Canvas(str(path), pagesize=(W, H), pageCompression=1, invariant=1, lang="en")
        self.info = info
        self.total = total
        self.n = 0
        self.sections = {key: i for i, key in enumerate(sections, 1)}
        self.figures = self.tables = 0
        self.c.setAuthor(", ".join(info["authors"]))
        self.c.setTitle(APP + " • " + info["version"])
        self.c.setCreator("LongevityWorldClock · GitHub Actions")
        self.c.setSubject("Mortality among peers in population studies and clinical cohorts")
        self.c.setKeywords(
            "mortality, concordance, NHANES, CRELES, Hidaka, Nomura, age adjustment, biomarker, internal validation"
        )
        self.c.showOutline()
        self.high = 0
        self.extents = []

    def box(self, x, y, w, h, color=PALE):
        self.c.setFillColor(HexColor(color))
        self.c.rect(x, H - y - h, w, h, stroke=0, fill=1)

    def line(self, x1, y1, x2, y2, stroke=LIGHT, lw=0.65, dash=None):
        self.c.setStrokeColor(HexColor(stroke))
        self.c.setLineWidth(lw)
        self.c.setDash(dash or [])
        self.c.line(x1, H - y1, x2, H - y2)

    def dot(self, x, y, r, fill=TEAL, stroke=None, lw=0.7):
        self.c.setFillColor(HexColor(fill))
        if stroke:
            self.c.setStrokeColor(HexColor(stroke))
            self.c.setLineWidth(lw)
            self.c.setDash([])
        self.c.circle(x, H - y, r, fill=1, stroke=bool(stroke))

    def path(self, points, stroke=TEAL, lw=1.6, fill=None, dash=None):
        c = self.c
        c.saveState()
        curve = c.beginPath()
        curve.moveTo(points[0][0], H - points[0][1])
        for x, y in points[1:]:
            curve.lineTo(x, H - y)
        if fill:
            curve.close()
            c.setFillColor(HexColor(fill))
        c.setDash(dash or [])
        c.setStrokeColor(HexColor(stroke))
        c.setLineWidth(lw)
        c.setLineJoin(1)
        c.setLineCap(1)
        c.drawPath(curve, stroke=bool(lw), fill=bool(fill))
        c.restoreState()

    def text(
        self, x, y, txt, font=S, size=9, color=INK, align="left", limit=None, url=None, body=True
    ):
        txt = str(txt)
        if not math.isfinite(y) or "\n" in txt:
            raise ValueError("One baseline per call")
        w = width(txt, font, size)
        start = x - w * {"left": 0, "right": 1, "center": 0.5}[align]
        if start < 9 or start + w > W - 9 or (limit is not None and w > limit + 0.01):
            raise ValueError(f"p{self.n} {w:.1f}pt exceeds {limit}pt: {txt}")
        face = pdfmetrics.getFont(font).face
        missing = {c for c in txt if ord(c) not in face.charToGlyph}
        if missing:
            raise ValueError(f"Unsupported glyphs {missing} in {font} ({txt})")
        self.c.setFont(font, size)
        self.c.setFillColor(HexColor(color))
        self.c.drawString(start, H - y, txt)
        if url and url.startswith("#"):
            page = self.sections[url[1:]]
            self.c.linkRect(
                txt,
                f"p{page}",
                (start, H - y - 3, start + w, H - y + size),
                relative=0,
                thickness=0,
            )
        elif url:
            self.c.linkURL(
                url, (start, H - y - 2, start + w, H - y + size), relative=0, thickness=0
            )
        if body:
            self.high = max(self.high, y + size * 0.22)
            if self.high > 743:
                raise ValueError(f"p{self.n} too tall ({self.high:.1f}) {txt}")

    def para(self, y, s, x=L, w=B, font=T, size=11.8, lead=15.2, color=TEXT):
        for row in wrap(s, w, font, size):
            self.text(x, y, row, font, size, color, limit=w)
            y += lead
        return y

    def note(self, y, s, x=L, w=B):
        return self.para(y, s, x, w, S, 8.65, 12.2, SLATE)

    def abstract(self, y, paragraphs):
        """Keep emphasis and hard line breaks in the shared Markdown paragraphs."""
        style = ParagraphStyle(
            "Abstract", fontName=T, fontSize=11.8, leading=14, textColor=HexColor(TEXT)
        )
        y -= style.fontSize
        for paragraph in paragraphs:
            body = escape(paragraph).replace("\\\n", "<br/>")
            body = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", body)
            body = re.sub(r"\*([^*]+)\*", r"<i>\1</i>", body)
            block = Paragraph(body, style)
            _, height = block.wrap(B, H - y)
            y += height
            block.drawOn(self.c, L, H - y)
            y += 4
        return y

    def heading(self, y, s, x=L):
        self.text(x, y, s, SB, 11.55, INK)
        return y + 19

    def kicker(self, y, s, x=L, color=TEAL):
        self.text(x, y, s.upper(), SB, 8.1, color)
        return y + 18

    def figure(self, y, description):
        self.figures += 1
        return self.kicker(y, f"Figure {self.figures}   /   {description}")

    def table_title(self, y, description):
        self.tables += 1
        return self.kicker(y, f"Table {self.tables}   /   {description}")

    def jump(self, x, y, page, label, align="left"):
        label = f"{label}   /   p. {self.sections[page]}"
        self.text(x, y, label, SB, 8.5, TEAL, align, url="#" + page)

    def table(
        self, y, headers, rows, widths, *, right=None, emphasis=(), fs=9.2, hs=8.35, rh=21, x=L
    ):
        # y is the top of the header, return position below the last rule.
        w = sum(widths)
        if x + w > R + 0.1:
            raise ValueError("Table exceeds page measure")
        right = set(range(1, len(headers))) if right is None else set(right)

        def cells(labels, pos, ft, size, ink):
            a = x
            for i, (t, p) in enumerate(zip(labels, widths, strict=True)):
                self.text(
                    a + p - 6 if i in right else a + 6,
                    pos,
                    t,
                    ft,
                    size,
                    ink,
                    "right" if i in right else "left",
                    p - 11,
                )
                a += p

        self.box(x, y, w, 21, INK)
        cells(headers, y + 14, SB, hs, WHITE)
        y += 21
        for i, row in enumerate(rows):
            highlight = i in emphasis
            if highlight or i % 2:
                self.box(x, y, w, rh, SEA if highlight else PALE)
            cells(
                row,
                y + rh * 0.50 + fs * 0.35,
                SB if highlight else S,
                fs,
                TEAL if highlight else INK,
            )
            y += rh
        self.line(x, y, x + w, y, SLATE, 0.5)
        return y

    def begin(self, section, title, lead=None, *, display=True):
        if self.n:
            self.extents.append(round(self.high))
            self.c.showPage()
        self.n += 1
        self.high = 0
        dest = f"p{self.n}"
        self.c.bookmarkPage(dest)
        entry = (
            f"{section.split('   /')[0]}  ·  {title}"
            if section.startswith(("Step ", "Steps "))
            else title
        )
        self.c.addOutlineEntry(entry, dest)
        self.box(L, 25, 13, 3.2, TEAL)
        self.box(L + 16, 25, 4, 3.2, GOLD)
        self.text(L + 27, 30, "LONGEVITY WORLD CLOCK", SB, 8.35, TEAL, url=BASE, body=False)
        self.text(R, 30, section.upper(), SB, 8.05, SLATE, "right", limit=B - 165, body=False)
        self.line(L, 41, R, 41, LIGHT, 0.7)
        self.line(L, 754, R, 754, LIGHT, 0.7)
        self.text(
            L,
            770,
            self.info["version"],
            SB,
            8,
            INK,
            url=BASE + "/releases/tag/" + self.info["version"],
            body=False,
        )
        self.text(
            L + 96, 770, "Research preprint    /    Seeking feedback", S, 8, SLATE, body=False
        )
        if "contents" in self.sections and self.n != self.sections["contents"]:
            self.text(R - 80, 770, "Contents", SB, 8.0, TEAL, "right", url="#contents", body=False)
        self.text(R, 770, f"{self.n:02}   /   {self.total:02}", M, 8.2, SLATE, "right", body=False)
        if display:
            self.text(L, 79, title, TB, 27, INK, limit=B)
        if lead:
            return self.para(103, lead, size=13, font=TI, lead=16, color=SLATE) + 11
        return 107

    def source(self, fn):
        return f"{BASE}/blob/{self.info['version']}/{fn}"

    def end(self):
        self.extents.append(round(self.high))
        if self.n != self.total:
            raise ArithmeticError(f"Expected {self.total} got {self.n} pages")
        self.c.save()
        print("Text lower edges (pt)", self.extents)
