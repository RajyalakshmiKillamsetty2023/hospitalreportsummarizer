from modules.rag_pipeline import RAGPipeline
from utils.hf_client import HFClient
from configs.prompts import CHATBOT_SYSTEM_PROMPT


# System prompt that allows general knowledge answers too
_SYSTEM = (
    CHATBOT_SYSTEM_PROMPT
    if CHATBOT_SYSTEM_PROMPT
    else (
        "You are MedAI, a knowledgeable medical assistant. "
        "You help users understand their medical reports AND answer general medical or health questions. "
        "When report context is available, prioritise it. "
        "When no report context exists, answer from your medical knowledge clearly and helpfully. "
        "Always recommend consulting a qualified doctor for personal medical decisions. "
        "Be concise, accurate, and empathetic."
    )
)

_PROMPT_WITH_CONTEXT = """\
You are MedAI, a helpful medical assistant.

Use the following excerpts from the patient's medical report to answer the question.
If the answer is not fully covered by the report excerpts, supplement with your general medical knowledge.

--- REPORT EXCERPTS ---
{context}
-----------------------

Question: {question}

Answer clearly and concisely. If values or findings are referenced, explain what they mean in plain language.
"""

_PROMPT_GENERAL = """\
You are MedAI, a helpful medical assistant.

No report context is available for this question.
Answer using your general medical knowledge. Be accurate, clear, and helpful.
Always recommend the user consult a qualified doctor for personal decisions.

Question: {question}
"""


class Chatbot:

    def __init__(self, initial_context: str = "", store_dir: str = None):
        self.rag = RAGPipeline(store_dir=store_dir)
        self.llm = HFClient()
        self.history: list = []
        self.initial_context = (initial_context or "").strip()

    # ── Public API ────────────────────────────────────────────────

    def load_history(self, history: list):
        self.history = list(history) if history else []

    def ask(self, question: str) -> dict:
        question = question.strip()

        # 1. Try vector retrieval first
        context = ""
        sources = []
        try:
            result  = self.rag.query(question)
            context = (result.get("context") or "").strip()
            sources = result.get("sources", [])
        except Exception:
            pass

        # 2. Fall back to summary/critical note stored at upload time
        if len(context) < 30 and len(self.initial_context) > 30:
            context = self.initial_context

        # 3. Build prompt
        if len(context) >= 30:
            prompt = _PROMPT_WITH_CONTEXT.format(context=context, question=question)
        else:
            prompt = _PROMPT_GENERAL.format(question=question)

        # 4. Generate answer
        answer = ""
        try:
            answer = self.llm.generate(
                prompt,
                system_prompt=_SYSTEM,
                max_tokens=600,
                temperature=0.3,
            )
        except Exception as e:
            answer = f"I encountered an error generating a response: {str(e)[:120]}"

        if not answer or len(answer.strip()) < 5:
            answer = "I wasn't able to generate a response. Please try rephrasing your question."

        # 5. Append to history
        self.history.append({"role": "user",      "content": question})
        self.history.append({"role": "assistant",  "content": answer})

        return {
            "query":         question,
            "answer":        answer,
            "context":       context,
            "sources_found": len(sources),
        }

    def get_history(self) -> list:
        return self.history

    def get_history_pairs(self) -> list:
        """Return conversation as [(user_msg, assistant_msg), …]."""
        pairs = []
        for i in range(0, len(self.history) - 1, 2):
            u = self.history[i].get("content", "")
            a = self.history[i + 1].get("content", "")
            pairs.append((u, a))
        return pairs

    def clear_history(self):
        self.history = []