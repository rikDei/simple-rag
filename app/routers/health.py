from fastapi import APIRouter, status

health_router = APIRouter(tags=["Health"], prefix="/health")


@health_router.get("/", status_code=status.HTTP_200_OK)
async def health():
    return {"message": "Ok"}
