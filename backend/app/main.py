from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.chat import router as chat_router
from app.config.setting import settings
from app.services.vector_services import vector_service

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Layered Enterprise RAG Architecture Engine linking FastAPI routing paths to Vector Spaces."
)

# Cross-Origin Security Layout
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Tighten down to exact production ports for deployment environments
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Connect controller routers
app.include_router(chat_router)

@app.on_event("startup")
def application_startup_sequence():
    """Triggers underlying validation and automatically seeds data dependencies."""
    vector_service.seed_knowledge_base()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
