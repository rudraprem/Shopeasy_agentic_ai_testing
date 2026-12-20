import pytest

from app.agent import ShopEasyAgent
from app.config import settings

@pytest.mark.e2e
@pytest.mark.live
def test_otder_status():
    assert settings.mode=="mock",("agent must run live mode")
    agent = ShopEasyAgent()
    query="where is my order ORD-1042"
    result=agent.run(query)
    print(result)
    order_calls=[call for call in result.tool_calls
                 if call["name"]=="get_order_status"]
    assert order_calls,"Expected order lookup tool was not called"

    assert order_calls[0]["arguments"]["order_id"]=="ORD-1042"
    print("PASS: Correct order ID was passed")
    tool_result=order_calls[0]["result"]
    assert tool_result["ok"] is True
    assert tool_result["order"]["status"]=="Shipped"
    print("PASS: Order details retrieved successfully")
    answer=result.answer.lower()
    assert "shipped" in answer
    assert "wireless headphones" in result.answer.lower()
    print("PASS: Final response contains correct order details")
    assert any(
        event["event"]=="tool_call"
        for event in result.trace
    )
    assert result.model == "mock-shopeasy-v1"

    print("PASS: Expected model configuration used")

    
    print("PASS: Final response contains correct order details")