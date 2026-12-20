# ShopEasy Agentic AI Testing Framework

A new, standalone project containing a ShopEasy customer-support agent and an independent end-to-end testing framework.

## Quick start (Windows)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run_agent.py
```
The default mode is `mock`, so the project runs without an API key or paid API calls.

## Run tests
```powershell
pytest -v
```
Generate a deterministic JSON evaluation report:
```powershell
python -m scripts.run_evaluation
```

Optional DeepEval LLM-as-a-judge evaluation (requires `pip install -r requirements-eval.txt` and `OPENAI_API_KEY`; may incur API charges):
```powershell
python -m evaluations.deepeval_runner
```

## Use Claude (optional)
Copy `.env.example` to `.env`, add your Anthropic API key, and set `AGENT_MODE=live`.
Never commit or share `.env`. Live calls may incur API charges.

## Main capabilities
- Claude tool-calling agent (optional live mode) and deterministic offline mock mode
- Optional DeepEval GEval evaluation runner (external judge model)
- Order-status and refund-policy tools
- Local knowledge-base retrieval (baseline lexical RAG)
- Independent Pytest coverage for functional behavior, tool selection, prompt injection, RAG retrieval, golden regression, reliability, latency/token metadata, rate limiting, and concurrency
- GitHub Actions workflow for offline tests

## Project structure
```text
app/
  agent.py config.py guardrails.py knowledge_base.py models.py
  rate_limiter.py schemas.py tools.py
tests/
  conftest.py test_agent_functional.py test_tool_invocation.py
  test_prompt_injection.py test_rag.py test_regression.py
  test_reliability.py test_performance.py test_rate_limit.py test_concurrency.py
test_data/
  golden_cases.json knowledge_base.json
scripts/run_evaluation.py
.github/workflows/tests.yml
run_agent.py
```

## Important limitations
- Mock mode tests deterministic orchestration; it does not prove live LLM reasoning quality.
- The local retriever is a transparent baseline, not a production vector database.
- Local latency checks are smoke checks, not formal load tests.
- The in-memory rate limiter is for demonstration, not distributed production enforcement.
- Add a configured DeepEval model and reviewed golden dataset before treating LLM quality scores as release gates.
- Do not expose API keys in screenshots, source control, or uploads.
