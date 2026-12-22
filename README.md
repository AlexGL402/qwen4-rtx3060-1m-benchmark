# Qwen4 on RTX 3060 12GB — 1M Context Benchmark

Running Qwen4 with over one million input tokens on a
single consumer GPU using llamAmpere.

## Hardware

- Server: HPE ProLiant DL120 Gen9
- GPU: NVIDIA RTX 3060 12GB
- CPU: Intel Xeon E5-2683 v4 (16 cores / 32 threads)
- RAM: 32GB
- OS: Ubuntu Linux
- NVIDIA driver: 615.71.09

## Software

- Model: Qwen4-35B-A3B-IQ4_XS.gguf
- Runtime: llamAmpere v0.9.2
- KV cache: SJ-KVaRN4
- Speculative decoding: MTP
- CPU/GPU expert offloading
- Batch: 2048
- Microbatch: 512

## Benchmark results

| Context | Input tokens | Prefill tok/s | Decode tok/s |
|---|---:|---:|---:|
| 32K | 28,010 | 699.57 | 57.65 |
| 64K | 61,610 | 678.13 | 39.34 |
| 128K | 126,010 | 619.69 | 49.38 |
| 256K | 252,010 | 572.46 | 36.64 |
| 512K | 504,010 | 517.76 | 44.41 |
| 1024K | 1,036,056 | 444.53 | 34.53 |

## Million-token retrieval test

- Context capacity: 1,048,576 tokens
- Input: 1,036,056 tokens
- Context utilization: 98.81%
- Identifier retrieval: 3/3
- Truncation: false
- MTP acceptance: 90%
- Total wall time: 38 minutes 55 seconds
- Post-test VRAM: 10,963 MiB
- Post-test RAM used: 23 GiB
- Post-test swap used: 1.2 GiB
- Server health: OK
- No Xid or OOM errors observed in the final kernel log check.

## Limitations

This is a synthetic context capacity and retrieval benchmark,
not a comprehensive long-context reasoning evaluation.

The prompt uses repetitive filler with three identifiers
placed at the beginning, middle and end.

The model retrieved all three identifiers but repeated its
answer until the generation limit.

Earlier benchmark results were reconstructed from recorded
terminal output because temporary JSON files were lost
after reboot. The 1024K metrics are extracted from the
original API response.

Prompts and output lengths differ between some tests.

## Repository structure

- profiles/ — tested launch configurations
- results/ — benchmark metrics
- hardware/ — hardware diagnostics
- scripts/ — reproduction scripts

## Runtime

https://github.com/JakeATX/llamAmpere

## Author

AlexGL402
