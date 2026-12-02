# Lab 13: Physical AI

Risk Classifier: um classificador de risco de dengue que roda inteiro na UNO Q. A MCU lê um DHT22 (temperatura e umidade) e um botão (água parada); o Qwen3.5-0.8B classifica o risco e a MCU acende um LED verde (low), amarelo (medium) ou vermelho (high).

![Circuito montado](docs/foto_circuito.jpeg)

## Conteúdo

- `risk-classifier/`: app do Arduino App Lab. `python/main.py` monta o prompt, chama o `llama-server` e expõe a função `classify` por Bridge RPC e por Flask. `sketch/sketch.ino` lê os sensores e controla os LEDs.
- `docs/`: foto e esquema da montagem, e as leituras da gravação.

Mais detalhes deste laboratório (testes, resultados e análises) estão no relatório: [`relatorio/relatorio_lab13.pdf`](relatorio/relatorio_lab13.pdf).

## Ligações

DHT22 no D2 (3,3 V), botão no D3 (para o GND), LEDs vermelho, amarelo e verde em D9, D10 e D11 (resistor comum ao GND).

## Como rodar

O `llama-server` precisa estar de pé antes do app (ele roda como serviço systemd e sobe sozinho no boot).

```bash
arduino-app-cli app start user:risk-classifier
curl http://<ip-da-placa>:7000/healthz
curl -X POST http://<ip-da-placa>:7000/classify -H "Content-Type: application/json" \
  -d '{"temp_c": 30.2, "humidity_pct": 85, "standing_water": true}'
```

## Resultado

- O veredito foi `high` só quando o botão de água parada estava acionado. Cada ciclo levou de 9 a 10 s, dentro da janela de 30 s.
- O modelo de 0,8B é inconsistente: com leituras quase iguais deu `low` e `medium` em ciclos diferentes, e algumas justificativas não batem com os dados. Para mais consistência, o livro indica o modelo de 2B.
