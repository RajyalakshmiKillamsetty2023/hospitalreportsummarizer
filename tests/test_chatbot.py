from modules.chatbot import Chatbot


class FakeRAG:

    def query(self, question):
        return {
            "answer": "mock answer",
            "context": "mock context"
        }


def test_chatbot_basic():

    bot = Chatbot()
    bot.rag = FakeRAG()

    result = bot.ask("What is diabetes?")

    assert "answer" in result
    assert len(bot.get_history_pairs()) == 1


def test_chatbot_memory():

    bot = Chatbot()
    bot.rag = FakeRAG()

    bot.ask("Q1")
    bot.ask("Q2")

    assert len(bot.get_history_pairs()) == 2