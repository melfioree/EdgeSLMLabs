# Lab 12: Agents SLM

Um agente (modelo + laço que executa ferramentas) rodando na UNO Q: primeiro com as ferramentas prontas do llama-server, depois com um agente próprio, o `board-agent`.

## Conteúdo

- `start-server.sh`: sobe o `llama-server` (Qwen3.5-0.8B Q8_0, porta 8081) sem `--tools`.
- `board-agent/`: app do Arduino App Lab. `python/tools.py` define as 6 ferramentas (info do sistema, listar e ler arquivos, calcular, LED da placa e matriz de LEDs). `python/main.py` tem o laço do agente (limite de 6 voltas), a página web e o endpoint `/ask`. `sketch/` é o código da MCU para o LED e a matriz. `workspace/` é a pasta de teste que o agente pode ler.

Mais detalhes deste laboratório (testes, resultados e análises) estão no relatório: [`relatorio/relatorio_lab12.pdf`](relatorio/relatorio_lab12.pdf).

## Como rodar

```bash
./start-server.sh                                   # servidor do modelo
arduino-app-cli app start user:board-agent          # agente (página em http://<ip-da-placa>:7000)
curl -X POST http://<ip-da-placa>:7000/ask -H "Content-Type: application/json" \
  -d '{"question": "What is 234 times 17, minus 9?"}'
```

## Resultado

- Funcionou bem em pedidos de 1 a 3 chamadas: conta (3969), espaço em disco, LED e média das leituras (24,0 °C, três ferramentas em sequência). Também decidiu não usar ferramenta para a capital do Brasil.
- Errou ao ligar "espaço livre" à ferramenta certa e ao saber parar (gastou as 6 voltas).
- O código se comportou como projetado: a pasta de trabalho barrou o acesso a `/home` e o limite de turnos encerrou o laço.
- Com o `write_file` do servidor, o modelo criou um arquivo vazio e disse que tinha conteúdo. Escrita é uma ação crítica: só liberar de propósito, com backup, e conferir o resultado.
