import asyncio
import requests
import time
from typing import List, Dict

class FinGPTTestSuite:
    def __init__(self, base_url: str = "http://127.0.0.1:8000"):
        self.base_url = base_url
        self.test_queries = [
            {"query": "What is Tesla stock price?", "expected_agent": "StockAgent"},
            {"query": "Apple share price today", "expected_agent": "StockAgent"},
            {"query": "Market sentiment for tech stocks", "expected_agent": "SentimentAgent"},
            {"query": "Summarize Apple quarterly report", "expected_agent": "SummarizerAgent"},
            {"query": "What are SEC compliance requirements?", "expected_agent": "ComplianceAgent"},
            {"query": "How does portfolio diversification work?", "expected_agent": "QAAgent"}
        ]
    
    def run_tests(self) -> Dict:
        results = {
            "total_tests": len(self.test_queries),
            "passed": 0,
            "failed": 0,
            "agent_accuracy": {},
            "response_times": [],
            "details": []
        }
        
        for test in self.test_queries:
            result = self._test_query(test["query"], test["expected_agent"])
            results["details"].append(result)
            results["response_times"].append(result["response_time"])
            
            if result["success"]:
                results["passed"] += 1
            else:
                results["failed"] += 1
            
            # Track agent accuracy
            expected = test["expected_agent"]
            actual = result["actual_agent"]
            if expected not in results["agent_accuracy"]:
                results["agent_accuracy"][expected] = {"correct": 0, "total": 0}
            
            results["agent_accuracy"][expected]["total"] += 1
            if expected == actual:
                results["agent_accuracy"][expected]["correct"] += 1
        
        # Calculate summary stats
        results["success_rate"] = (results["passed"] / results["total_tests"]) * 100
        results["avg_response_time"] = sum(results["response_times"]) / len(results["response_times"])
        
        return results
    
    def _test_query(self, query: str, expected_agent: str) -> Dict:
        start_time = time.time()
        
        try:
            response = requests.get(f"{self.base_url}/query", params={"text": query}, timeout=10)
            end_time = time.time()
            
            if response.status_code == 200:
                data = response.json()
                actual_agent = data.get("selected_agent", "Unknown")
                has_response = bool(data.get("response"))
                
                return {
                    "query": query,
                    "expected_agent": expected_agent,
                    "actual_agent": actual_agent,
                    "response_time": end_time - start_time,
                    "success": actual_agent == expected_agent and has_response,
                    "has_response": has_response,
                    "response_preview": data.get("response", "")[:100] + "..."
                }
            else:
                return {
                    "query": query,
                    "expected_agent": expected_agent,
                    "actual_agent": "Error",
                    "response_time": time.time() - start_time,
                    "success": False,
                    "error": f"HTTP {response.status_code}"
                }
                
        except Exception as e:
            return {
                "query": query,
                "expected_agent": expected_agent,
                "actual_agent": "Error",
                "response_time": time.time() - start_time,
                "success": False,
                "error": str(e)
            }

if __name__ == "__main__":
    suite = FinGPTTestSuite()
    results = suite.run_tests()
    
    print("=== FinGPT Test Results ===")
    print(f"Success Rate: {results['success_rate']:.1f}%")
    print(f"Avg Response Time: {results['avg_response_time']:.2f}s")
    print(f"Tests Passed: {results['passed']}/{results['total_tests']}")
    
    print("\nAgent Accuracy:")
    for agent, stats in results["agent_accuracy"].items():
        accuracy = (stats["correct"] / stats["total"]) * 100
        print(f"  {agent}: {accuracy:.1f}% ({stats['correct']}/{stats['total']})")