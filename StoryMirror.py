"""Run StoryMirror's chapter assessments for a JSON story case."""

import argparse
import json
from pathlib import Path

from ConsistencyChecker import CheckConsistency
from EngagementChecker import CheckEngagement
from src.prepare_input import load_case, split_case_chapters


OUTPUT_PATH = Path(__file__).resolve().with_name("output.txt")


def main(json_file: str | Path) -> str:
    """Evaluate a story case and save both assessments to output.txt."""
    case = load_case(Path(json_file))
    previous_plot, target_chapter = split_case_chapters(case)
    consistency = json.loads(CheckConsistency(previous_plot, target_chapter))
    engagement = json.loads(CheckEngagement(previous_plot, target_chapter))
    result = json.dumps(
        {"consistency": consistency, "engagement": engagement},
        ensure_ascii=False,
        indent=2,
    )

    OUTPUT_PATH.write_text(result + "\n", encoding="utf-8")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Evaluate a new story chapter.")
    parser.add_argument("json_file", type=Path, help="Path to a story case JSON file")
    args = parser.parse_args()
    main(args.json_file)
