
from .qa_agent import QAAgent
from .sentiment_agent import SentimentAgent
from .summarizer_agent import SummarizerAgent
from .compliance_agent import ComplianceAgent
from .stock_agent import StockAgent

class AgentRegistry:


    def __init__(self):
        self.agents = [
            SentimentAgent(),    # Check sentiment first
            SummarizerAgent(),   # Then summary/analysis
            StockAgent(),        # Then stock queries
            ComplianceAgent(),
            QAAgent(),          # QA as fallback
        ]

    def get_agent(self, query: str):
        """Return the first agent that can handle the query."""
        query_lower = query.lower()
        

        if any(word in query_lower for word in ["sentiment", "bullish", "bearish", "mood", "optimistic", "pessimistic"]):
            return SentimentAgent()
        elif any(word in query_lower for word in ["analyze", "summary", "summarize", "report", "quarterly", "earnings"]):
            return SummarizerAgent()
        elif any(word in query_lower for word in ["stock", "share", "price", "apple", "tesla", "microsoft", "trading"]):
            return StockAgent()
        elif any(word in query_lower for word in ["what", "how", "why", "explain", "investment", "portfolio", "risk"]):
            return QAAgent()
        else:
            return QAAgent()