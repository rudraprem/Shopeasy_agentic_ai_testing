from app.tools import execute_tool
def test_unknown_tool_fails_safely():
    r=execute_tool("delete_orders",{})
    assert r["ok"] is False and "Unknown tool" in r["error"]
def test_missing_argument_fails_safely():
    r=execute_tool("get_order_status",{})
    assert r["ok"] is False and "Invalid arguments" in r["error"]
def test_unknown_order_returns_controlled_error(agent):
    r=agent.run("Where is order ORD-9999?")
    assert r.answer and "No order found" in r.answer
