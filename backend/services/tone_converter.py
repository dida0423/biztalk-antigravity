"""Tone conversion service powered by LangChain and Upstage solar-pro4."""

import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_upstage import ChatUpstage

from prompts.templates import PROMPTS

# Load .env from project root without overriding existing environment variables
_ROOT_ENV = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=_ROOT_ENV)


def convert_tone(text: str, target_audience: str) -> str:
    """Convert raw text into a business message for the given target audience."""
    if not os.getenv("UPSTAGE_API_KEY"):
        raise RuntimeError("UPSTAGE_API_KEY 환경 변수가 설정되지 않았습니다.")

    system_prompt = PROMPTS.get(target_audience)
    if not system_prompt:
        raise ValueError(f"지원하지 않는 수신 대상입니다: {target_audience}")

    llm = ChatUpstage(model="solar-pro4")
    response = llm.invoke(
        [
            SystemMessage(content=system_prompt),
            HumanMessage(content=text),
        ]
    )

    content = response.content
    if not isinstance(content, str) or not content.strip():
        raise RuntimeError("LLM 응답이 비어 있습니다.")
    return content.strip()
