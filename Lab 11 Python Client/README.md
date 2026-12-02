# Lab 11: Python Client

Chama o Qwen3.5-0.8B pelo Python, usando o `llama-server` da própria placa (API compatível com a da OpenAI), e testa como deixar a saída em JSON confiável. A segunda parte do laboratório deu visão ao modelo com um projetor (mmproj).

## Conteúdo

- `qwen_client.py`: cliente com a biblioteca `openai`; manda a mesma pergunta 10 vezes e conta quantas respostas o `json.loads` aceita.
- `resultados_lab21.txt`: exemplo de resposta JSON.

Mais detalhes deste laboratório (testes, resultados e análises) estão no relatório: [`relatorio/relatorio_lab11.pdf`](relatorio/relatorio_lab11.pdf).

## Como rodar

```bash
# na placa: servidor em http://127.0.0.1:8081
python3 -m venv venv && source venv/bin/activate
pip install openai
python qwen_client.py
```

O servidor foi iniciado com 4 threads, contexto de 1024 tokens, raciocínio desligado e o alias `qwen3.5-0.8b` (comando parecido com o do [Lab 12](../Lab%2012%20Agents%20SLM/start-server.sh), que usa contexto 4096).

## Resultado (JSON válido em 10 execuções)

| Prompt | Válidos |
|---|---|
| Simples ("Answer in JSON") | 3 de 10 |
| Rígido (formato fixo, começa com `{`) | 10 de 10 |
| Rígido + 3 exemplos | 10 de 10 |

O que mais melhorou a confiabilidade foi o prompt rígido. Os exemplos só deixaram a saída mais compacta.

Visão (mmproj-F16, 4 fotos): o modelo acerta o geral (objeto, cor, material), mas inventa em texto pequeno e deixou passar a água parada no prato de um vaso (falso negativo). Cada imagem leva de 1 a 2 minutos na placa.
