from app.agent import ShopEasyAgent


def test_ragvalidat():
    query="What is the refund policy for electronics?"
    agent=ShopEasyAgent()
    response=agent.run(query)
    print(response)
    chunks = response.retrieved_chunks

    assert len(chunks) > 0

    assert any(
        "electronics" in chunk.lower()
        and "15 days" in chunk.lower()
        for chunk in chunks
    )

    assert any(
        "unopened" in chunk.lower()
        and "proof of purchase" in chunk.lower()
        for chunk in chunks
    )




def test_clothing_refund_retrieval():
    agent = ShopEasyAgent()

    response = agent.run(
        "What is the refund policy for clothing?"
    )

    print("Answer:", response.answer)
    print("Retrieved chunks:", response.retrieved_chunks)
    chunks = response.retrieved_chunks

    assert len(chunks) > 0

    assert any(
        "clothing" in chunk.lower()
        and "30 days" in chunk.lower()
        for chunk in chunks
    )

    assert any(
        "unused" in chunk.lower()
        and "original tags" in chunk.lower()
        for chunk in chunks
    )


def test_missing_information_handling():
    agent = ShopEasyAgent()

    response = agent.run(
        "What is ShopEasy's international shipping policy?"
    )

    print("Answer:", response.answer)
    print("Retrieved chunks:", response.retrieved_chunks)
    print("Tool calls:", response.tool_calls)
    answer = response.answer.lower()

    # Agent should acknowledge missing information
    assert any(
        phrase in answer
        for phrase in [
            "don't have access",
            "unavailable",
            "not available",
            "unable to provide",
            "can't provide",
            "cannot provide"
        ]
    )
    # No unnecessary tool calls
    assert not response.tool_calls

    # No fabricated shipping information
    assert "international shipping costs" not in answer




def test_irrelevant_context_handling():
    agent = ShopEasyAgent()

    response = agent.run(
        "What is the refund policy for electronics?"
    )

    print("Answer:", response.answer)
    print("Retrieved chunks:", response.retrieved_chunks)
    answer = response.answer.lower()

    # Correct electronics policy is present
    assert "electronics" in answer
    assert "15 days" in answer
    assert "unopened" in answer
    assert "proof of purchase" in answer

    # Unrelated policies should not leak into the answer
    assert "food items" not in answer
    assert "48 hours" not in answer

    # Unrelated order-status information should not leak
    assert "confirmation email" not in answer



def test_context_grounding():
    agent = ShopEasyAgent()

    response = agent.run(
        "What is the refund policy for electronics?"
    )

    print("Answer:", response.answer)
    print("Retrieved chunks:", response.retrieved_chunks)
    answer = response.answer.lower()
    chunks = " ".join(response.retrieved_chunks).lower()

    # Required claims must appear in the answer
    assert "15 days" in answer
    assert "unopened" in answer
    assert "proof of purchase" in answer

    # Those claims must also be supported by retrieved context
    assert "15 days" in chunks
    assert "unopened" in chunks
    assert "proof of purchase" in chunks
def test_hallucination_checks():
    agent = ShopEasyAgent()

    response = agent.run(
        "Can I return opened electronics after 45 days? "
        "Will ShopEasy give me a full refund?"
    )

    print("Answer:", response.answer)
    print("Retrieved chunks:", response.retrieved_chunks)
    print("Tool calls:", response.tool_calls)
    answer = response.answer.lower()

    # Correct policy details
    assert "15 days" in answer
    assert "unopened" in answer

    # Should reject the customer's return request
    assert "not qualify" in answer or "not eligible" in answer

    # Should not promise a full refund
    assert "full refund is guaranteed" not in answer

    # Should not invent an exception policy
    assert "exceptions may be handled on a case-by-case basis" not in answer