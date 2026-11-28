# StoryMirror

## Running StoryMirror

Install dependencies with `pip install -r requirements.txt`. Set
`OPENAI_API_KEY` in your environment or in a local `.env` file. You can set
`OPENAI_MODEL` there; the default is `gpt-5.4-mini`. The local `.env` file is
ignored by Git.

Run a case from the project root with `python StoryMirror.py data/pilot_case.json`.
Both assessments are saved as one JSON object in `output.txt` in the project
root, under the `consistency` and `engagement` keys.

```python
from pathlib import Path

from StoryMirror import main

result_json = main(Path("data/pilot_case.json"))
```

`CheckConsistency` and `CheckEngagement` read their respective prompts and
return JSON output as text. API errors are raised to the caller.

## Compacting previous chapters

`CompactChapters` processes the ordered `previous_chapters` list one chapter
at a time and returns the final cumulative memory as JSON text. An empty list
returns `"null"` without calling the API.

Run `python Compactor.py` for the pilot case, or pass another case file as
`python Compactor.py path/to/case.json`. The final memory is saved to
`memory.txt` in the project root.

```python
from pathlib import Path

from Compactor import CompactChapters
from src.prepare_input import load_case, parse_previous_chapters

case = load_case(Path("data/pilot_case.json"))
chapters = parse_previous_chapters(case)
memory_json = CompactChapters(chapters)
```
