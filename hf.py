# hf.py

from huggingface_hub import InferenceClient

# Replace with your Hugging Face API key
HF_API_KEY = "your_huggingface_api_key"

client = InferenceClient(
    provider="hf-inference",
    api_key=HF_API_KEY,
)

MODEL = "mistralai/Mistral-7B-Instruct-v0.3"


def generate_response(prompt, temperature=0.1, max_tokens=1024):

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=temperature,
        max_tokens=max_tokens
    )

    return response.choices[0].message.content