"""Data models for FinGPT API."""

from datetime import datetime
from typing import Optional

class QueryLog:
    """Model for query logging."""
    
    def __init__(self, query: str, agent_type: str, response: str, timestamp: Optional[datetime] = None, user: Optional[str] = None, external_data: Optional[str] = None):
        self.query = query
        self.agent_type = agent_type
        self.response = response
        self.timestamp = timestamp or datetime.now()
        self.user = user
        self.external_data = external_data
        self.id = f"log_{int(datetime.now().timestamp() * 1000)}"
        
    def to_dict(self):
        return {
            "id": self.id,
            "query": self.query,
            "agent": self.agent_type,
            "response": self.response,
            "timestamp": self.timestamp.isoformat(),
            "user": self.user,
            "external_data": self.external_data
        }