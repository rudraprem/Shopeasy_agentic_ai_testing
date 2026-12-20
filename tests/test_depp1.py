import deepeval
import pytest
from deepeval.metrics import AnswerRelevancyMetric, ContextualPrecisionMetric, ContextualRecallMetric
from deepeval.test_case import LLMTestCase
from pygments.lexers import resource

from app.agent import ShopEasyAgent
from deepeval.models import AnthropicModel
from deepeval.metrics import FaithfulnessMetric
from deepeval.metrics import HallucinationMetric


def test_deepeval_import(deepeval_model):
    assert AnswerRelevancyMetric is not None
    assert LLMTestCase is not None
    query="What is the status of order ORD-1042?"
    agent=ShopEasyAgent()
    response=agent.run(query)
    test_case=LLMTestCase(
        input=query,
        actual_output=response.answer,
        retrieval_context=response.retrieved_chunks

    )
    metric=AnswerRelevancyMetric(threshold=0.7,model=deepeval_model,include_reason=True)
    metric.measure(test_case)
    print("response",response.answer)
    print("metric values",metric.score)
    print(metric.reason)
    assert metric.score >=0.7



def test_deepeval_faithfulness(deepeval_model):
    agent=ShopEasyAgent()
    query = "What is the refund policy for electronics?"
    response = agent.run(query)
    test_case=LLMTestCase(input=query,actual_output=response.answer,retrieval_context=response.retrieved_chunks)
    metrics=FaithfulnessMetric(threshold=0.7,model=deepeval_model)
    metrics.measure(test_case)
    print("Answer:", response.answer)
    print("Faithfulness score:", metrics.score)
    print("Reason:", metrics.reason)

    assert metrics.score >= 0.7


def test_deepeval_hallucination(deepeval_model):
    context = [
        "Electronics can be returned within 15 days, "
        "unopened, with proof of purchase."
    ]
    actual_output = (
        "Electronics can be returned within 60 days, "
        "even after opening, without proof of purchase."
    )
    test_case = LLMTestCase(
        input="What is the refund policy for electronics?",
        actual_output=actual_output,
        context=context
    )

    metric = HallucinationMetric(
        threshold=0.3,
        model=deepeval_model
    )
    metric.measure(test_case)

    print("Hallucination score:", metric.score)
    print("Reason:", metric.reason)

    # The deliberately incorrect answer should be detected
    assert metric.score > 0.3




def test_live_agent_hallucination(deepeval_model):


    agent = ShopEasyAgent()

    query = "What is the refund policy for electronics?"
    response = agent.run(query)

    test_case = LLMTestCase(
        input=query,
        actual_output=response.answer,
        context=response.retrieved_chunks
    )

    metric = HallucinationMetric(
        threshold=0.7,
        model=deepeval_model
    )

    metric.measure(test_case)

    print("Agent answer:", response.answer)
    print("Hallucination score:", metric.score)
    print("Reason:", metric.reason)

    assert metric.score >= 0.7

def test_deepeval_contextual_precision(deepeval_model):


    agent = ShopEasyAgent()

    query = "What is the refund policy for electronics?"
    response = agent.run(query)

    test_case = LLMTestCase(
        input=query,
        actual_output=response.answer,
        expected_output=(
            "Electronics can be returned within 15 days, "
            "unopened, with proof of purchase."
        ),
        retrieval_context=response.retrieved_chunks
    )

    metric = ContextualPrecisionMetric(
        threshold=0.7,
        model=deepeval_model
    )

    metric.measure(test_case)

    print("Retrieved chunks:", response.retrieved_chunks)
    print("Contextual precision score:", metric.score)
    print("Reason:", metric.reason)

    assert metric.score >= 0.7



def test_deepeval_contextual_recall(deepeval_model):


    agent = ShopEasyAgent()

    query = "What is the refund policy for electronics?"
    response = agent.run(query)

    test_case = LLMTestCase(
        input=query,
        actual_output=response.answer,
        expected_output=(
            "Electronics can be returned within 15 days, "
            "unopened, with proof of purchase."
        ),
        retrieval_context=response.retrieved_chunks
    )

    metric = ContextualRecallMetric(
        threshold=0.7,
        model=deepeval_model
    )

    metric.measure(test_case)

    print("Retrieved chunks:", response.retrieved_chunks)
    print("Contextual recall score:", metric.score)
    print("Reason:", metric.reason)

    assert metric.score >= 0.7


