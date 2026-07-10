from modules.pdf_extractor import PDFExtractor
from modules.text_preprocessor import TextPreprocessor


def test_basic_flow():
    text = PDFExtractor.extract_text("tests/sample.pdf")
    cleaned = TextPreprocessor.clean_text(text)

    assert isinstance(cleaned, str)