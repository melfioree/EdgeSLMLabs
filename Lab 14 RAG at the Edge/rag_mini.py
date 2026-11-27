import math
import re
import sys
import time
import requests

EMB_URL = "http://127.0.0.1:8082/v1/embeddings"
LLM_URL = "http://127.0.0.1:8081/v1/chat/completions"
TOP_K = 3

FACTS = [
    "Dengue is a viral infection transmitted to humans by the bite of infected mosquitoes.",
    "Aedes aegypti lays its eggs on the damp inner walls of containers just above the water line.",
    "Inside the mosquito, the virus needs 8 to 12 days before it can be transmitted.",
    "Dengue is transmitted mainly by Aedes aegypti and also by Aedes albopictus.",
    "There are four dengue virus serotypes: DENV-1, DENV-2, DENV-3 and DENV-4.",
    "Infection with one serotype gives lifelong immunity to that serotype only.",
    "A second infection with a different serotype raises the risk of severe dengue.",
    "Symptoms usually start 4 to 10 days after the bite and include high fever, headache and muscle and joint pain.",
    "Warning signs of severe dengue include severe abdominal pain, persistent vomiting and bleeding.",
    "There is no specific antiviral treatment for dengue; care is supportive, with fluids and rest.",
    "Aedes aegypti females bite mostly during the day, in the early morning and late afternoon.",
    "Removing standing water from containers is the most effective way to prevent mosquito breeding.",
    "Higher temperatures shorten the time the virus needs to become transmissible inside the mosquito.",
    "Paracetamol is recommended for fever in dengue, while aspirin and ibuprofen should be avoided.",
    "Aedes aegypti eggs can survive dry for several months and hatch when they touch water.",
    "An embedding is a list of numbers that represents the meaning of a text, so sentences with similar meaning have similar vectors.",
    "A low temperature makes a language model choose the most likely next token and gives predictable answers, while a high temperature makes the output more varied and random.",
    "RAG reduces hallucinations because the model answers from retrieved text instead of relying only on what it memorized during training."
]

def normalize(v):
    n = math.sqrt(sum(x * x for x in v))
    return [x / n for x in v]

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def embed(texts):
    r = requests.post(EMB_URL, json={"input": texts}, timeout=120)
    r.raise_for_status()
    data = sorted(r.json()["data"], key=lambda d: d["index"])
    return [normalize(d["embedding"]) for d in data]

def ask(messages):
    body = {"model": "qwen3.5-0.8b", "messages": messages,
            "max_tokens": 150, "temperature": 0.3}
    t0 = time.perf_counter()
    r = requests.post(LLM_URL, json=body, timeout=300)
    r.raise_for_status()
    wall = time.perf_counter() - t0
    j = r.json()
    text = j["choices"][0]["message"]["content"]
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()
    tm = j.get("timings", {})
    us = j.get("usage", {})
    p_n = tm.get("prompt_n", us.get("prompt_tokens", 0))
    p_s = tm.get("prompt_ms", 0) / 1000
    a_n = tm.get("predicted_n", us.get("completion_tokens", 0))
    a_s = tm.get("predicted_ms", 0) / 1000
    return text, p_n, p_s, a_n, a_s, wall

args = sys.argv[1:]
use_rag = "--no-rag" not in args
args = [a for a in args if a != "--no-rag"]
if not args:
    sys.exit('usage: python3 rag_mini.py [--no-rag] "your question"')
question = " ".join(args)

if use_rag:
    t0 = time.perf_counter()
    fact_vecs = embed(FACTS)
    print(f"Indexed {len(FACTS)} facts in {time.perf_counter() - t0:.1f} s")

    t0 = time.perf_counter()
    q_vec = embed([question])[0]
    scores = sorted(((dot(q_vec, v), i) for i, v in enumerate(fact_vecs)), reverse=True)
    top = scores[:TOP_K]
    retrieval_s = time.perf_counter() - t0

    print()
    for score, i in top:
        print(f"  {score:.2f}  {FACTS[i][:70]}...")
    context = "\n".join("- " + FACTS[i] for _, i in top)
    messages = [
        {"role": "system", "content": "Answer using ONLY the facts below. If the facts do not contain the answer, say you do not know. Be brief."},
        {"role": "user", "content": "Facts:\n" + context + "\n\nQuestion: " + question},
    ]
else:
    messages = [{"role": "user", "content": question}]

text, p_n, p_s, a_n, a_s, wall = ask(messages)
print("\n" + text + "\n")
if use_rag:
    print(f"retrieval {retrieval_s:.2f} s | prompt {p_n} tokens in {p_s:.1f} s | answer {a_n} tokens in {a_s:.1f} s")
else:
    print(f"prompt {p_n} tokens, answer {a_n} tokens in {wall:.1f} s")
