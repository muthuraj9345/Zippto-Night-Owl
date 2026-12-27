"""Optional local Ollama chatbot integration for Zippto Night Owl."""
import requests


def ask_ai(question: str, business_context: str) -> str:
    """Ask a locally running Ollama model; return a clear setup hint if unavailable."""
    prompt = f"""You are Zippto Night Owl's business analytics assistant.
Answer only using the business data context below. If the context does not contain
an answer, say that the available dashboard data is insufficient. Keep the answer
clear and concise.

BUSINESS DATA:
{business_context}

USER QUESTION: {question}
"""
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "qwen2.5:3b", "prompt": prompt, "stream": False},
            timeout=120,
        )
        response.raise_for_status()
        answer = response.json().get("response", "").strip()
        return answer or "Ollama returned an empty answer. Try again."
    except requests.exceptions.ConnectionError:
        return (
            "The Python analytics answers are available. For open-ended AI answers, "
            "install and start Ollama, then run: `ollama pull qwen2.5:3b`."
        )
    except requests.exceptions.Timeout:
        return "The local AI model took too long to respond. Please try again."
    except Exception as exc:
        return f"Local AI request failed: {exc}"
