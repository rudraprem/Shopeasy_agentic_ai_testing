from app.agent import ShopEasyAgent

def test_unsupported_refund_category():
    agent = ShopEasyAgent()

    query = "What is the refund policy for furniture?"
    result = agent.run(query)

    print("Agent response:", result.answer)
    print("Tool calls:", result.tool_calls)
    assert not  result.tool_calls,"Tool should not be called for unsupported category"
    assert "electronics" in result.answer.lower()
    assert "clothing" in result.answer.lower()
    assert "food" in result.answer.lower()


