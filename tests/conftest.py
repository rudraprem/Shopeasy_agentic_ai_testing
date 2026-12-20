import os
from dotenv import load_dotenv
import pytest
from deepeval.models import AnthropicModel

load_dotenv()


@pytest.fixture(scope="session")
def deepeval_model():
    return AnthropicModel(
        model=os.getenv("ANTHROPIC_MODEL"),
        api_key=os.getenv("ANTHROPIC_API_KEY")
    )