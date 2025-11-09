# backend/mcp/mcp_server_grpc.py
import grpc
from concurrent import futures
import json
import time
import yfinance as yf
from datetime import datetime

from backend.mcp.proto import mcp_pb2, mcp_pb2_grpc

class MCPServiceServicer(mcp_pb2_grpc.MCPServiceServicer):
    """Implements the MCP service for external data."""

    def Fetch(self, request, context):
        query = request.query.lower()
        print(f"[MCP] Received query: {query}")

        # Stock data queries
        if any(keyword in query for keyword in ['stock', 'share', 'price', 'tesla', 'tsla', 'apple', 'aapl']):
            return self._fetch_stock_data(query)
        elif "news" in query:
            data = {"headline": "Markets rise on positive CPI data.", "source": "financial_news"}
            return mcp_pb2.MCPResponse(source="news_api", data_json=json.dumps(data), error="")
        else:
            return mcp_pb2.MCPResponse(source="general", data_json=json.dumps({"text": "No relevant data"}), error="")
    
    def _fetch_stock_data(self, query):
        try:
            # Extract symbol from query
            symbol = self._extract_symbol(query)
            if not symbol:
                return mcp_pb2.MCPResponse(source="", data_json="", error="Could not identify stock symbol")
            
            # Fetch real data
            stock = yf.Ticker(symbol)
            info = stock.info
            hist = stock.history(period="1d")
            
            if hist.empty:
                return mcp_pb2.MCPResponse(source="", data_json="", error=f"No data for {symbol}")
            
            current_price = hist['Close'].iloc[-1]
            prev_close = info.get('previousClose', current_price)
            change = current_price - prev_close
            change_percent = (change / prev_close) * 100 if prev_close else 0
            
            data = {
                "symbol": symbol,
                "company_name": info.get('longName', symbol),
                "current_price": round(current_price, 2),
                "change": round(change, 2),
                "change_percent": round(change_percent, 2),
                "volume": info.get('volume', 0),
                "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            return mcp_pb2.MCPResponse(source="yfinance", data_json=json.dumps(data), error="")
            
        except Exception as e:
            return mcp_pb2.MCPResponse(source="", data_json="", error=str(e))
    
    def _extract_symbol(self, query):
        stock_map = {
            "tesla": "TSLA", "apple": "AAPL", "microsoft": "MSFT",
            "google": "GOOGL", "amazon": "AMZN", "meta": "META"
        }
        
        for company, symbol in stock_map.items():
            if company in query or symbol.lower() in query:
                return symbol
        return None

def serve(port=50051):
    """Start the MCP gRPC server."""
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=5))
    mcp_pb2_grpc.add_MCPServiceServicer_to_server(MCPServiceServicer(), server)
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"[MCP] Server started on port {port}")
    try:
        while True:
            time.sleep(3600)
    except KeyboardInterrupt:
        print("[MCP] Server shutting down...")
        server.stop(0)

if __name__ == "__main__":
    serve()
