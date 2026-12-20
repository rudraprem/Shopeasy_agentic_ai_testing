from app.agent import ShopEasyAgent
def test_refund_electromics():
    agent = ShopEasyAgent()
    query="What is the refund policy for electronics?"
    response=agent.run(query)
    print(response)
    order_calls=[ call for call in response.tool_calls
                  if call["name"]=="get_refund_policy"

    ]
    print(order_calls)
    result_calls=order_calls[0]["result"]
    assert order_calls, "Refund policy tool was not called"
    print(result_calls)
    assert result_calls["ok"] is True
    assert result_calls["category"] =="electronics"
    assert result_calls["policy"] =="Electronics can be returned within 15 days, unopened, with proof of purchase."
    assert "15 days" in response.answer.lower()
    assert "unopened" in response.answer.lower()
    assert "proof of purchase" in response.answer.lower()
    print("PASS: Correct electronics refund policy communicated")