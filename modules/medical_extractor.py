import json
import re
from utils.hf_client import HFClient
from configs.prompts import EXTRACTION_PROMPT


class MedicalExtractor:

    def __init__(self):
        self.llm = HFClient()

    def extract_information(self, report_text: str) -> dict:
        """
        Extract structured medical information from report text.
        Returns a clean dict with diseases, symptoms, medications, lab_values, diagnoses.
        """
        prompt = EXTRACTION_PROMPT.format(report_text=report_text[:4000])  # token safety

        raw = self.llm.generate_json(prompt)

        return self._parse_json_safe(raw)

    def _parse_json_safe(self, raw: str) -> dict:
        """
        Robustly parse JSON from LLM output — handles common failure modes.
        """
        # Default fallback structure
        fallback = {
            "diseases": [],
            "symptoms": [],
            "medications": [],
            "lab_values": {},
            "diagnoses": [],
            "patient_info": {}
        }

        if not raw or raw.startswith("ERROR:"):
            return fallback

        # Strip markdown code fences if present
        cleaned = re.sub(r"```(?:json)?", "", raw).strip().rstrip("```").strip()

        # Extract first JSON object found
        match = re.search(r"\{[\s\S]*\}", cleaned)
        if not match:
            print(f"[MedicalExtractor] No JSON object found in response.")
            return fallback

        try:
            parsed = json.loads(match.group())

            # Ensure lab_values are numeric
            lab_values = parsed.get("lab_values", {})
            clean_labs = {}
            for k, v in lab_values.items():
                try:
                    clean_labs[k] = float(v)
                except (ValueError, TypeError):
                    pass  # skip non-numeric

            parsed["lab_values"] = clean_labs

            # Ensure list fields are lists
            for field in ["diseases", "symptoms", "medications", "diagnoses"]:
                if not isinstance(parsed.get(field), list):
                    parsed[field] = []

            return parsed

        except json.JSONDecodeError as e:
            print(f"[MedicalExtractor] JSON parse error: {e}")
            return fallback
