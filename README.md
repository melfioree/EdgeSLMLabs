🇧🇷 Português · 🇺🇸 [English summary](#english-summary)

# SLMs na Borda — Laboratórios da Parte 2 (Arduino UNO Q)

Repositório dos laboratórios da Parte 2 da disciplina IESTI05 – Machine Learning System Engineering (UNIFEI), sob orientação do Prof. Marcelo Rovai ([@Mjrovai](https://github.com/Mjrovai)). Os laboratórios exploram **Small Language Models (SLMs) rodando localmente em um Arduino UNO Q**: do benchmark do modelo à integração com sensores e atuadores, chegando a RAG (geração aumentada por recuperação) com base de conhecimento própria.

Cada laboratório fica em sua própria pasta, com README, dependências e detalhes específicos.

## Laboratórios

| Pasta | Tema |
|---|---|
| [`Lab 10: SLM Benchmark`](Lab%2010%20SLM%20Benchmark/) | Benchmark de SLMs na UNO Q com llama.cpp (quantizações Q4 e Q8) |
| [`Lab 11: Python Client`](Lab%2011%20Python%20Client/) | Cliente Python para o llama-server local |
| [`Lab 12: Agents SLM`](Lab%2012%20Agents%20SLM/) | Agente com ferramentas (tools) rodando na placa |
| [`Lab 13: Physical AI`](Lab%2013%20Physical%20AI/) | Risk Classifier: SLM + sensor DHT22 + LEDs, via Bridge RPC entre MCU e MPU |
| [`Lab 14: RAG at the Edge`](Lab%2014%20RAG%20at%20the%20Edge/) | RAG na borda: embeddings, busca por similaridade, base de conhecimento a partir de PDF e avaliação da recuperação |

Cada laboratório tem um relatório com mais detalhes do projeto (testes, resultados e análises).

## Hardware

Arduino UNO Q: MPU Qualcomm Dragonwing QRB2210 (Linux), MCU STM32U585, 4 GB LPDDR4 e 32 GB eMMC. As dependências e as versões mudam de laboratório para laboratório e estão descritas no README de cada pasta.

## Créditos

Os laboratórios seguem o livro e o material do curso do Prof. Marcelo Rovai. 

- **Marcelo Rovai**, [*Generative AI at the Edge*](https://mjrovai.github.io/genai-uno-q/) (livro-texto da disciplina), base dos roteiros e do código dos laboratórios.
- [llama.cpp](https://github.com/ggml-org/llama.cpp), motor de inferência usado nos laboratórios.
- Modelos de linguagem da família Qwen (Qwen Team), usados nos testes e nas aplicações.
- Plataforma Arduino UNO Q e Arduino App Lab (Arduino).

Os códigos-base vêm do repositório do Prof. Rovai ([Mjrovai/ARDUINO-UNO-Q](https://github.com/Mjrovai/ARDUINO-UNO-Q)), licenciado sob GPL v3.0, e o código derivado deles mantém essa licença. Os arquivos de minha autoria (como READMEs e relatórios) seguem a licença MIT. Os modelos e as bibliotecas de terceiros mantêm suas próprias licenças.

## Autora

Mel Cabral Fiore Brito ([@melfioree](https://github.com/melfioree)) — Engenharia de Computação, UNIFEI


---

## English summary

Lab repository for Part 2 of IESTI05 – Machine Learning System Engineering (UNIFEI), under Prof. Marcelo Rovai ([@Mjrovai](https://github.com/Mjrovai)). Small Language Models (SLMs) running fully on-device on an Arduino UNO Q, with lab code based on the book [*Generative AI at the Edge*](https://mjrovai.github.io/genai-uno-q/):

* Lab 10: SLM benchmark with llama.cpp (Q4 vs Q8 quantization). 
* Lab 11: Python client for the local llama-server.
* Lab 12: tool-using agent running on the board. 
* Lab 13: Risk Classifier combining an SLM, a DHT22 sensor and LEDs through Bridge RPC between the MCU and the MPU.
* Lab 14: RAG at the edge, with embeddings, similarity search and a PDF knowledge base.

Each lab has its own folder, README and dependencies.
