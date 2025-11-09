from backend.agents.agent_registry import AgentRegistry
from backend.mcp.mcp_client_grpc import MCPClientGRPC
from backend.utils.db_connection import SessionLocal
from backend.api.models.models import QueryLog
from backend.services.stock_service import StockService
from backend.evaluation.metrics import performance_metrics
import json
import time

class OrchestratorAgent:
    def __init__(self):
        self.registry = AgentRegistry()
        self.mcp = MCPClientGRPC()
        self.db = SessionLocal()
        self.stock_service = StockService()

    def handle_query(self, query: str, user: str = "anonymous"):
        try:
            start_time = time.time()
            agent = self.registry.get_agent(query)
            

            external_data = {}
            try:
                if self._needs_external_data(query):
                    external_data = self.mcp.fetch_data(query)
            except Exception as e:
                print(f"[Orchestrator] MCP fetch failed: {e}")
                external_data = {}
            

            try:
                if hasattr(agent, 'handle') and len(agent.handle.__code__.co_varnames) > 2:
    
                    agent_response = agent.handle(query, external_data)
                else:
    
                    agent_response = agent.handle(query)
            except Exception as e:
                print(f"[Orchestrator] Agent handle failed: {e}")
                agent_response = {"response": f"Error processing query: {str(e)}", "agent": "ErrorHandler"}


            response = agent_response


            try:
                print(f"📝 Query logged: {query} -> {agent.__class__.__name__}")

                import requests
                import datetime
                log_entry = {
                    "id": f"log_{int(time.time() * 1000)}",
                    "query": query,
                    "agent": agent.__class__.__name__,
                    "response": str(response.get('response', 'No response'))[:100] + "...",
                    "timestamp": datetime.datetime.now().isoformat(),
                    "user": user
                }
                try:
                    requests.post("http://localhost:8000/admin/logs", json=log_entry, timeout=1)
                except:
                    pass
            except:
                print(f"📝 Query logged: {query} -> Unknown Agent")


            agent_name = response.get("agent", agent.__class__.__name__) if isinstance(response, dict) else agent.__class__.__name__
            response_text = response.get("response") if isinstance(response, dict) else response.get("response", "No response")
            

            try:
                print(f"✅ Final response: {agent_name} -> {response_text[:50]}...")
            except:
                print(f"✅ Final response generated")


            end_time = time.time()
            response_time = end_time - start_time
            success = "error" not in str(response_text).lower()
            has_mcp = bool(external_data)
            
            performance_metrics.record_query(query, agent_name, response_time, success, has_mcp)
            
            return {
                "query": query,
                "orchestrator": "OrchestratorAgent",
                "selected_agent": agent_name,
                "response": response_text,
                "external_data": external_data,
                "performance": {
                    "response_time_ms": round(response_time * 1000, 2),
                    "success": success
                }
            }
        
        except Exception as e:
            print(f"[Orchestrator] Critical error: {e}")
            return {
                "query": query,
                "orchestrator": "OrchestratorAgent",
                "selected_agent": "ErrorHandler",
                "response": "Sorry, I encountered an error processing your request. Please try again.",
                "external_data": {},
                "performance": {
                    "response_time_ms": 0,
                    "success": False
                }
            }
    
    def _needs_external_data(self, query: str) -> bool:

        keywords = ['stock', 'share', 'price', 'apple', 'tesla', 'microsoft', 'analyze', 'summary']
        return any(keyword in query.lower() for keyword in keywords)
    
    def _format_mcp_response(self, external_data: dict, query: str) -> dict:
        if "data" in external_data:
            stock_data = external_data["data"]
            response_text = self._format_stock_response(stock_data)
            return {"response": response_text, "agent": "MCPAgent"}
        return {"response": "No external data available", "agent": "MCPAgent"}
    
    def _format_stock_response(self, stock_data: dict) -> str:
        symbol = stock_data['symbol']
        name = stock_data['company_name']
        price = stock_data['current_price']
        change = stock_data['change']
        change_pct = stock_data['change_percent']
        volume = stock_data.get('volume', 0)
        
        direction = "📈" if change >= 0 else "📉"
        sign = "+" if change >= 0 else ""
        
        return f"""💰 {name} ({symbol})

🏷️ Current Price: ${price:,.2f}
{direction} Change: {sign}${change:.2f} ({sign}{change_pct:.2f}%)
📊 Volume: {volume:,}
⏰ Last Updated: {stock_data['last_updated']}

Real-time data via MCP from {stock_data.get('source', 'financial markets')}"""