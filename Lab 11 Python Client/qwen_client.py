from openai import OpenAI
import json

client = OpenAI(base_url="http://127.0.0.1:8081/v1", api_key="not-needed")

MODEL = "qwen3.5-0.8b"

messages = [
    {"role": "system", "content": 'You classify dengue risk from sensor readings (temperature, humidity, standing water). Answer in JSON.'},

    #pergunta real
    {"role": "user", "content": "temp=30.2C, humidity=85%, standing water=yes"},
]

count=0

for i in range (10):
    response = client.chat.completions.create(
    model=MODEL,
    messages=messages,
    max_tokens=150,
    temperature=0.7,
    )
    texto = response.choices[0].message.content
    print(texto)
    try:
        json.loads(texto)
        count += 1 
    except json.JSONDecodeError: 
        print("Formato JSON inválido")

print(count)
