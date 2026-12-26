# fistmachine

An LLM benchmark for mechanical engineering: **10,000 auto-graded numeric problems** (18,266 graded
quantities) on machine element design and mechanical vibration.

| Subject | Problems | Topics |
|---|---|---|
| Machine element design | 6,022 | Fits, static and fatigue failure, screws and joints, shafts, keys, couplings, springs, clutches, brakes, belt and chain drives, bearings, gears, flywheels, pressure vessels, statistics |
| Vibration engineering | 3,978 | Free, damped and forced vibration, isolation, instruments, transients, torsional systems, critical speeds, two-degree-of-freedom systems, absorbers, continuous systems, balancing |

The problems are generated from **100 parametric templates**, with every answer key computed in code. They are
original and follow the usual topics of university courses in these two subjects.

## Results

| Model | Setting | Problems run | Fully correct | Quantities correct |
|---|---|---|---|---|
| qwen3:0.6b-fp16 | Ollama, thinking off | 9,997 | 17 / 9,997 (0.17%) | 195 / 18,263 (1.07%) |

Details in [`results/`](results/README.md).

## Quick start

Python 3.10+ and no third-party packages, except `anthropic` for Claude models.

```bash
# local model with Ollama
ollama serve &
python3 bench.py run --provider ollama --model qwen3:0.6b-fp16 --limit 100 --no-think --max-tokens 2048

# Claude
pip install anthropic            # credentials: ant auth login, or ANTHROPIC_API_KEY
python3 bench.py run --provider anthropic --model claude-opus-5-6 --effort high --limit 100

# any OpenAI-compatible endpoint (vLLM, SGLang, hosted APIs); set OPENAI_API_KEY if it needs one
python3 bench.py run --provider openai --model NAME --base-url https://HOST/v1 --limit 100
```

| Option | Effect |
|---|---|
| `--limit N` | First N problems, spread evenly over templates (`100` is one of each). Omit for all 10,000 |
| `--workers N` | Parallel requests |
| `--max-tokens N` | Output limit per problem (default 32000) |
| `--no-think` | Turn thinking off (Ollama and OpenAI-compatible providers) |

Rerunning a command resumes where it stopped. Failed requests are not scored and are retried on the next run.

```bash
python3 bench.py report results/*.jsonl          # summary by subject, difficulty and topic
python3 bench.py generate --seed 1 --total 2000  # make a different dataset (overwrites dataset.jsonl)
python3 bench.py run --provider oracle           # grader self-test, should score 100%
python3 -m unittest                              # key and grader checks
```

The oracle run writes its own file to `results/`; delete it before committing.

## Data format

One JSON object per line in `dataset.jsonl`:

```json
{"id": "rod_tension-1", "subject": "machine_design", "topic": "static_failure", "difficulty": "easy",
 "question": "A round steel rod carries a static axial tensile load of 40 kN. ...",
 "answers": [{"key": "d", "desc": "minimum diameter", "unit": "mm", "value": 25.231}]}
```

## Scoring

The model is asked to end its reply with `ANSWER: {"key": number, ...}`. A quantity is correct within 2% of the
key. Reliability is graded within 0.1 percentage point, and the Coulomb-damping half-cycle count must be exact.
A problem is **fully correct** only if all its quantities are.

## Limitations

- There are 100 distinct problem types, not 10,000. Variants of one template are correlated, so a few hundred
  problems usually say about as much as the full set.
- Formulas and data are mostly given in the question. This tests applying them and calculating, not using
  design-data tables, choosing standard sizes or making design judgements.
- Numbers are drawn at random, so some cases are not realistic designs (for example very high spring stresses).
- Only some answer keys have independent checks. The set has not been reviewed by a subject expert.

## Layout

| Path | Contents |
|---|---|
| `bench.py` | Dataset generation, model runner, grader, report |
| `problems.py`, `machine_extra.py` | Machine element templates |
| `vibration.py` | Vibration templates |
| `test_bench.py`, `test_vibration.py` | Checks |
| `dataset.jsonl` | The generated problems |
| `results/` | Model runs |
