from app.agent import ShopEasyAgent

def test_order_lowercase():
    agent = ShopEasyAgent()
    query="where is my order ord-1042?"
    response=agent.run(query)
    print(response)
    order_calls=[call for call in response.tool_calls
                 if call["name"]=="get_order_status"]
    assert order_calls,"no tool was called"
    print("PASS: no tool was called")
    tool_result=order_calls[0]["result"]
    print(tool_result)
    assert tool_result["ok"] is True
    print(tool_result["order"]["status"])
    assert tool_result["order"]["status"] == "Shipped"
