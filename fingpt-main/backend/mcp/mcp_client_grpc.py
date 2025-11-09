
import grpc
import json
from backend.mcp.proto import mcp_pb2, mcp_pb2_grpc

class MCPClientGRPC:


    def __init__(self, address="localhost:50051"):
        self.channel = grpc.insecure_channel(address)
        self.stub = mcp_pb2_grpc.MCPServiceStub(self.channel)

    def fetch_data(self, query: str, metadata: dict = None):
        print(f"\n📡 MCP Server received query: '{query}'")
        print(f"🔄 Processing financial data request...")
        try:
            import yfinance as yf
            import datetime
            

            query_lower = query.lower()
            if 'apple' in query_lower or 'aapl' in query_lower:
                symbol = 'AAPL'
            elif 'tesla' in query_lower or 'tsla' in query_lower:
                symbol = 'TSLA'
            elif 'microsoft' in query_lower or 'msft' in query_lower:
                symbol = 'MSFT'
            elif 'google' in query_lower or 'googl' in query_lower:
                symbol = 'GOOGL'
            elif 'amazon' in query_lower or 'amzn' in query_lower:
                symbol = 'AMZN'
            elif 'union bank' in query_lower or 'unionbank' in query_lower:
                symbol = 'UB'  # Union Bank of India
            elif 'sbi' in query_lower or 'state bank' in query_lower:
                symbol = 'SBIN.NS'  # SBI on NSE
            elif 'hdfc' in query_lower:
                symbol = 'HDFCBANK.NS'
            elif 'icici' in query_lower:
                symbol = 'ICICIBANK.NS'
            elif 'axis' in query_lower:
                symbol = 'AXISBANK.NS'
            else:
                symbol = 'SBIN.NS'  # Default to SBI for banking queries
            

            print(f"📊 Connecting to financial data sources for {symbol}...")
            ticker = yf.Ticker(symbol)
            info = ticker.info
            hist = ticker.history(period="1d")
            
            if hist.empty:
                raise Exception("No data available")
            
            current_price = hist['Close'].iloc[-1]
            prev_close = info.get('previousClose', current_price)
            change = current_price - prev_close
            change_percent = (change / prev_close) * 100 if prev_close else 0
            
            stock_data = {
                "symbol": symbol,
                "company_name": info.get('longName', f"{symbol} Inc."),
                "current_price": round(float(current_price), 2),
                "change": round(float(change), 2),
                "change_percent": round(float(change_percent), 2),
                "volume": int(hist['Volume'].iloc[-1]) if not hist['Volume'].empty else 0,
                "last_updated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "source": "Yahoo Finance"
            }
            
            print(f"✅ Financial data retrieved for {symbol}: ${stock_data['current_price']}")
            print(f"📤 Sending data back to orchestrator...\n")
            return {
                "source": "Yahoo Finance via yfinance",
                "data": stock_data
            }
            
        except Exception as e:

            print(f"yfinance error: {e}, using fallback data for {symbol if 'symbol' in locals() else 'unknown'}")
            import random
            import datetime
            

            if 'symbol' not in locals():
                symbol = 'UNKNOWN'
                company_name = "Unknown Company"
                base_price = 100.0
            elif symbol == 'SBIN.NS':
                company_name = "State Bank of India"
                base_price = 600.0
            elif symbol == 'HDFCBANK.NS':
                company_name = "HDFC Bank Ltd"
                base_price = 1500.0
            elif symbol == 'ICICIBANK.NS':
                company_name = "ICICI Bank Ltd"
                base_price = 900.0
            elif symbol == 'AXISBANK.NS':
                company_name = "Axis Bank Ltd"
                base_price = 1000.0
            elif symbol == 'UB':
                company_name = "Union Bank of India"
                base_price = 80.0
            elif symbol == 'TSLA':
                company_name = "Tesla Inc."
                base_price = 250.0
            elif symbol == 'AAPL':
                company_name = "Apple Inc."
                base_price = 175.0
            else:
                company_name = f"{symbol} Inc."
                base_price = 100.0
            
            fallback_data = {
                "symbol": symbol,
                "company_name": company_name,
                "current_price": round(base_price + random.uniform(-10, 10), 2),
                "change": round(random.uniform(-5, 5), 2),
                "change_percent": round(random.uniform(-3, 3), 2),
                "volume": random.randint(10000000, 100000000),
                "last_updated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "source": f"Fallback Data for {symbol}"
            }
            
            return {
                "source": "Fallback Data",
                "data": fallback_data
            }
