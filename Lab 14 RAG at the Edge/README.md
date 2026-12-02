# Lab 14: RAG at the Edge

RAG (busca + geração) na UNO Q: dois servidores llama.cpp (Qwen3.5-0.8B na porta 8081 e o modelo de embeddings bge-small-en-v1.5 na 8082) respondem perguntas citando as fontes. A primeira parte usa uma lista de fatos; a segunda usa um PDF como base de conhecimento (o artigo *OS-Omni*, arXiv:2611.34232).

## Conteúdo

- `start_rag_servers.sh`: sobe os dois servidores.
- `embed_demo.py`, `rag_mini.py`: embeddings e RAG mínimo sobre uma lista de fatos (com e sem `--no-rag`).
- `build_index.py`: PDF em texto, em chunks, em embeddings, em um índice SQLite.
- `ask_dengue.py`: pergunta ao índice (`--mode vector` ou `hybrid`), com fontes.
- `eval_retrieval.py`, `eval_osomni.py`: avaliação da busca (hit@k e MRR).
- `rag_bench.py`, `rag_bench_osomni.py`: tempo por valor de k.
- `agentic_rag.py`: RAG com agente (opcional, não executado).

O PDF, o texto extraído e o índice `.db` não estão no repo (ver `.gitignore`).

Mais detalhes deste laboratório (testes, resultados e análises) estão no relatório: [`relatorio/relatorio_lab14.pdf`](relatorio/relatorio_lab14.pdf).

## Como rodar

```bash
./start_rag_servers.sh
python3 embed_demo.py
python3 rag_mini.py "How long does the virus need inside the mosquito before it can be transmitted?"
pdftotext docs/os_omni.pdf docs/os_omni.txt
python3 build_index.py docs/os_omni.txt          # gera osomni.db
python3 ask_dengue.py --db osomni.db --mode hybrid "Which operating systems and platforms does OS-Omni cover?"
python3 eval_osomni.py --db osomni.db --mode hybrid
python3 rag_bench_osomni.py --db osomni.db --mode hybrid --k 1 2 3 --cold
```

## Resultado

- Com RAG, o modelo respondeu certo e curto ("8 to 12 days") em cerca de 12 s; sem RAG, deu uma resposta longa, genérica e com erro.
- Índice do artigo: 122 chunks em 148 s. A busca hybrid achou o chunk certo nas 3 perguntas (hit@3 = 3/3, MRR 0,61); a vector, em 2 de 3 (MRR 0,44).
- Busca melhor não garantiu resposta melhor: numa pergunta o modelo errou os números mesmo com a fonte certa.
- O tempo é dominado pela leitura do prompt (73% a 91%): cada chunk a mais custa de 25 a 37 s. Escolha de k: **k = 1** para quiosque (rápido), **k = 3** para relatório em lote (mais contexto).
