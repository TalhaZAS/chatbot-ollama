import ollama

def translate_text(message: str, direction: str = "en-to-zh") -> str:
    try:
        if direction == "en-to-zh":
            prompt = f"""
You are a professional translator.
Translate the following English text into Chinese accurately and naturally.

Text:
{message}
"""
        elif direction == "zh-to-en":
            prompt = f"""
You are a professional translator.
Translate the following Chinese text into English accurately and naturally.

Text:
{message}
"""
        else:
            return "Invalid translation direction."

        response = ollama.chat(
            model="qwen2.5",
            messages=[{"role": "user", "content": prompt}]
        )

        return response["message"]["content"]

    except Exception as e:
        return f"Ollama Error: {e}"
