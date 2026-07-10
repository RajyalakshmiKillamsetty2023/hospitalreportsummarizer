from modules.summarizer import Summarizer


class FakeLLM:
    def generate(self, prompt, system_prompt=None, max_tokens=1024, temperature=0.2):
        return "SUMMARY GENERATED"


def test_summarizer_output():
    summarizer = Summarizer()
    summarizer.llm = FakeLLM()

    extracted = {
        "diseases": ["diabetes"],
        "symptoms": ["fatigue"]
    }

    critical = {
        "glucose": {
            "status": "HIGH",
            "value": 200,
            "emoji": "🟡",
            "unit": "mg/dL",
            "range": {"low": 70, "high": 100},
            "deviation": "100.0% above normal"
        }
    }

    result = summarizer.generate_summary(extracted, critical)

    assert isinstance(result, str)
    assert "SUMMARY" in result