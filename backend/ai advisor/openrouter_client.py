import httpx
from config import OPENROUTER_API_KEY, LLM_API_URL

client = httpx.Client(timeout=90)

def complete_chat(messages, model, **options):
    if not OPENROUTER_API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is missing.")
    routing = {}
    if model == "openrouter/free":
        routing = {"provider": {"sort": "throughput"}, "reasoning": {"effort": "low"}}
    response = client.post(
        LLM_API_URL,
        headers={"Authorization": f"Bearer {OPENROUTER_API_KEY}", "X-Title": "AI Advisor"},
        json={"model": model, "messages": messages, **routing, **options},
    )
    response.raise_for_status()
    choice = response.json()["choices"][0]
    if choice.get("finish_reason") == "length":
        raise ValueError("The response exceeded the model's output limit.")
    content = choice["message"]["content"]
    if not content or not content.strip():
        raise ValueError("OpenRouter returned an empty answer.")
    return content.strip()
