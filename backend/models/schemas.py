"""Pydantic request and response schemas for tone conversion."""

from typing import Literal

from pydantic import BaseModel, Field, field_validator

TargetAudience = Literal["boss", "colleague", "client", "team"]


class ConvertRequest(BaseModel):
    """Request payload for business tone conversion."""

    text: str = Field(..., min_length=1, description="변환할 원문 텍스트")
    target_audience: TargetAudience = Field(
        ..., description="수신 대상 (boss / colleague / client / team)"
    )

    @field_validator("text")
    @classmethod
    def validate_non_empty_text(cls, value: str) -> str:
        """Reject whitespace-only input."""
        stripped = value.strip()
        if not stripped:
            raise ValueError("text 필드는 비어 있을 수 없습니다.")
        return stripped


class ConvertResponse(BaseModel):
    """Response payload containing converted and original texts."""

    converted_text: str
    target_audience: TargetAudience
    original_text: str
