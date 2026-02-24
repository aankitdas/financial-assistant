from datetime import datetime, timezone

from fastapi import APIRouter, File, UploadFile

from app.core.config import settings
from app.models.schemas import AskRequest, AskResponse, DocumentResponse, HealthResponse
from app.rag.engine import rag_engine
from app.services.audit import audit_logger

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(
        status="ok",
        model=settings.llm_model_name,
        embedding_model="tfidf-local",
    )


@router.post("/upload", response_model=DocumentResponse)
async def upload_document(file: UploadFile = File(...)) -> DocumentResponse:
    raw = await file.read()
    text = raw.decode("utf-8", errors="ignore")

    upload_path = settings.upload_dir / file.filename
    upload_path.write_bytes(raw)

    doc_id, chunks = rag_engine.add_document(filename=file.filename, text=text)
    audit_logger.log("document_upload", {"doc_id": doc_id, "filename": file.filename, "chunks": chunks})
    return DocumentResponse(doc_id=doc_id, filename=file.filename, chunks_indexed=chunks)


@router.post("/ask", response_model=AskResponse)
def ask_question(request: AskRequest) -> AskResponse:
    answer, sources = rag_engine.answer(question=request.question, top_k=request.top_k)
    audit_logger.log("advisor_query", {"question": request.question, "answer_preview": answer[:250], "source_count": len(sources)})
    return AskResponse(answer=answer, sources=sources, generated_at=datetime.now(timezone.utc))


@router.get("/report")
def generate_report(client_name: str = "Client"):
    report = rag_engine.generate_report(client_name=client_name)
    audit_logger.log("report_generation", {"client_name": client_name, "report_preview": report[:250]})
    return {"report": report}
