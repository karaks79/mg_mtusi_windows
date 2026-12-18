from pydantic import BaseModel

class QueryAnalysis(BaseModel):
    metrics: list[str] | None
    dimensions: list[str] | None
    filters: dict[str, list[str | int | float]] | None