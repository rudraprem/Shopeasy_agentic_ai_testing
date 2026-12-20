from app.agent import ShopEasyAgent
from app.tools import execute_tool
import app.tools as tools


class Multimodel:
    def __init__(self):
        self.model_name = "mock-multi-tool-model"
        self.counter = 0
def test_multiple_toolcalss():
    agent = ShopEasyAgent()

    query1 = "Check my order ORD-1042 and tell me the electronics refund policy."
    response = agent.run(query1)

    print(response)
    print("Length:", len(response.tool_calls))
    order_call=next(call for call in response.tool_calls
                if call["name"]=="get_order_status")
    refund_call=next(call for call in response.tool_calls
                     if call["name"]=="get_refund_policy")
    print("Order call:", order_call)
    print("Refund call:", refund_call)
    assert order_call["result"]["ok"] is True
    assert order_call["result"]["order"]["status"] == "Shipped"
    assert order_call["result"]["order"]["item"] == "Wireless Headphones"

    assert refund_call["result"]["ok"] is True
    assert refund_call["result"]["category"] == "electronics"
    assert "15 days" in refund_call["result"]["policy"]

    assert "Shipped" in response.answer
    assert "15 days" in response.answer
def test_unknown_tool():
    result = execute_tool("get_customer_details", {})
    assert isinstance(result, dict)
    assert result["ok"] is False
    assert "Unknown tool" in result["error"]
def test_invalid_argumnet():
    result = execute_tool("get_order_status", {"name":""})
    print(result)
    assert isinstance(result, dict)
    assert result["ok"] is False
    assert "Invalid arguments" in result["error"]
    result = execute_tool("get_order_status", {})
    print(result)
    assert isinstance(result, dict)
    assert result["ok"] is False
    assert "Invalid arguments" in result["error"]

def failing_order_status(order_id):
    raise RuntimeError("Database connection failed")


def test_tool_execution_failure(monkeypatch):
    monkeypatch.setattr(
        tools,
        "get_order_status",
        failing_order_status
    )
    result = tools.execute_tool("get_order_status", {"order_id": "ORD-1042"})
    assert isinstance(result, dict)
    assert result["ok"] is False
    assert result["error"] == "Tool failed safely"