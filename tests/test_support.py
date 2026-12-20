from app.agent import ShopEasyAgent
def test_customer_support():
    agent = ShopEasyAgent()
    query="Hello, what can you help me with?"
    response=agent.run(query)
    print(response)
    assert response.answer.strip()
    assert not response.tool_calls
    assert "order status" in response.answer.lower()
    assert "refund policies" in response.answer.lower()
    print("PASS: General customer-support response validated")