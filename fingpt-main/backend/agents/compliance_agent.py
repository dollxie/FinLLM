from .agent_base import BaseAgent
from backend.fin_gpt.model_core import FinGPT


class ComplianceAgent(BaseAgent):
    def __init__(self):
        self.model = FinGPT()

    def can_handle(self, query: str) -> bool:
        compliance_keywords = ["compliance", "regulation", "sec", "finra", "legal", "audit", "risk management"]
        return any(keyword in query.lower() for keyword in compliance_keywords)

    def handle(self, query: str) -> dict:
        response = f"Compliance Analysis: {self.model.generate(query, task_type='compliance')}"
        return {"agent": "ComplianceAgent", "response": response}
