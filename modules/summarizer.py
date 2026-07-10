from utils.hf_client import HFClient
from configs.prompts import SUMMARY_PROMPT, CRITICAL_ALERT_PROMPT


class Summarizer:

    def __init__(self):
        self.llm = HFClient()

    def generate_summary(self, extracted_data: dict, critical_data: dict) -> str:
        """
        Creates a structured medical summary with both patient + doctor views.
        """
        # Build a clean text version of extracted data for the prompt
        report_context = self._format_extracted(extracted_data, critical_data)

        prompt = SUMMARY_PROMPT.format(report_text=report_context)

        return self.llm.generate(
            prompt,
            system_prompt="You are an expert medical assistant. Be accurate, clear, and empathetic.",
            max_tokens=1500,
            temperature=0.3
        )

    def generate_critical_note(self, abnormal_values: dict) -> str:
        """
        Generates a focused clinical note on abnormal/critical values only.
        """
        if not abnormal_values:
            return "All evaluated lab values are within normal range."

        # Format abnormal values for prompt
        formatted = "\n".join([
            f"- {test}: {info['value']} {info.get('unit','')} "
            f"(Normal: {info['range']['low']}-{info['range']['high']}) "
            f"Status: {info['status']}"
            for test, info in abnormal_values.items()
            if info.get("range")
        ])

        if not formatted:
            return "No critical values with known reference ranges found."

        prompt = CRITICAL_ALERT_PROMPT.format(abnormal_values=formatted)

        return self.llm.generate(
            prompt,
            system_prompt="You are a clinical decision support assistant. Be precise and concise.",
            max_tokens=800,
            temperature=0.2
        )

    def _format_extracted(self, extracted: dict, critical: dict) -> str:
        """
        Converts extracted dict + critical findings into readable text for prompt.
        """
        lines = []

        if isinstance(extracted, dict):
            pi = extracted.get("patient_info", {})
            if pi:
                lines.append(f"Patient: {pi.get('name','Unknown')}, Age: {pi.get('age','Unknown')}, Gender: {pi.get('gender','Unknown')}")

            if extracted.get("diagnoses"):
                lines.append(f"Diagnoses: {', '.join(extracted['diagnoses'])}")

            if extracted.get("diseases"):
                lines.append(f"Diseases: {', '.join(extracted['diseases'])}")

            if extracted.get("symptoms"):
                lines.append(f"Symptoms: {', '.join(extracted['symptoms'])}")

            if extracted.get("medications"):
                lines.append(f"Medications: {', '.join(extracted['medications'])}")

            if extracted.get("lab_values"):
                lines.append("\nLaboratory Values:")
                for k, v in extracted["lab_values"].items():
                    lines.append(f"  {k}: {v}")

        if critical:
            lines.append("\nCritical Analysis:")
            for test, info in critical.items():
                lines.append(
                    f"  {info['emoji']} {test}: {info['value']} {info.get('unit','')} — {info['status']}"
                    + (f" ({info['deviation']})" if info.get('deviation') else "")
                )

        return "\n".join(lines)
