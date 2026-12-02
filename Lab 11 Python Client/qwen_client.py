from openai import OpenAI
import json

client = OpenAI(base_url="http://127.0.0.1:8081/v1", api_key="not-needed")

MODEL = "qwen3.5-0.8b"

messages = [
    {"role": "system", "content": 'You classify dengue risk from sensor readings (temperature, humidity, standing water). Reply with ONLY this JSON, no other text and no markdown: {"risk": "<low|medium|high>", "reason": "<one short sentence>"}. The output MUST start with { and end with }.'},

    # exemplos
    {"role": "user", "content": "temp=33C, humidity=90%, standing water=yes"},
    {"role": "assistant", "content": '{"risk": "high", "reason": "Hot, humid weather and standing water favor mosquito breeding."}'},

    {"role": "user", "content": "temp=18C, humidity=40%, standing water=no"},
    {"role": "assistant", "content": '{"risk": "low", "reason": "Cool, dry conditions and no standing water make breeding unlikely."}'},

    {"role": "user", "content": "temp=26C, humidity=55%, standing water=yes"},
    {"role": "assistant", "content": '{"risk": "medium", "reason": "Standing water allows breeding, but the weather is only moderately favorable."}'},

    # pergunta real
    {"role": "user", "content": "temp=30.2C, humidity=85%, standing water=yes"},
]

count = 0

for i in range(10):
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
