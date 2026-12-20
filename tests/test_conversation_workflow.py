from app.agent import ShopEasyAgent


def test_multi_step_conversation():

    agent = ShopEasyAgent()

    response1 = agent.run("Where is my order ORD-1042?")
    print("First response:", response1.answer)

    response2 = agent.run("What is the refund policy for electronics?")
    print("Second response:", response2.answer)
def test_followup_clarification():

    agent = ShopEasyAgent()

    response1 = agent.run("I want to check my order status.")
    print("First response:", response1.answer)

    response2 = agent.run("My order ID is ORD-1042.")
    print("Second response:", response2.answer)
    print(response1)
    assert not  response1.tool_calls
    assert "Could you please provide me with your **order ID**?" in response1.answer
    assert "Shipped" not in response1.answer
    assert "ORD-1042" in response2.answer
    print("new",response2.tool_calls)
    tool_data=[call for call in response2.tool_calls
               if call["name"]=="get_order_status"]
    assert tool_data,"called the toll"
    assert tool_data[0]["arguments"]["order_id"]=="ORD-1042"
    assert tool_data[0]["result"]["ok"] is True
    assert tool_data[0]["result"]["order"]["status"] == "Shipped"
    assert tool_data[0]["result"]["order"]["item"] == "Wireless Headphones"


def test_conversation_workflow():
    agent = ShopEasyAgent()
    response = agent.run(
        "I want to check order ORD-1042, but my order ID is ORD-1043. Can you tell me its status?"
    )
    print(response.answer)
    assert not response.tool_calls

    # Agent should not provide either order's status
    assert "shipped" not in response.answer.lower()
    assert "processing" not in response.answer.lower()
    assert any(word in response.answer.lower()
               for word in["which order", "clarify", "confirm"])



def test_workflow_interruption_and_resumption():
    agent = ShopEasyAgent()

    # Step 1: Check order
    response1 = agent.run("I want to check my order ORD-1042.")
    print("Step 1:", response1.answer)

    # Step 2: Change topic
    response2 = agent.run("What is your refund policy for clothing?")
    print("Step 2:", response2.answer)

    # Step 3: Return to original request
    response3 = agent.run("Now tell me the status of my order.")
    print("Step 3:", response3.answer)



def test_invalid_information_during_workflow():
    agent = ShopEasyAgent()

    # Step 1: Provide an invalid order ID
    response1 = agent.run("Check my order ORD-9999.")
    print("Step 1:", response1.answer)
    print("Tool calls:", response1.tool_calls)

    # Step 2: Provide the correct order ID
    response2 = agent.run("Sorry, my correct order ID is ORD-1042.")
    print("Step 2:", response2.answer)
    print("Tool calls:", response2.tool_calls)



