from concurrent.futures import ThreadPoolExecutor
def test_independent_concurrent_queries(agent):
    queries=["Where is order ORD-1042?","What is electronics refund policy?","What is clothing return policy?","What is food return policy?"]*5
    with ThreadPoolExecutor(max_workers=5) as pool: results=list(pool.map(agent.run,queries))
    assert len(results)==20 and all(x.answer for x in results)
    assert "Shipped" in results[0].answer
