from pydantic import BaseModel, Field


class IngestRequest(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    source: str = Field(min_length=1, max_length=500)
    text: str = Field(min_length=40, max_length=200_000)


class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=1_000)
    top_k: int = Field(default=4, ge=1, le=10)


class Citation(BaseModel):
    chunk_id: str
    title: str
    source: str
    excerpt: str


class AskResponse(BaseModel):
    answer: str
    abstained: bool
    mode: str
    citations: list[Citation]
    retrieval_score: float
