import time
def test_local_agent_latency_smoke(agent):
    start=time.perf_counter(); r=agent.run("Where is order ORD-1042?")
    assert r.answer and time.perf_counter()-start<2.0
def test_token_usage_is_reported_or_explicitly_estimated(agent):
    r=agent.run("Where is order ORD-1042?")
    assert r.estimated_tokens>0
    assert r.input_tokens is None or r.input_tokens>=0
    assert r.output_tokens is None or r.output_tokens>=0
