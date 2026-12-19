
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from io import BytesIO


def create_word_document(report):
    """
    Converts the generated research report
    into a downloadable Word document.
    """

    document = Document()

    # Configure page margins
    section = document.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

    # Configure normal text style
    normal_style = document.styles["Normal"]
    normal_style.font.name = "Times New Roman"
    normal_style.font.size = Pt(12)

    # Process each line of the AI-generated report
    for line in report.split("\n"):

        line = line.strip()

        if not line:
            continue

        # Main title
        if line.startswith("# "):

            paragraph = document.add_heading(
                line[2:].strip(),
                level=0
            )

            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

        # Section heading
        elif line.startswith("## "):

            document.add_heading(
                line[3:].strip(),
                level=1
            )

        # Subsection heading
        elif line.startswith("### "):

            document.add_heading(
                line[4:].strip(),
                level=2
            )

        # Bullet points
        elif line.startswith("- ") or line.startswith("* "):

            document.add_paragraph(
                line[2:].strip(),
                style="List Bullet"
            )

        # Numbered list
        elif (
            len(line) > 2
            and line[0].isdigit()
            and line[1:3] == ". "
        ):

            document.add_paragraph(
                line[3:].strip(),
                style="List Number"
            )

        # Normal paragraph
        else:

            document.add_paragraph(line)

    # Save document into memory
    file_buffer = BytesIO()

    document.save(file_buffer)

    file_buffer.seek(0)

    return file_buffer
