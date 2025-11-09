from .agent_base import BaseAgent

class QAAgent(BaseAgent):
    def __init__(self):
        pass

    def can_handle(self, query: str) -> bool:

        qa_keywords = ["what", "who", "how", "when", "why", "define", "explain", "tell me"]
        financial_keywords = ["investment", "portfolio", "risk", "financial planning"]
        query_lower = query.lower()
        return any(k in query_lower for k in qa_keywords + financial_keywords)

    def handle(self, query: str, external_data: dict = None) -> dict:

        query_lower = query.lower()
        
        if "investment" in query_lower:
            response = "💡 Investment Strategy: Diversify across asset classes - 60% stocks, 30% bonds, 10% alternatives. Start with low-cost index funds, use dollar-cost averaging, and invest for the long term. Consider your risk tolerance and time horizon."
        elif "portfolio" in query_lower:
            response = "📊 Portfolio Management: Build a balanced portfolio with domestic stocks (40%), international stocks (20%), bonds (30%), and REITs (10%). Rebalance quarterly and maintain an emergency fund."
        elif "risk" in query_lower:
            response = "⚠️ Risk Management: Understand market risk, credit risk, and inflation risk. Diversification reduces risk. Younger investors can take more risk for higher returns. Never invest more than you can afford to lose."
        elif "financial planning" in query_lower:
            response = "📋 Financial Planning: Follow the 50/30/20 rule - 50% needs, 30% wants, 20% savings. Build emergency fund, pay off debt, maximize 401(k) match, then invest in diversified portfolio."
        else:
            response = "💡 Financial Guidance: I can help with investment strategies, portfolio management, risk assessment, and financial planning. What specific area would you like to explore?"
        
        return {"agent": "QAAgent", "response": response}