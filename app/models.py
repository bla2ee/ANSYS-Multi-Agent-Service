from pydantic import BaseModel
from typing import List, Optional, Dict


class LogIngestRequest(BaseModel):
    case_id: str
    log_text: str
    metadata: Optional[Dict[str, str]] = None


class LogIngestResponse(BaseModel):
    case_id: str
    events: List[Dict[str, str]]
    stored: bool


class ClassifyRequest(BaseModel):
    log_text: str


class ClassifyResponse(BaseModel):
    failure_type: str
    confidence: float
    evidence: List[str]
    suggestions: List[str]


class RagQueryRequest(BaseModel):
    query: str
    top_k: int = 5


class RagQueryResponse(BaseModel):
    results: List[Dict[str, str]]
