from datetime import datetime
from typing import List

from pydantic import BaseModel, Field


class SourceChunk(BaseModel):
    doc_id: str
    filename: str
    chunk_id: str
    text: str
    score: float


class AskRequest(BaseModel):
    question: str = Field(min_length=3)
    top_k: int = Field(default=4, ge=1, le=10)


class AskResponse(BaseModel):
    answer: str
    sources: List[SourceChunk]
    generated_at: datetime


class DocumentResponse(BaseModel):
    doc_id: str
    filename: str
    chunks_indexed: int


class HealthResponse(BaseModel):
    status: str
    model: str
    embedding_model: str
