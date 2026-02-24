from __future__ import annotations

import json
import uuid
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Tuple

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from transformers import pipeline

from app.core.config import settings
from app.models.schemas import SourceChunk
from app.utils.text_utils import chunk_text


@dataclass
class ChunkRecord:
    doc_id: str
    filename: str
    chunk_id: str
    text: str


class RAGEngine:
    def __init__(self) -> None:
        self.records: List[ChunkRecord] = []
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = None
        self.generator = None
        self._load_index()

    def _index_path(self) -> Path:
        return settings.index_dir / "chunks.json"

    def _load_index(self) -> None:
        idx_path = self._index_path()
        if idx_path.exists():
            raw = json.loads(idx_path.read_text(encoding="utf-8"))
            self.records = [ChunkRecord(**r) for r in raw]
            self._rebuild_matrix()

    def _persist_index(self) -> None:
        payload = [asdict(r) for r in self.records]
        self._index_path().write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def _rebuild_matrix(self) -> None:
        if not self.records:
            self.matrix = None
            return
        corpus = [record.text for record in self.records]
        self.matrix = self.vectorizer.fit_transform(corpus)

    def _get_generator(self):
        if self.generator is not None:
            return self.generator
        try:
            self.generator = pipeline(
                "text2text-generation",
                model=settings.llm_model_name,
                max_new_tokens=220,
            )
        except Exception:
            self.generator = False
        return self.generator

    def add_document(self, filename: str, text: str) -> Tuple[str, int]:
        doc_id = str(uuid.uuid4())
        chunks = chunk_text(text, settings.max_chunk_chars, settings.chunk_overlap)
        for i, chunk in enumerate(chunks):
            self.records.append(
                ChunkRecord(
                    doc_id=doc_id,
                    filename=filename,
                    chunk_id=f"{doc_id}-{i}",
                    text=chunk,
                )
            )
        self._rebuild_matrix()
        self._persist_index()
        return doc_id, len(chunks)

    def retrieve(self, question: str, top_k: int = 4) -> List[SourceChunk]:
        if not self.records or self.matrix is None:
            return []
        query_vec = self.vectorizer.transform([question])
        scores = cosine_similarity(query_vec, self.matrix).flatten()
        best_idx = np.argsort(scores)[::-1][:top_k]
        result: List[SourceChunk] = []
        for idx in best_idx:
            record = self.records[idx]
            result.append(
                SourceChunk(
                    doc_id=record.doc_id,
                    filename=record.filename,
                    chunk_id=record.chunk_id,
                    text=record.text,
                    score=float(scores[idx]),
                )
            )
        return result

    def answer(self, question: str, top_k: int = 4) -> Tuple[str, List[SourceChunk]]:
        sources = self.retrieve(question, top_k=top_k)
        if not sources:
            return "No indexed data yet. Upload client documents first.", []

        context = "\n\n".join([f"[{i+1}] {s.text}" for i, s in enumerate(sources)])
        prompt = (
            "You are a careful financial advisor assistant. Use only the provided context. "
            "If answer is unknown, say that clearly.\n"
            f"Question: {question}\n\n"
            f"Context:\n{context}\n\n"
            "Provide: concise answer, risk notes, and next steps."
        )

        generator = self._get_generator()
        if generator:
            generated = generator(prompt)[0]["generated_text"].strip()
        else:
            generated = (
                "Model unavailable, fallback summary from retrieved context:\n"
                + "\n".join([f"- {s.text[:220]}" for s in sources])
            )
        return generated, sources

    def generate_report(self, client_name: str = "Client") -> str:
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        if not self.records:
            return f"{client_name} report ({timestamp}): No documents indexed yet."
        recent = self.records[-6:]
        bullet_points = "\n".join([f"- {r.text[:180]}" for r in recent])
        return (
            f"{client_name} Portfolio Brief - {timestamp}\n"
            "Summary:\n"
            f"{bullet_points}\n"
            "\nRisk Notes:\n- Validate concentration exposure and liquidity constraints.\n"
            "- Confirm suitability for client risk profile before recommendations."
        )


rag_engine = RAGEngine()
