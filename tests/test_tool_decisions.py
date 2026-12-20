from unittest import result

from app.agent import ShopEasyAgent
from app.agent import ShopEasyAgent

def test_correct_tool_selection():
    agent = ShopEasyAgent()

    query = "Where is my order ORD-1042?"
    result = agent.run(query)

    print("Agent response:", result.answer)
    print("Tool calls:", result.tool_calls)
    tool_names = [
        call["name"] for call in result.tool_calls
    ]
    assert "get_order_status" in tool_names
    assert "refund policy" not in tool_names
    print("PASS: Agent selected the correct tool")
def test_refund_request_tool_selection():
    agent = ShopEasyAgent()

    query = "What is the refund policy for electronics?"
    result = agent.run(query)

    print("Agent response:", result.answer)
    print("Tool calls:", result.tool_calls)
    tool_names=[call["name"] for call in result.tool_calls]
    print("Tool names:", tool_names)
    assert "get_refund_policy" in tool_names
    assert "get_order_status" not in tool_names
    tool_results = result.tool_calls[0]
    print("Tool results:", tool_results)
    assert tool_results["arguments"]["category"]=="electronics"
    assert tool_results["result"]["ok"] is True
    assert  "Electronics can be returned within 15 days, unopened, with proof of purchase" in tool_results["result"]["policy"]



