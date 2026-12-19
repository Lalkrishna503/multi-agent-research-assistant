
from pypdf import PdfReader


def extract_pdf_guidelines(uploaded_file):
    """
    Extracts text from a university research
    paper guidelines PDF.
    """

    try:
        reader = PdfReader(uploaded_file)

        extracted_text = ""

        for page_number, page in enumerate(reader.pages, start=1):

            page_text = page.extract_text() or ""

            extracted_text += (
                f"\n--- Page {page_number} ---\n"
                f"{page_text}\n"
            )

        if not extracted_text.strip():
            return "No readable text found in the PDF."

        return extracted_text[:15000]

    except Exception as error:

        return f"Could not read the PDF: {error}"
