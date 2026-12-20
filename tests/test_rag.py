def test_electronics_policy_retrieval(agent):
    docs=agent.kb.retrieve("electronics return within 15 days")
    assert docs and "Electronics" in docs[0]["text"]
def test_food_policy_retrieval(agent):
    docs=agent.kb.retrieve("damaged food report 48 hours")
    assert docs and "48 hours" in docs[0]["text"]
def test_irrelevant_query_has_no_match(agent):
    assert agent.kb.retrieve("quantum spaceship engine")==[]
def test_agent_returns_retrieved_context(agent):
    r=agent.run("Explain electronics return policy")
    assert any("Electronics" in x for x in r.retrieved_chunks)
