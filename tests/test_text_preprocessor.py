from modules.text_preprocessor import TextPreprocessor


def test_clean_text():
    raw = "Hello   world\t\t(cid:127)\n\nTest"
    cleaned = TextPreprocessor.clean_text(raw)

    assert "(cid:127)" not in cleaned
    assert "\t" not in cleaned