import json
from pathlib import Path
from configs.settings import BASE_DIR


class CriticalDetector:

    # Multipliers for CRITICAL threshold
    CRITICAL_LOW_FACTOR  = 0.70   # 30% below low = CRITICAL
    CRITICAL_HIGH_FACTOR = 1.30   # 30% above high = CRITICAL

    STATUS_COLORS = {
        "NORMAL":   "🟢",
        "LOW":      "🟡",
        "HIGH":     "🟡",
        "CRITICAL": "🔴",
        "UNKNOWN":  "⚪"
    }

    def __init__(self):
        config_path = BASE_DIR / "configs" / "medical_ranges.json"
        with open(config_path, "r") as f:
            raw_ranges = json.load(f)
        # Normalize all keys to lowercase
        self.ranges = {k.lower(): v for k, v in raw_ranges.items()}

    def evaluate(self, lab_values: dict) -> dict:
        """
        Evaluates lab values against reference ranges.
        Returns structured dict with status, value, range, unit, emoji.
        """
        results = {}

        for test, value in lab_values.items():
            test_key = test.lower().strip()
            ref = self.ranges.get(test_key)

            if not ref:
                # Try partial match
                ref = self._fuzzy_match(test_key)

            if not ref:
                results[test] = {
                    "status": "UNKNOWN",
                    "value": value,
                    "range": None,
                    "unit": "",
                    "emoji": self.STATUS_COLORS["UNKNOWN"],
                    "deviation": None
                }
                continue

            low  = ref.get("low", 0)
            high = ref.get("high", 9999)
            unit = ref.get("unit", "")

            # Determine status
            if value < low * self.CRITICAL_LOW_FACTOR or value > high * self.CRITICAL_HIGH_FACTOR:
                status = "CRITICAL"
            elif value < low:
                status = "LOW"
            elif value > high:
                status = "HIGH"
            else:
                status = "NORMAL"

            # Calculate % deviation from range
            if status in ("LOW", "CRITICAL") and low > 0:
                deviation = round(((low - value) / low) * 100, 1)
                deviation_str = f"{deviation}% below normal"
            elif status in ("HIGH", "CRITICAL") and high > 0:
                deviation = round(((value - high) / high) * 100, 1)
                deviation_str = f"{deviation}% above normal"
            else:
                deviation_str = None

            results[test] = {
                "status": status,
                "value": value,
                "range": {"low": low, "high": high},
                "unit": unit,
                "emoji": self.STATUS_COLORS[status],
                "deviation": deviation_str
            }

        return results

    def get_critical_summary(self, results: dict) -> dict:
        """
        Returns only abnormal/critical findings for quick review.
        """
        return {
            k: v for k, v in results.items()
            if v["status"] in ("LOW", "HIGH", "CRITICAL")
        }

    def _fuzzy_match(self, test_key: str):
        """
        Try to match test name if exact match fails.
        e.g. 'serum creatinine' → 'creatinine'
        """
        for known_key in self.ranges:
            if known_key in test_key or test_key in known_key:
                return self.ranges[known_key]
        return None
