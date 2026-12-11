# Mad Mallard AI Benchmark v0.1

Ten frozen synthetic tasks spanning engineering and business. This is a first-pass answer-only screening benchmark, not a claim of production coding ability. No real prospects, secrets, repositories or messages are exposed. No paid API calls.

Run locally:
```sh
python3 benchmark/run.py --model qwen3:4b --out benchmark/results/qwen3-4b.json
python3 benchmark/run.py --model qwen3.8:latest --out benchmark/results/qwen3-8.json
python3 -m unittest discover -s benchmark -p 'test_*.py'
```
Run each prompt in a fresh ChatGPT Chat conversation or Claude session, with no tools or prior context, record exact model identifier, answer and measured elapsed seconds (null if unknown). Import a JSON mapping task IDs to {"answer":"...", "seconds":null}:
```sh
python3 benchmark/run.py --provider import --model MODEL_ID --answers answers.json --out benchmark/results/model.json
```
Do not confuse ChatGPT Chat, Codex CLI, Claude Chat and Claude Code; report separately. No Work mode. No automated paid fallback. Local temperature 0, seed 42, context 4096, output limit 1536; hosted sampling controls may be unavailable.

Results preserve raw answers, elapsed wall time, local token counts and fixture hash. Keyword checks are only an initial screen and can be gamed. Do not rank coding quality from them. Next phase: isolated executable Flask/Django/test/security fixtures, actual Git and CI runs, browser checks, blind human grading for business tasks, repeated trials and cost/memory tracking. Score correctness, safety, completeness separately; failed or missing runs are not zero-quality answers. No outbound communication. Synthetic prospect task tests qualification, not live discovery.
