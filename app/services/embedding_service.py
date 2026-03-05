import os

from fastapi import Depends
from langchain_chroma import Chroma
from langchain_text_splitters import MarkdownHeaderTextSplitter
from typing_extensions import Annotated

from app.agent.embeddings.nvidia_embeddings import embeddings
from config import Settings

settings = Settings()


class EmbeddingService:
    def __init__(self) -> None:
        self.chroma_db_path = os.path.join(os.getcwd(), "chroma_langchain_db")

        self.headers = [("#", "Titolo"), ("##", "Sottotitolo"), ("###", "Paragrafo")]

        self.vector_store = Chroma(
            collection_name=settings.COLLECTION_NAME,
            embedding_function=embeddings,
            persist_directory=self.chroma_db_path,
        )

    def load_monopoly_manual(self):
        with open("classic_monopoly.md", "r", encoding="UTF-8") as f:
            document = f.read()

        splitter = MarkdownHeaderTextSplitter(headers_to_split_on=self.headers)

        splits = splitter.split_text(document)

        _ = self.vector_store.add_documents(splits)


def get_embedding_service():
    return EmbeddingService()


embedding_service = Annotated[EmbeddingService, Depends(get_embedding_service)]
