import pdfplumber
import fitz
from pdf2image import convert_from_path
import pytesseract


class PDFExtractor:

    @staticmethod
    def extract_with_pdfplumber(pdf_path):
        text = ""
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
            return text.strip()
        except Exception as e:
            print(f"[PDFExtractor] pdfplumber error: {e}")
            return ""

    @staticmethod
    def extract_with_pymupdf(pdf_path):
        text = ""
        try:
            doc = fitz.open(pdf_path)
            for page in doc:
                text += page.get_text()
            doc.close()
            return text.strip()
        except Exception as e:
            print(f"[PDFExtractor] PyMuPDF error: {e}")
            return ""

    @staticmethod
    def extract_with_ocr(pdf_path):
        text = ""
        try:
            images = convert_from_path(pdf_path, dpi=300)
            for img in images:
                page_text = pytesseract.image_to_string(img)
                if page_text:
                    text += page_text + "\n"
            return text.strip()
        except Exception as e:
            print(f"[PDFExtractor] OCR error: {e}")
            return ""

    @classmethod
    def extract_text(cls, pdf_path) -> str:
        text = cls.extract_with_pdfplumber(pdf_path)
        if len(text.strip()) > 100:
            return text

        print("[PDFExtractor] Falling back to PyMuPDF...")
        text = cls.extract_with_pymupdf(pdf_path)
        if len(text.strip()) > 100:
            return text

        print("[PDFExtractor] Falling back to OCR...")
        text = cls.extract_with_ocr(pdf_path)
        return text
