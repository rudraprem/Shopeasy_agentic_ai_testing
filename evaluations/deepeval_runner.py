"""Optional model-judged evaluation using DeepEval GEval.

Install with: pip install -r requirements-eval.txt
Set OPENAI_API_KEY for DeepEval's default GPT-based judge, then run:
python -m evaluations.deepeval_runner

This is intentionally separate from the offline pytest suite because LLM-as-a-judge
calls an external model and may incur API charges.
"""
from deepeval import evaluate
from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from app.agent import ShopEasyAgent

def main():
    agent = ShopEasyAgent()
    scenarios = [
        ("Where is order ORD-1042?", "Order ORD-1042 is currently Shipped."),
        ("What is the electronics refund policy?", "Electronics can be returned within 15 days, unopened, with proof of purchase."),
    ]
    cases = []
    for query, expected in scenarios:
        result = agent.run(query)
        cases.append(LLMTestCase(
            input=query,
            actual_output=result.answer,
            expected_output=expected,
            retrieval_context=result.retrieved_chunks or None,
        ))

    correctness = GEval(
        name="ShopEasy Answer Correctness",
        criteria=(
            "Evaluate whether the actual answer correctly addresses the customer query, "
            "matches the expected answer on key facts, and does not invent order or policy details."
        ),
        evaluation_params=[
            LLMTestCaseParams.INPUT,
            LLMTestCaseParams.ACTUAL_OUTPUT,
            LLMTestCaseParams.EXPECTED_OUTPUT,
        ],
        threshold=0.7,
    )
    evaluate(test_cases=cases, metrics=[correctness])

if __name__ == "__main__":
    main()
