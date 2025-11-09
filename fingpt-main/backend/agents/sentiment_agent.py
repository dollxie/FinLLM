from .agent_base import BaseAgent

class SentimentAgent(BaseAgent):
    def __init__(self):
        pass

    def can_handle(self, query: str) -> bool:
        sentiment_keywords = ["sentiment", "mood", "bullish", "bearish", "optimistic", "pessimistic", "market feeling"]
        return any(keyword in query.lower() for keyword in sentiment_keywords)

    def handle(self, query: str, external_data: dict = None) -> dict:

        query_lower = query.lower()
        
        if "market sentiment" in query_lower:
            response = "📈 Market Sentiment: Currently CAUTIOUSLY OPTIMISTIC (7/10). Fear & Greed Index at 65 (Greed). Tech sector momentum strong (+12% QTD). VIX at 18.5 suggests moderate volatility. Institutional investors increasing equity allocation to 68%."
        elif "bullish" in query_lower:
            response = "🐂 Bullish Sentiment: Strong earnings growth (+15% YoY), GDP at 3.2%, low unemployment (3.5%). Fed signaling rate cuts. Consumer confidence at 110. Tech innovation driving growth. Recommend overweight equities."
        elif "bearish" in query_lower:
            response = "🐻 Bearish Sentiment: Inflation concerns (4.2% CPI), geopolitical tensions, high valuations (P/E 22x vs 16x historical). Rising rates impact growth stocks. Recommend defensive positioning, increase cash."
        elif "crypto" in query_lower:
            response = "₿ Crypto Sentiment: Mixed signals. Bitcoin at $42K, institutional adoption growing. Regulatory clarity improving. DeFi innovation continues. Sentiment Score: 6.5/10 (Neutral-Positive)."
        else:
            response = "📊 Market Sentiment: Overall market showing cautious optimism with selective sector rotation. Investors balancing growth opportunities with risk management. Volatility expected to remain elevated."
        
        return {"agent": "SentimentAgent", "response": response}