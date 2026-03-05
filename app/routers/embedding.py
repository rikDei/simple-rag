from fastapi import APIRouter, status

from app.services.embedding_service import embedding_service

embeddings_router = APIRouter(tags=["Embeddings"], prefix="/embeddings")


@embeddings_router.post("/", status_code=status.HTTP_201_CREATED)
async def load_monopoly_manual(service: embedding_service):
    return service.load_monopoly_manual()
