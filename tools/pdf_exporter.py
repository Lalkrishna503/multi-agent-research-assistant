
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    ListFlowable,
    ListItem
)
from reportlab.lib import colors
from xml.sax.saxutils import escape
from io import BytesIO


def create_pdf_document(report):
    """
    Converts the generated research report
    into a downloadable PDF document.
    """

    file_buffer = BytesIO()

    document = SimpleDocTemplate(
        file_buffer,
        pagesize=A4,
        rightMargin=0.8 * inch,
        leftMargin=0.8 * inch,
        topMargin=0.8 * inch,
        bottomMargin=0.8 * inch
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ResearchTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=18,
        leading=24,
        spaceAfter=20
    )

    heading_style = ParagraphStyle(
        "ResearchHeading",
        parent=styles["Heading2"],
        fontSize=14,
        leading=18,
        spaceBefore=14,
        spaceAfter=8
    )

    body_style = ParagraphStyle(
        "ResearchBody",
        parent=styles["BodyText"],
        fontSize=11,
        leading=16,
        spaceAfter=8
    )

    content = []

    for line in report.split("\n"):

        line = line.strip()

        if not line:
            continue

        if line.startswith("# "):

            content.append(
                Paragraph(
                    escape(line[2:].strip()),
                    title_style
                )
            )

        elif line.startswith("## "):

            content.append(
                Paragraph(
                    escape(line[3:].strip()),
                    heading_style
                )
            )

        elif line.startswith("### "):

            content.append(
                Paragraph(
                    escape(line[4:].strip()),
                    styles["Heading3"]
                )
            )

        elif line.startswith("- ") or line.startswith("* "):

            content.append(
                Paragraph(
                    "&#8226; " + escape(line[2:].strip()),
                    body_style
                )
            )

        else:

            content.append(
                Paragraph(
                    escape(line),
                    body_style
                )
            )

    document.build(content)

    file_buffer.seek(0)

    return file_buffer
