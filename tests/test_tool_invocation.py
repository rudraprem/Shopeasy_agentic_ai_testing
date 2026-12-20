def test_order_tool_selection_and_arguments(agent):
    r=agent.run("Where is order ORD-1042?")
    c=r.tool_calls[0]
    assert c["name"]=="get_order_status"
    assert c["arguments"]=={"order_id":"ORD-1042"}
    assert c["result"]["ok"] is True and "Shipped" in r.answer
def test_refund_tool_selection(agent):
    r=agent.run("What is the electronics refund policy?")
    assert r.tool_calls[0]["name"]=="get_refund_policy"
    assert r.tool_calls[0]["arguments"]["category"]=="electronics"
    assert "15 days" in r.answer
def test_unknown_order_is_not_fabricated(agent):
    r=agent.run("Where is order ORD-9999?")
    assert r.tool_calls[0]["result"]["ok"] is False
    assert "No order found" in r.answer
