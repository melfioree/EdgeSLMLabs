# Lab 10: SLM Benchmark

Compila o llama.cpp na UNO Q e compara três modelos pequenos (velocidade, memória e qualidade), com foco em qual usar num nó sensor a bateria que precisa devolver JSON válido.

## Conteúdo

- `bench/`: saída de cada execução (`/usr/bin/time -v` + resposta do modelo). `q8_*` e `q4_*` são o Qwen3.5-0.8B em Q8_0 e Q4_K_M, `smol_.txt` é o SmolLM2-360M. `P1`, `P2` e `P3` são os três prompts, e `P3_s1` a `P3_s3` repetem o P3 com seeds 1 a 3.

Mais detalhes deste laboratório (testes, resultados e análises) estão no relatório: [`relatorio/relatorio_lab10.pdf`](relatorio/relatorio_lab10.pdf).

## Como rodar

```bash
/usr/bin/time -v ~/llama.cpp/build/bin/llama-cli \
  --model ~/models/Qwen3.5-0.8B-GGUF/Qwen3.5-0.8B-Q8_0.gguf \
  --threads 4 --ctx-size 1024 --temperature 0 --seed 42 \
  --top-k 20 --top-p 0.8 --presence-penalty 1.5 \
  --reasoning off --reasoning-budget 0 --single-turn \
  -p "Maria has 3 apples and buys 4 more. She gives 2 to a friend. How many apples does she have now? Show the steps."
```

## Resultado

| Modelo | Arquivo | Pico de RAM | Geração | JSON válido (4 execuções) |
|---|---|---|---|---|
| Qwen3.5-0.8B Q8_0 | 775 MB | 954 MB | 5,6 tokens/s | 3 de 4 |
| Qwen3.5-0.8B Q4_K_M | 508 MB | 688 MB | 4,8 tokens/s | 4 de 4 |
| SmolLM2-360M Q4_K_M | 259 MB | 351 MB | 12,0 tokens/s | 4 de 4 |

- A RAM não foi o gargalo: o que separa os modelos é a velocidade e a qualidade.
- Nenhum modelo acertou a classificação de risco de dengue (todos responderam "low"). A decisão crítica deve ficar em código determinístico, com o modelo só formatando ou explicando.
- Para o nó sensor a bateria, recomendo o SmolLM2-360M Q4_K_M; se precisar de português, o Qwen3.5-0.8B.
