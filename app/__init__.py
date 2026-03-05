from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse

from app.routers.agent import agent_router
from app.routers.embedding import embeddings_router
from app.routers.health import health_router

origins = ["http://localhost", "http://localhost:8080", "http://localhost:3000"]

app = FastAPI(
    root_path="/api/v1",
)


@app.get("/")
def home_to_docs():
    return RedirectResponse("/docs", status_code=status.HTTP_307_TEMPORARY_REDIRECT)


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(agent_router)
app.include_router(embeddings_router)
app.include_router(health_router)
