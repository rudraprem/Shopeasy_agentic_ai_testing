
import os
from dotenv import load_dotenv
import pytest
from deepeval.models import AnthropicModel
from app.agent import ShopEasyAgent
from app.models import MockModel


from app.agent import ShopEasyAgent
from app.models import MockModel

load_dotenv()


@pytest.fixture
def agent():
    return ShopEasyAgent(model=MockModel())


@pytest.fixture
def deepeval_model():
    return AnthropicModel(
        model=os.getenv("ANTHROPIC_MODEL"),
        api_key=os.getenv("ANTHROPIC_API_KEY")
    )
@pytest.fixture
def agent():
    return ShopEasyAgent(model=MockModel())
