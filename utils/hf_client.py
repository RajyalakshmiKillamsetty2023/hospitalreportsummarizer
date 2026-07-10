import time
from huggingface_hub import InferenceClient
from configs.settings import HF_TOKEN, LLM_MODEL


class HFClient:

    def __init__(self, model: str = None, max_retries: int = 3):
        self.model = model or LLM_MODEL
        self.max_retries = max_retries
        self.client = InferenceClient(api_key=HF_TOKEN)

    def generate(self, prompt: str, system_prompt: str = None, max_tokens: int = 1024, temperature: float = 0.2) -> str:
        """
        Generate a response with retry logic and optional system prompt.
        """
        messages = []

        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})

        messages.append({"role": "user", "content": prompt})

        for attempt in range(self.max_retries):
            try:
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    max_tokens=max_tokens,
                    temperature=temperature
                )
                return response.choices[0].message.content.strip()

            except Exception as e:
                if attempt < self.max_retries - 1:
                    wait = 2 ** attempt  # exponential backoff
                    print(f"[HFClient] Attempt {attempt+1} failed: {e}. Retrying in {wait}s...")
                    time.sleep(wait)
                else:
                    print(f"[HFClient] All {self.max_retries} attempts failed: {e}")
                    return f"ERROR: LLM request failed after {self.max_retries} attempts. Details: {str(e)}"

    def generate_json(self, prompt: str, system_prompt: str = None) -> str:
        """
        Generate response specifically for JSON output — lower temp, more tokens.
        """
        json_system = (system_prompt or "") + "\nIMPORTANT: Return ONLY valid JSON. No markdown, no explanation, no code blocks."
        return self.generate(prompt, system_prompt=json_system, max_tokens=1500, temperature=0.1)
