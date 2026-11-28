"""Evaluate a new chapter against the preceding plot with StoryMirror."""

import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI


PROJECT_ROOT = Path(__file__).resolve().parent
PROMPT_PATH = PROJECT_ROOT / "prompts" / "baseline_v1.txt"


def CheckConsistency(PrevPlot: str, TargetChapter: str) -> str:
    """Return the model's JSON assessment as a string.

    Keep chapter IDs in the supplied text if they are available; the prompt
    asks the model to cite those IDs and quote the story exactly.
    """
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
