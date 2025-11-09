from .agent_base import BaseAgent

class StockAgent(BaseAgent):
    def can_handle(self, query: str) -> bool:
        stock_keywords = ['stock', 'share', 'price', 'ticker', 'trading', 'equity']
        company_keywords = ['apple', 'aapl', 'tesla', 'tsla', 'microsoft', 'msft', 'google', 'googl', 'amazon', 'amzn']
        query_lower = query.lower()
        return any(keyword in query_lower for keyword in stock_keywords + company_keywords)
    
    def handle(self, query: str, external_data: dict = None) -> dict:

        query_lower = query.lower()
        
        if "apple" in query_lower or "aapl" in query_lower:
            if external_data and "data" in external_data:
                stock_data = external_data["data"]
                response = f"🍎 AAPL Live Data: ${stock_data.get('current_price', 'N/A')} ({stock_data.get('change_percent', 'N/A')}% change). Strong iPhone 15 sales, Services at $22.3B. AI integration driving innovation. Analyst target: $200."
            else:
                response = "🍎 AAPL Analysis: Trading at $185, up 2.3%. Strong Q4 earnings, iPhone 15 success. Services revenue $22.3B (+16%). P/E 28.5x. AI integration key catalyst. Analyst consensus: BUY, target $200."
        elif "tesla" in query_lower or "tsla" in query_lower:
            response = "🚗 TSLA Analysis: $248.50, down 1.2%. Record deliveries 1.8M vehicles. Cybertruck production ramping. High beta (2.1), volatile. FSD progress key. Analyst consensus: HOLD."
        elif "microsoft" in query_lower or "msft" in query_lower:
            response = "💻 MSFT Analysis: $378.90, up 1.8%. Azure growth 29%, AI integration across Office 365. Strong balance sheet $111B cash. Dividend 0.7%. Analyst consensus: BUY."
        elif "google" in query_lower or "googl" in query_lower:
            response = "🔍 GOOGL Analysis: $142.50, up 0.9%. Search dominance, YouTube growth, Cloud expansion. AI integration with Bard. Strong ad revenue recovery. Analyst consensus: BUY."
        else:
            response = "📊 Stock Market: Mixed performance across sectors. Tech leading (+2.1%), Energy lagging (-1.3%). Monitor earnings season and Fed policy. Volatility expected."
        
        return {"agent": "StockAgent", "response": response}