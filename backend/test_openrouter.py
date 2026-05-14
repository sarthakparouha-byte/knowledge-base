import os
from dotenv import load_dotenv
from gemini_client import GeminiClient

load_dotenv()

def test_openrouter():
    print("Testing GeminiClient with OpenRouter...")
    client = GeminiClient()
    print(f"Status: {client.get_status()}")
    
    if client.provider == 'openrouter':
        print("Provider correctly set to OpenRouter")
        try:
            print(f"Sending test prompt to {client.model_name}...")
            response = client._generate("Hello, say 'OpenRouter working'")
            print(f"Response: {response}")
        except Exception as e:
            print(f"Error: {e}")
    else:
        print(f"Provider is {client.provider}, expected openrouter")

if __name__ == '__main__':
    test_openrouter()
