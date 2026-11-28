"""Evaluate a new chapter's reader engagement with StoryMirror."""

import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


PROJECT_ROOT = Path(__file__).resolve().parent
PROMPT_PATH = PROJECT_ROOT / "prompts" / "baseline_e_v1.txt"


def CheckEngagement(PrevPlot: str, TargetChapter: str) -> str:
    """Return the model's JSON engagement assessment as a string."""
    load_dotenv(PROJECT_ROOT / ".env")
    prompt = PROMPT_PATH.read_text(encoding="utf-8-sig")
    story = (
        f"PREVIOUS CHAPTERS\n{PrevPlot}\n\n"
        f"NEW CHAPTER TO EVALUATE\n{TargetChapter}"
    )

    response = OpenAI().responses.create(
        model=os.getenv("OPENAI_MODEL", "gpt-5.4-mini"),
        instructions=prompt,
        input=story,
    )
    return response.output_text
