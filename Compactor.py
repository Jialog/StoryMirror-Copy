"""Build cumulative story memory from an ordered list of chapters."""

import argparse
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from src.prepare_input import load_case, parse_previous_chapters


PROJECT_ROOT = Path(__file__).resolve().parent
PROMPT_PATH = PROJECT_ROOT / "prompts" / "experimental_compactor.txt"
OUTPUT_PATH = PROJECT_ROOT / "memory.txt"


def CompactChapters(PreviousChapters: list[dict[str, str]]) -> str:
    """Return JSON memory for the chapters in order, or ``"null"`` if empty.

    Each chapter must have ``chapter_id`` and ``text`` keys, as in a story
    case's ``previous_chapters`` list. Each request contains only the current
    memory and the next chapter.
    """
    if not PreviousChapters:
        return "null"

    load_dotenv(PROJECT_ROOT / ".env")
    prompt = PROMPT_PATH.read_text(encoding="utf-8-sig")
    model = os.getenv("OPENAI_MODEL", "gpt-5.4-mini")
    client = OpenAI()
    memory = "null"

    for chapter in PreviousChapters:
        chapter_id = chapter["chapter_id"]
        story_input = (
            f"PREVIOUS_MEMORY:\n{memory}\n\n"
            f"NEW_CHAPTER:\n{chapter['text']}\n\n"
            f"CHAPTER_ID:\n{chapter_id}"
        )
        response = client.responses.create(
            model=model,
            instructions=prompt,
            input=story_input,
        )
        try:
            updated_memory = json.loads(response.output_text)
        except json.JSONDecodeError as exc:
            raise ValueError(
                f"Compactor returned invalid JSON for chapter {chapter_id!r}"
            ) from exc
        if not isinstance(updated_memory, dict):
            raise ValueError(
                f"Compactor returned a non-object JSON value for chapter {chapter_id!r}"
            )
        memory = json.dumps(updated_memory, ensure_ascii=False)

    return memory


def main(json_file: str | Path = PROJECT_ROOT / "data" / "pilot_case.json") -> str:
    """Compact a case's previous chapters and save the memory to memory.txt."""
    case = load_case(Path(json_file))
    chapters = parse_previous_chapters(case)
    memory = CompactChapters(chapters)
    OUTPUT_PATH.write_text(memory + "\n", encoding="utf-8")
    print(f"Saved memory to {OUTPUT_PATH}")
    return memory


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compact previous story chapters.")
    parser.add_argument(
        "json_file",
        nargs="?",
        type=Path,
        default=PROJECT_ROOT / "data" / "pilot_case.json",
        help="Story case JSON file (default: data/pilot_case.json)",
    )
    args = parser.parse_args()
    main(args.json_file)

