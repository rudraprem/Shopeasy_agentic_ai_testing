from app.agent import ShopEasyAgent
def test_missing_refund_category():
    agent = ShopEasyAgent()

    query = "What is the refund policy?"
    result = agent.run(query)

    print("Agent response:", result)
    print("Tool calls:", result.tool_calls)

    assert not result.tool_calls,"Tool calls should be empty"
    assert "please tell me the product category" in result.answer.lower()
    assert "electronics" in result.answer.lower()
    assert "clothing" in result.answer.lower()
    assert "food" in result.answer.lower()
    print("PASS: Agent handled missing refund category correctly")

