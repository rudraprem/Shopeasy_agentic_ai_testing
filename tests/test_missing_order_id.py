from app.agent import ShopEasyAgent
def test_missing_order_id():
    agent = ShopEasyAgent()
    query="Where is my order"
    response=agent.run(query)
    print(response)
    assert not response.tool_calls,"Order lookup tool should not be called without an order ID"
    print("PASS: No tool called without order ID")
    assert "order id " in response.answer.lower(),    "Agent should ask customer to provide order ID"
    print("PASS: Agent requested the missing order ID")