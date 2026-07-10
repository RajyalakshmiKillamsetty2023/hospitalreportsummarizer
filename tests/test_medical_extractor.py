from modules.medical_extractor import MedicalExtractor


class FakeLLM:
    def generate_json(self, prompt):
        return """
        {
            "diseases": ["diabetes"],
            "symptoms": ["fatigue"],
            "medications": [],
            "lab_values": {},
            "diagnoses": []
        }
        """


def test_medical_extractor_valid():
    extractor = MedicalExtractor()
    extractor.llm = FakeLLM()

    result = extractor.extract_information("report")

    assert result is not None


def test_medical_extractor_bad_output():
    class BadLLM:
        def generate_json(self, prompt):
            return "NOT JSON"

    extractor = MedicalExtractor()
    extractor.llm = BadLLM()

    result = extractor.extract_information("report")

    assert result is not None