from groq import Groq

client = Groq(api_key="key_goes_here")

response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "user", "content": "Explain AI in simple words"}
    ]
)

print(response.choices[0].message.content)