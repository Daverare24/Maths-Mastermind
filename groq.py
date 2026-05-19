# groq.py

from groq import Groq

# Replace with your Groq API key
GROQ_API_KEY = "your_groq_api_key"

client = Groq(api_key=GROQ_API_KEY)

MODEL = "llama3-70b-8192"


def generate_response(prompt, temperature=0.1, max_tokens=1024):

    completion = client.chat.completions.create(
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

    return completion.choices[0].message.content