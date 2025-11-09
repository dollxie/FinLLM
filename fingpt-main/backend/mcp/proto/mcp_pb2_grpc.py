"""Generated gRPC code for MCP."""

# Mock gRPC stub
class MCPServiceStub:
    def __init__(self, channel):
        self.channel = channel
    
    def ProcessQuery(self, request):
        from .mcp_pb2 import MCPResponse
        response = MCPResponse()
        response.result = f"Processed: {request.query}"
        return response

# Mock gRPC servicer
class MCPServiceServicer:
    def ProcessQuery(self, request, context):
        from .mcp_pb2 import MCPResponse
        response = MCPResponse()
        response.result = f"Processed: {request.query}"
        return response

# Mock gRPC server function
def add_MCPServiceServicer_to_server(servicer, server):
    """Mock function to add servicer to server."""
    pass