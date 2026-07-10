from modules.pdf_extractor import PDFExtractor


def test_extract_text_returns_string():
    text = PDFExtractor.extract_text("letter.pdf")
    assert isinstance(text, str)


def test_extract_missing_file():
    text = PDFExtractor.extract_text("tests/non_existing.pdf")
    assert isinstance(text, str)