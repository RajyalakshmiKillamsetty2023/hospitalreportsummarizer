from modules.critical_detector import CriticalDetector


def test_critical_detector_basic():
    detector = CriticalDetector()

    lab_values = {
        "glucose": 200,
        "hemoglobin": 10
    }

    result = detector.evaluate(lab_values)

    assert "glucose" in result
    assert "hemoglobin" in result
    assert result["glucose"]["status"] in ["HIGH", "CRITICAL"]