from pydantic import BaseModel, Field
from typing import List, Dict, Any

class ChatQueryRequest(BaseModel):
    question: str = Field(..., description="The query string intended for the corporate vector matrix.", example="Who handles Project Aegis?")

class ChatQueryResponse(BaseModel):
    answer: str = Field(..., description="The final synthesized answer generated from verified context.")
    retrieved_contexts: List[str] = Field(..., description="Raw text data blocks surfaced from the vector database.")
    telemetry: Dict[str, Any] = Field(..., description="System analytics, performance data, and engine processing logs.")