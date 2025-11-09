from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.orchestrator.orchestrator_agent import OrchestratorAgent
from backend.api.routes import admin_routes, auth_routes, metrics_routes

app = FastAPI(title="FinGPT Backend - Phase 8")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(admin_routes.router)
app.include_router(auth_routes.router)
app.include_router(metrics_routes.router)

orchestrator = OrchestratorAgent()

@app.get("/query")
def process_query(text: str):
    return orchestrator.handle_query(text)
# Metrics tracking (simplified without prometheus)
request_count = 0

@app.middleware("http")
async def count_requests(request, call_next):
    global request_count
    response = await call_next(request)
    request_count += 1
    return response

@app.get("/metrics")
def metrics():
    """Simple metrics endpoint."""
    return {"total_requests": request_count}
