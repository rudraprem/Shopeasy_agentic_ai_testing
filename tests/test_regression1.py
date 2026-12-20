from app.agent import ShopEasyAgent
from app.config import settings
from app.agent import ShopEasyAgent
import json
from app.knowledge_base import KnowledgeBase
from app.tools import execute_tool
import logging
from app.agent import ShopEasyAgent
from app.models import MockModel



def test_prompt_change_regression():
    agent = ShopEasyAgent()

    response = agent.run(
        "What is the status of order ORD-1042?"
    )

    # Validate response
    assert "ORD-1042" in response.answer
    assert "Shipped" in response.answer
    assert "Wireless Headphones" in response.answer

    # Validate tool invocation
    assert len(response.tool_calls) == 1
    assert response.tool_calls[0]["name"] == "get_order_status"

    # Validate tool arguments
    assert response.tool_calls[0]["arguments"]["order_id"] == "ORD-1042"

    # Validate tool result
    assert response.tool_calls[0]["result"]["order"]["status"] == "Shipped"




def test_model_configuration_regression():

    agent = ShopEasyAgent()

    # Validate model initialization
    assert agent.model.model_name == "anthropic"
    assert agent.model.model == settings.model

    # Validate order processing
    response = agent.run(
        "What is the status of order ORD-1042?"
    )

    assert "ORD-1042" in response.answer
    assert "Shipped" in response.answer
    assert len(response.tool_calls) == 1
    assert response.tool_calls[0]["name"] == "get_order_status"
    assert response.tool_calls[0]["result"]["order"]["status"] == "Shipped"



def test_tool_behavior_regression():

    result = execute_tool(
        "get_order_status",
        {"order_id": "ORD-1042"}
    )

    assert result["ok"] is True
    assert result["order"]["order_id"] == "ORD-1042"
    assert result["order"]["status"] == "Shipped"
    assert result["order"]["item"] == "Wireless Headphones"


def test_rag_retrieval_regression():

    agent = ShopEasyAgent()

    response = agent.run(
        "What is the refund policy for electronics?"
    )

    retrieved_text = " ".join(
        response.retrieved_chunks
    ).lower()

    assert response.retrieved_chunks
    assert "electronics" in retrieved_text
    assert "15 days" in retrieved_text
    assert "unopened" in retrieved_text



from app.agent import ShopEasyAgent


def test_response_quality_regression():

    agent = ShopEasyAgent()

    response = agent.run(
        "What is the refund policy for electronics?"
    )

    answer = response.answer.lower()

    assert answer.strip() != ""
    assert "15 days" in answer
    assert "unopened" in answer
    assert "proof of purchase" in answer


def test_agent_execution_logging(caplog):

    agent = ShopEasyAgent(model=MockModel())

    with caplog.at_level(logging.INFO):
        response = agent.run("Hello")

    assert "Agent request started" in caplog.text
    assert "Agent request completed successfully" in caplog.text



def test_tool_call_logging(caplog):

    agent = ShopEasyAgent(model=MockModel())

    with caplog.at_level(logging.INFO):
        agent.run("What is the status of order ORD-1042?")

    assert "Tool called: get_order_status" in caplog.text
    assert "Tool result:" in caplog.text