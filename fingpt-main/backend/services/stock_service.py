import requests
import yfinance as yf
from datetime import datetime

class StockService:
    def get_stock_price(self, symbol: str) -> dict:
        try:
            symbol = symbol.upper().strip()
            stock = yf.Ticker(symbol)
            info = stock.info
            hist = stock.history(period="1d")
            
            if hist.empty:
                return {"error": f"No data found for {symbol}"}
            
            current_price = hist['Close'].iloc[-1]
            prev_close = info.get('previousClose', current_price)
            change = current_price - prev_close
            change_percent = (change / prev_close) * 100 if prev_close else 0
            
            return {
                "symbol": symbol,
                "company_name": info.get('longName', symbol),
                "current_price": round(current_price, 2),
                "change": round(change, 2),
                "change_percent": round(change_percent, 2),
                "volume": info.get('volume', 0),
                "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        except Exception as e:
            return {"error": f"Failed to fetch {symbol}: {str(e)}"}
    
    def search_stock(self, query: str) -> dict:
        stock_map = {
            "tesla": "TSLA", "apple": "AAPL", "microsoft": "MSFT",
            "google": "GOOGL", "amazon": "AMZN", "meta": "META"
        }
        
        query_lower = query.lower()
        for company, symbol in stock_map.items():
            if company in query_lower or symbol.lower() in query_lower:
                return self.get_stock_price(symbol)
        
        # Try direct symbol lookup
        return self.get_stock_price(query)