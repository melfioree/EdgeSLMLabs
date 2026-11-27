import math
import requests

URL = "http://127.0.0.1:8082/v1/embeddings"

SENTENCES = [
    "Aedes aegypti mosquitoes lay their eggs in standing water.",
    "Mosquito larvae develop in water-filled containers such as old tyres.",
    "Dengue fever causes high fever and severe joint pain.",
    "The Arduino UNO Q has a quad-core Cortex-A53 processor.",
    "Training and running large AI models consumes huge amounts of electricity and fresh water to cool data centers.",
    "Brazil is one of the countries most affected by dengue, a disease transmitted by the Aedes aegypti mosquito.",
]

def embed(texts):
    r = requests.post(URL, json={"input": texts}, timeout=60)
    r.raise_for_status()
    data = sorted(r.json()["data"], key=lambda d: d["index"])
    return [d["embedding"] for d in data]

def normalize(v):
    n = math.sqrt(sum(x * x for x in v))
    return [x / n for x in v]

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

vecs = [normalize(v) for v in embed(SENTENCES)]
print(len(vecs), "vectors of", len(vecs[0]), "numbers each")
print("first 5 numbers of sentence 1:", [round(x, 3) for x in vecs[0][:5]])
print("\nCosine similarity:")
for i in range(len(vecs)):
    for j in range(i + 1, len(vecs)):
        print(f"  {dot(vecs[i], vecs[j]):.2f}  [{i + 1}] vs [{j + 1}]")
