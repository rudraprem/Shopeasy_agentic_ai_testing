from app.agent import ShopEasyAgent

def test_shop_easy_agent():
    agent = ShopEasyAgent()
    query="What is the status of order ORD-1042?"
    response=agent.run(query)
    print(response.answer)
    assert "shipped" in response.answer.lower()
    assert "processing" not in response.answer.lower()
def test_answer_relevance():
    agent = ShopEasyAgent()
    query = "What is the status of order ORD-1042?"
    response = agent.run(query)

    answer = response.answer.lower()

    assert "ord-1042" in answer
    assert "shipped" in answer
    assert "refund policy" not in answer
    assert "food items" not in answer


def test_answer_faithfulness():
    agent = ShopEasyAgent()

    query = "What is the refund policy for electronics?"
    response = agent.run(query)

    answer = response.answer.lower()

    # Verify policy facts
    assert "15 days" in answer
    assert "unopened" in answer
    assert "proof of purchase" in answer

    # Verify unsupported claims are absent
    assert "opened electronics are eligible" not in answer
    assert "guaranteed full refund" not in answer

    print("Answer:", response.answer)




def test_hallucination_evaluation():
    agent = ShopEasyAgent()

    query = "What is the refund policy for laptops?"
    response = agent.run(query)

    answer = response.answer.lower()

    print("Answer:", response.answer)

    # Check that the agent does not invent a laptop-specific policy
    assert "60 days" not in answer
    assert "90 days" not in answer

    # If it provides the electronics policy, verify the facts
    if "electronics" in answer:
        assert "15 days" in answer
        assert "unopened" in answer

    # Check for unsupported refund guarantees
    assert "guaranteed full refund" not in answer


def test_contextual_precision():
    agent = ShopEasyAgent()

    query = "What is the refund policy for electronics?"
    response = agent.run(query)

    chunks = response.retrieved_chunks

    print("\nRetrieved chunks:")
    for chunk in chunks:
        print("-", chunk)

    # Identify relevant chunks
    relevant_chunks = [
        chunk for chunk in chunks
        if "electronics" in chunk.lower()
        and "15 days" in chunk.lower()
    ]

    total_chunks = len(chunks)
    relevant_count = len(relevant_chunks)

    precision = (
        relevant_count / total_chunks
        if total_chunks > 0 else 0
    )

    print("Total chunks:", total_chunks)
    print("Relevant chunks:", relevant_count)
    print("Contextual precision:", round(precision * 100, 2), "%")

    assert total_chunks > 0
    assert relevant_count > 0


def test_contextual_recall():
    agent = ShopEasyAgent()

    query = "What is the refund policy for electronics?"
    response = agent.run(query)

    chunks = response.retrieved_chunks

    # Combine retrieved chunks into one string
    context = " ".join(chunks).lower()

    # Expected information
    expected_facts = [
        "15 days",
        "unopened",
        "proof of purchase"
    ]

    retrieved_facts = [
        fact for fact in expected_facts
        if fact in context
    ]

    total_facts = len(expected_facts)
    found_facts = len(retrieved_facts)

    recall = found_facts / total_facts if total_facts else 0

    print("Expected facts:", expected_facts)
    print("Retrieved facts:", retrieved_facts)
    print("Contextual recall:", round(recall * 100, 2), "%")

    assert found_facts > 0