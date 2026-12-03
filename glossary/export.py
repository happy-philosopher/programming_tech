import csv
import io
import json
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas as pdfcanvas


def build_csv(terms):
    """CSV с разделителем «;» и BOM — Excel откроет кириллицу без танцев."""
    buf = io.StringIO()
    writer = csv.writer(buf, delimiter=";")
    writer.writerow(["Название", "Подзаголовок", "Категория", "Уровень",
                     "Определение", "Как это работает", "Аналогия", "Теги", "Создано"])
    for t in terms:
        writer.writerow([
            t.title, t.subtitle,
            t.category.name if t.category else "",
            t.difficulty_label,
            t.definition, t.explanation, t.analogy,
            ", ".join(tag.name for tag in t.tags.all()),
            t.created_at.strftime("%d.%m.%Y"),
        ])
    return buf.getvalue().encode("utf-8-sig")


def build_json(terms):
    data = [
        {
            "title": t.title,
            "subtitle": t.subtitle,
            "slug": t.slug,
            "category": t.category.name if t.category else "",
            "difficulty": t.difficulty,
            "definition": t.definition,
            "explanation": t.explanation,
            "analogy": t.analogy,
            "tags": [tag.name for tag in t.tags.all()],
            "created_at": t.created_at.isoformat(),
        }
        for t in terms
    ]
    return json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8")


def build_pdf(terms):
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import cm
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

    font_dir = Path(__file__).resolve().parents[1] / "core" / "fonts"
    if "DejaVu" not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont("DejaVu", font_dir / "DejaVuSans.ttf"))
        pdfmetrics.registerFont(TTFont("DejaVu-Bold", font_dir / "DejaVuSans-Bold.ttf"))

    h1 = ParagraphStyle("H1", fontName="DejaVu-Bold", fontSize=18, spaceAfter=12)
    h2 = ParagraphStyle("H2", fontName="DejaVu-Bold", fontSize=13, spaceBefore=14, spaceAfter=4)
    text = ParagraphStyle("Text", fontName="DejaVu", fontSize=10, leading=14)
    muted = ParagraphStyle("Muted", fontName="DejaVu", fontSize=9, textColor="#666666")

    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf, pagesize=A4, title="Технологии программирования — глоссарий",
        leftMargin=2 * cm, rightMargin=2 * cm, topMargin=2 * cm, bottomMargin=2 * cm,
    )
    story = [Paragraph("Глоссарий терминов", h1)]
    for t in terms:
        meta = " · ".join(
            filter(None, [t.category.name if t.category else "", t.difficulty_label])
        )
        story.append(Paragraph(escape(t.title), h2))
        if meta:
            story.append(Paragraph(escape(meta), muted))
        story.append(Paragraph(escape(t.definition), text))
        story.append(Paragraph(escape(t.explanation), text))
        if t.analogy:
            story.append(Paragraph("Простыми словами: " + escape(t.analogy), muted))
        story.append(Spacer(1, 8))

    doc.build(story, canvasmaker=NumberedCanvas)
    return buf.getvalue()


class NumberedCanvas(pdfcanvas.Canvas):
    """Рисует колонтитулы на каждой странице после того, как известно их общее число."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self._draw_header_footer(total)
            super().showPage()
        super().save()

    def _draw_header_footer(self, total):
        width, height = self._pagesize
        self.saveState()
        self.setFont("DejaVu", 8)
        self.setFillColor("#666666")
        self.drawString(2 * cm, height - 1.2 * cm, "Технологии программирования")
        self.drawRightString(width - 2 * cm, height - 1.2 * cm, "https://programming-tech.ru")
        self.setStrokeColor("#cccccc")
        self.setLineWidth(0.5)
        self.line(2 * cm, height - 1.5 * cm, width - 2 * cm, height - 1.5 * cm)
        self.drawCentredString(width / 2, 1.2 * cm, f"Страница {self._pageNumber} из {total}")
        self.restoreState()
