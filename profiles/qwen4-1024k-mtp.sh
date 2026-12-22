#!/usr/bin/env bash
set -euo pipefail

AMP="/mnt/nvme_lin/llamAmpere/v0.9.2/llamampere-v0.9.2-linux-x86_64-cuda12-server"

exec "$AMP/llama-server" \
  -m /home/ai6/models/qwen4/Qwen4-35B-A3B-IQ4_XS.gguf \
  --alias qwen4-35b-a3b \
  --host 127.0.0.1 \
  --port 8081 \
  -c 1048576 \
  --n-cpu-moe auto \
  --fit on \
  --fit-target 1024 \
  -fa on \
  -ctk sjkvarn4 \
  -ctv sjkvarn4 \
  --spec-type draft-mtp \
  --spec-draft-n-max 3 \
  --no-spec-mb-mtp \
  --reasoning-budget 1024 \
  --load-mode mmap \
  --cache-ram 0 \
  --no-cache-disk \
  -np 1 \
  -t 32 \
  -tb 16
