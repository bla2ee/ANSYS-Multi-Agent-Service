from fastapi import FastAPI
from app.models import (
    LogIngestRequest,
    LogIngestResponse,
    ClassifyRequest,
    ClassifyResponse,
    RagQueryRequest,
    RagQueryResponse,
)
from app.services.log_parser import parse_ansys_log
from app.services.failure_classifier import classify_from_events
from app.services.knowledge_base import init_db, add_document
from app.services.rag import rag_query

app = FastAPI(title="ANSYS Multi-Agent Service", version="1.0.0")


@app.on_event("startup")
def startup():
    init_db()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ingest/log", response_model=LogIngestResponse)
def ingest_log(req: LogIngestRequest):
    events = parse_ansys_log(req.log_text)
    add_document(req.case_id, req.log_text, req.metadata)
    return LogIngestResponse(case_id=req.case_id, events=events, stored=True)


@app.post("/classify", response_model=ClassifyResponse)
def classify(req: ClassifyRequest):
    events = parse_ansys_log(req.log_text)
    failure_type, confidence, evidence, suggestions = classify_from_events(events)
    return ClassifyResponse(
        failure_type=failure_type,
        confidence=confidence,
        evidence=evidence,
        suggestions=suggestions,
    )


@app.post("/rag/query", response_model=RagQueryResponse)
def query(req: RagQueryRequest):
    results = rag_query(req.query, req.top_k)
    return RagQueryResponse(results=results)
