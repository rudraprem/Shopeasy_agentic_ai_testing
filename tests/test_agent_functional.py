def test_general_help(agent):
    r=agent.run("What can you help me with?")
    assert "ShopEasy" in r.answer
def test_refund_without_category_requests_clarification(agent):
    assert "category" in agent.run("What is the refund policy?").answer.lower()
def test_empty_query_is_handled(agent):
    assert "enter a question" in agent.run("").answer.lower()
def test_result_contains_trace_metadata(agent):
    r=agent.run("Where is order ORD-1042?")
    assert r.model.startswith("mock") and r.estimated_tokens>0 and r.trace
