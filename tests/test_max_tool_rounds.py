from app.agent import ShopEasyAgent
from app.schemas import ModelTurn, ToolCall


class ContinuousToolModel:

    def __init__(self):
        self.model_name = "mock-continuous-tool-model"
        self.call_count = 0

    def respond(self, messages, system_prompt):
        self.call_count += 1

        return ModelTurn(
            text="",
            tool_calls=[
                ToolCall(
                    name="get_order_status",
                    arguments={"order_id": "ORD-1042"},
                    call_id=f"call-{self.call_count}"
                )
            ]
        )


def test_maximum_tool_round_limit():

    model = ContinuousToolModel()

    agent = ShopEasyAgent(
        model=model,
        max_tool_rounds=2
    )

    response = agent.run("Check order ORD-1042")

    print("Model calls:", model.call_count)
    print("Tool calls:", len(response.tool_calls))
    print("Final answer:", response.answer)

    assert model.call_count == 3
    assert len(response.tool_calls) == 3

    assert response.answer == (
        "I couldn't complete that request within the allowed tool steps."
    )