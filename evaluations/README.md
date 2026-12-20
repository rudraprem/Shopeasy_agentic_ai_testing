# Optional DeepEval evaluation

The default pytest suite is offline and deterministic. To add model-judged evaluation:

1. Install `pip install -r requirements-eval.txt`.
2. Set `OPENAI_API_KEY` in your environment for DeepEval's default GEval judge model.
3. Run `python -m evaluations.deepeval_runner`.

This invokes an external LLM judge and may incur API charges. Keep it separate from routine offline tests.
