
import pymupdf  # PyMuPDF
import pytesseract

from io import BytesIO
from PIL import Image


def extract_pdf_text(pdf_bytes: bytes, file_name: str):
    """
    Extract text from an uploaded PDF.

    Uses PyMuPDF for normal PDFs.
    Uses Tesseract OCR for scanned pages.

    No permanent file storage.
    """

    if not pdf_bytes:
        raise ValueError("The uploaded PDF is empty.")

    document =pymupdf.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    if document.needs_pass:
        raise ValueError("Password-protected PDFs are not supported.")

    extracted_pages = []

    try:
        for page_number, page in enumerate(document, start=1):

            # First try normal text extraction
            text = page.get_text("text").strip()

            source = "native_text"

            # If the page has insufficient text, use OCR
            if len(text) < 30:

                try:
                    pix = page.get_pixmap(
                        matrix=pymupdf.Matrix(2, 2),
                        alpha=False
                    )

                    image = Image.open(
                        BytesIO(pix.tobytes("png"))
                    )

                    text = pytesseract.image_to_string(
                        image
                    ).strip()

                    source = "ocr"

                except Exception as error:
                    raise RuntimeError(
                        f"OCR failed on page {page_number}. "
                        f"Check your Tesseract installation. "
                        f"Details: {error}"
                    )

            extracted_pages.append({
                "page_number": page_number,
                "text": text,
                "source": source
            })

    finally:
        document.close()

    full_text = "\n\n".join(
        f"[PAGE {page['page_number']}]\n{page['text']}"
        for page in extracted_pages
    )

    return {
        "file_name": file_name,
        "total_pages": len(extracted_pages),
        "pages": extracted_pages,
        "full_text": full_text
    }
