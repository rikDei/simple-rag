from langchain_core.documents.base import Document
from langchain.tools import tool, ToolRuntime

from app.agent.embeddings.nvidia_embeddings import embeddings, vector_store
from app.models.tools_models import MonopolySearch


@tool(parse_docstring=True, error_on_invalid_docstring=True, infer_schema=True)
def tool_document_search(query: MonopolySearch, runtime: ToolRuntime) -> list[Document]:
    """This tool allows to search the monopoly manual fot all sort of information.

    Args:
        query (MonopolySearch): Tools parameters.

    Returns:
        list[Document]: List of documents.
    """
    writer = runtime.stream_writer
    writer("Sto cercando nel manuale...")

    embed_query = embeddings.embed_query(text=query.user_query)

    documents = vector_store.similarity_search_by_vector(embedding=embed_query)

    return documents
