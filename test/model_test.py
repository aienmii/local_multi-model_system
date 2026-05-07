from groq import Groq
client = Groq(api_key="YOUR_KEY")

resp = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[{"role": "user", "content": "hello"}]
)

print(resp.choices[0].message["content"])
