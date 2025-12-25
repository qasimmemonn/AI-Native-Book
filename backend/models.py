from pydantic import BaseModel
from typing import List

class ChatRequest(BaseModel):
    """
    Request model for the /chat endpoint.
    """
    query: str

class Source(BaseModel):
    """
    Model for a single source document used in the RAG response.
    """
    url: str
    title: str

class ChatResponse(BaseModel):
    """
    Response model for the /chat endpoint.
    """
    answer: str
    sources: List[Source]