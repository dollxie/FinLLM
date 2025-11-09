import time
from datetime import datetime
from typing import Dict

class PerformanceMetrics:
    def __init__(self):
        self.metrics = {
            "response_times": [],
            "agent_usage": {},
            "success_rate": {"total": 0, "success": 0},
            "mcp_performance": {"calls": 0, "failures": 0},
            "stock_queries": {"total": 0, "successful": 0}
        }
    
    def record_query(self, query: str, agent: str, response_time: float, success: bool, has_mcp: bool = False):
        self.metrics["response_times"].append(response_time)
        
        if agent not in self.metrics["agent_usage"]:
            self.metrics["agent_usage"][agent] = 0
        self.metrics["agent_usage"][agent] += 1
        
        self.metrics["success_rate"]["total"] += 1
        if success:
            self.metrics["success_rate"]["success"] += 1
        
        if has_mcp:
            self.metrics["mcp_performance"]["calls"] += 1
            if not success:
                self.metrics["mcp_performance"]["failures"] += 1
        
        if any(word in query.lower() for word in ["stock", "price", "tesla", "apple"]):
            self.metrics["stock_queries"]["total"] += 1
            if success:
                self.metrics["stock_queries"]["successful"] += 1
    
    def get_summary(self) -> Dict:
        if not self.metrics["response_times"]:
            return {"status": "No data collected yet"}
        
        avg_time = sum(self.metrics["response_times"]) / len(self.metrics["response_times"])
        success_rate = (self.metrics["success_rate"]["success"] / self.metrics["success_rate"]["total"]) * 100
        
        return {
            "avg_response_time_ms": round(avg_time * 1000, 2),
            "success_rate_percent": round(success_rate, 2),
            "total_queries": self.metrics["success_rate"]["total"],
            "agent_distribution": self.metrics["agent_usage"],
            "mcp_calls": self.metrics["mcp_performance"]["calls"],
            "stock_accuracy": round((self.metrics["stock_queries"]["successful"] / max(1, self.metrics["stock_queries"]["total"])) * 100, 2)
        }

performance_metrics = PerformanceMetrics()