#!/usr/bin/env bash
# Starts the SLM (port 8081) and the embedding model (port 8082) in the background.
# Stop both with: pkill llama-server

LLAMA="$HOME/llama.cpp/build/bin/llama-server"
SLM="${SLM:-$HOME/models/Qwen3.5-0.8B-GGUF/Qwen3.5-0.8B-Q8_0.gguf}"
EMB="${EMB:-$HOME/models/embed/bge-small-en-v1.5-q8_0.gguf}"

mkdir -p "$HOME/rag/logs"

nohup "$LLAMA" \
  --model "$SLM" \
  --host 127.0.0.1 --port 8081 \
  --threads 4 -c 4096 \
  --reasoning off --reasoning-budget 0 \
  --alias qwen3.5-0.8b \
  > "$HOME/rag/logs/slm.log" 2>&1 &

nohup "$LLAMA" \
  --model "$EMB" \
  --embedding \
  --host 127.0.0.1 --port 8082 \
  --threads 4 \
  --ctx-size 2048 --batch-size 2048 --ubatch-size 2048 \
  --alias bge-small \
  > "$HOME/rag/logs/emb.log" 2>&1 &

for port in 8081 8082; do
  until curl -s "http://127.0.0.1:$port/health" > /dev/null; do
    sleep 1
  done
  echo "port $port ready"
done
