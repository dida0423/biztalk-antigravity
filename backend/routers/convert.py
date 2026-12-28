"""API router for /api/convert."""

import logging

from fastapi import APIRouter, HTTPException

from models.schemas import ConvertRequest, ConvertResponse
from services.tone_converter import convert_tone

logger = logging.getLogger(__name__)
router = APIRouter(tags=["convert"])


@router.post("/convert", response_model=ConvertResponse)
def convert_endpoint(request: ConvertRequest) -> ConvertResponse:
    """Convert input text into the requested business tone."""
    try:
        converted = convert_tone(request.text, request.target_audience)
    except Exception as exc:
        logger.exception("Tone conversion failed")
        raise HTTPException(
            status_code=500,
            detail="LLM API 호출 중 오류가 발생했습니다.",
        ) from exc

    return ConvertResponse(
        converted_text=converted,
        target_audience=request.target_audience,
        original_text=request.text,
    )
