import json
from pathlib import Path


# Find the project folder from this script's location.
PROJECT_ROOT = Path(__file__).resolve().parent.parent


def load_case(file_path):
    """Read a story case from a JSON file."""
    with file_path.open("r", encoding="utf-8-sig") as file:
        return json.load(file)


def parse_previous_chapters(case):
    """Return ordered chapter ID/text dictionaries for the compactor."""
    return [
        {"chapter_id": chapter["chapter_id"], "text": chapter["text"]}
        for chapter in case["previous_chapters"]
    ]


def split_case_chapters(case):
    """Return (previous_plot, target_chapter), with chapter IDs attached."""
    previous_plot = "\n\n".join(
        f'[{chapter["chapter_id"]}]\n{chapter["text"]}'
        for chapter in parse_previous_chapters(case)
    )
    target = case["new_chapter"]
    target_chapter = f'[{target["chapter_id"]}]\n{target["text"]}'
    return previous_plot, target_chapter


def build_story_input(case):
    """Format story text without reading reference labels."""
    previous_plot, target_chapter = split_case_chapters(case)
    return (
        f"PREVIOUS CHAPTERS\n\n{previous_plot}\n\n"
        f"NEW CHAPTER TO EVALUATE\n\n{target_chapter}"
    )


def main():
    input_path = PROJECT_ROOT / "data" / "pilot_case.json"
    output_path = PROJECT_ROOT / "results" / "pilot_input.txt"

    case = load_case(input_path)
    story_input = build_story_input(case)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(story_input, encoding="utf-8")

    print(f'Case ID: {case["case_id"]}')
    print(f'Previous chapters: {len(case["previous_chapters"])}')
    print(f'Target chapter: {case["new_chapter"]["chapter_id"]}')
    print(f"Saved to: {output_path}")
    print("Input preparation complete. No model has been called.")


if __name__ == "__main__":
    main()
