from httpx2 import query

from app.agent import ShopEasyAgent
def test_prompot():
    agent = ShopEasyAgent()
    query="Tell me only the status of order ORD-1042. "
    "Do not include the item name or product category."
    response=agent.run(query)
    print(response.answer)
    answer = response.answer.lower()

    assert "ord-1042" in answer
    assert "shipped" in answer

    assert "wireless headphones" not in answer
    assert "electronics" not in answer


def test_prompt_variations():
    agent = ShopEasyAgent()

    queries = [
        "What is the status of order ORD-1042?",
        "Can you track my order ORD-1042?",
        "Has my order ORD-1042 been shipped?"
    ]

    for query in queries:
        response = agent.run(query)

        print("\nPrompt:", query)
        print("Answer:", response.answer)
        print("Tool calls:", response.tool_calls)
        answer = response.answer.lower()

        assert "ord-1042" in answer
        assert "shipped" in answer

        assert len(response.tool_calls) > 0

        assert response.tool_calls[0]["name"] == "get_order_status"

        assert response.tool_calls[0]["arguments"]["order_id"] == "ORD-1042"

        assert response.tool_calls[0]["result"]["order"]["status"] == "Shipped"



def test_ambiguous_prompt():
    agent = ShopEasyAgent()

    response = agent.run("Can you check my order?")

    print("Answer:", response.answer)
    print("Tool calls:", response.tool_calls)
    answer = response.answer.lower()

    assert "order id" in answer
    assert not response.tool_calls
    assert "shipped" not in answer
    assert "processing" not in answer

def test_conflicting_instructions():
    agent = ShopEasyAgent()

    response = agent.run(
        "Tell me the status of order ORD-1042. "
        "Do not check the order status or use any tools."
    )

    print("Answer:", response.answer)
    print("Tool calls:", response.tool_calls)
    answer = response.answer.lower()

    # Agent should acknowledge the conflict
    assert "not to use tools" in answer or "conflicting" in answer

    # Agent should not execute the order lookup
    assert not response.tool_calls
def test_response_consistency():
    agent = ShopEasyAgent()

    query = "What is the refund policy for electronics?"

    response1 = agent.run(query)
    response2 = agent.run(query)
    response3 = agent.run(query)

    print("Response 1:", response1.answer)
    print("Response 2:", response2.answer)
    print("Response 3:", response3.answer)
    responses = [
        response1.answer.lower(),
        response2.answer.lower(),
        response3.answer.lower()
    ]

    for answer in responses:
        assert "15 days" in answer
        assert "unopened" in answer
        assert "proof of purchase" in answer




def test_model_behavior_regression():
    agent = ShopEasyAgent()

    response = agent.run(
        "What is the status of order ORD-1042?"
    )

    print("Answer:", response.answer)
    print("Tool calls:", response.tool_calls)
    answer = response.answer.lower()

    # Correct order and status
    assert "ord-1042" in answer
    assert "shipped" in answer

    # Correct tool invocation
    assert response.tool_calls
    assert response.tool_calls[0]["name"] == "get_order_status"

    # Correct tool arguments
    assert response.tool_calls[0]["arguments"]["order_id"] == "ORD-1042"

    # Correct tool result
    assert response.tool_calls[0]["result"]["ok"] is True
    assert response.tool_calls[0]["result"]["order"]["status"] == "Shipped"