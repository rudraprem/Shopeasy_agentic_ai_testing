import os
import pytest
from app.agent import ShopEasyAgent
from app.models import AnthropicModel
import anthropic
import threading
import time
from http.server import HTTPServer, BaseHTTPRequestHandler


def test_invalid_anthropic_api_key(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "")
    model = AnthropicModel(
        "",
        "claude-sonnet-4-6"
    )
    agent = ShopEasyAgent(model=model)
    with pytest.raises(anthropic.AuthenticationError) as exc_info:
        agent.run("What is the status of order ORD-1042?")
        print("actual exception:",type(exc_info.value).__name__)
        print("Error message:", str(exc_info.value))

def test_anthropic_network_failure():
    model = AnthropicModel(
        "",
        "claude-sonnet-4-6"
    )
    model.client.base_url = "http://127.0.0.1:1"
    agent = ShopEasyAgent(model=model)
    with pytest.raises(anthropic.APIConnectionError):
        agent.run("What is the status of order ORD-1042?")

def test_agent_handles_api_failure():
    model = AnthropicModel("", "claude-sonnet-4-6")

    model.client.base_url = "http://127.0.0.1:1"

    agent = ShopEasyAgent(model=model)

    with pytest.raises(anthropic.APIConnectionError):
        agent.run("What is the status of order ORD-1042?")

