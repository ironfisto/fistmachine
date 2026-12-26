# Results

Dataset: seed 0, 10,000 problems, id `377d9883` (first 8 hex digits of the SHA-256 of `dataset.jsonl`).

## qwen3:0.6b-fp16, thinking off

First 100 problems (one per template), Ollama 0.40.19, RTX 2060 6 GB, `--max-tokens 2048`.

| Subject | Problems fully correct |
|---|---|
| Machine element design | 0 / 61 |
| Vibration engineering | 0 / 39 |
| **Total** | **0 / 100** |

| Difficulty | Problems fully correct |
|---|---|
| Easy | 0 / 19 |
| Medium | 0 / 58 |
| Hard | 0 / 23 |

- Individual quantities correct: 1 / 181 (0.6%)
- Replies with no parsable answer: 6
- One request returned HTTP 500 and was retried on a second pass

The replies that were inspected mostly state a number without calculating it. A model this small gives a floor
score; it does not show how well the benchmark separates stronger models.

With thinking on, a 3-problem trial (not stored here) scored 0 / 3: two replies used the whole 4,096-token
limit on thinking and never answered.

Raw replies and per-quantity marks: `qwen3_0.6b-fp16-nothink-377d9883.jsonl`.
