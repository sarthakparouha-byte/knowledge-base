from google import genai

api_key = "AIzaSyDTF7f6y3kI7jyEIuBveSr0E_UnZg79TTg"
client = genai.Client(api_key=api_key)

models_to_try = [
    "gemini-2.0-flash-lite",
    "gemini-2.0-flash",
]

for model in models_to_try:
    try:
        response = client.models.generate_content(model=model, contents="Say OK in one word")
        print(f"OK: {model} -> {response.text.strip()}")
        break
    except Exception as e:
        err = str(e)
        code = "429" if "429" in err else ("404" if "404" in err else "ERR")
        print(f"FAIL: {model} [{code}]: {err[:100]}")
