# backend/agents/agent_base.py
from abc import ABC, abstractmethod

class BaseAgent(ABC):
    """Base interface for all FinGPT agents."""

    @abstractmethod
    def can_handle(self, query: str) -> bool:
        """Return True if this agent can handle the query."""
        pass

    @abstractmethod
    def handle(self, query: str) -> dict:
        """Process the query and return a response dict."""
        pass
