import os

from langchain_chroma import Chroma
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings

from config import Settings

settings = Settings()

CHROMA_DB_PATH = os.path.join(os.getcwd(), "chroma_langchain_db")


embeddings = NVIDIAEmbeddings(
    model="nvidia/llama-3.2-nemoretriever-300m-embed-v2",
    api_key=settings.NVIDIA_API_KEY.get_secret_value(),
    truncate="NONE",
)

vector_store = Chroma(
    collection_name=settings.COLLECTION_NAME,
    embedding_function=embeddings,
    persist_directory=CHROMA_DB_PATH,
)
