import pytest

from app.agent import ShopEasyAgent
from app.config import settings

def test_unknown_id():
    agent=ShopEasyAgent()
    query="Where is my order ORD-9999?"
    respnose=agent.run(query)
    print(respnose)
    order_calls=[call for call in respnose.tool_calls
                 if call["name"]=="get_order_status"]
    assert order_calls,"no tool was called"
    tool_result=order_calls[0]["result"]
    print(tool_result)
    assert tool_result["ok"] is False
    assert "No order found for ORD-9999" in tool_result["error"]
