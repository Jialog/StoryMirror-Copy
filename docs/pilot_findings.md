# Pilot Experiment Findings

## Setup
We tested two versions of one short synthetic story.
The fixed version changes only the contradictory sentence.
Both versions used the same prompts and code, with one run per version.
The system made separate consistency and engagement calls.
The compactor was not used.

## Consistency results
The original version received "revision_needed".
The model identified the contradiction about Leo's knowledge
of the tunnel exit and the mark on his map.
Its supporting quotation matched the previous chapter.

The fixed version received "no_major_issue_found".
Neither run flagged the unresolved red scarf clue as a defect.

## Engagement observations
The original version scored 5.9, and the fixed version scored 6.0.
Both weighted totals were correct using round-half-up rounding.

The original comment treated contradictory information as
Mia's hidden knowledge.
The fixed comment claimed that the scarf confirmed Mia's presence,
although the text only establishes that her scarf was there.

Immersion decreased from 8 to 7 after the contradiction was fixed.
Repeated runs are needed to assess scoring stability.

## Limitations
This is a pilot comparison, not a held-out evaluation.
Two versions of one story do not establish general accuracy.
Engagement ratings have not been validated against reader judgments.

## Next steps
Improve the engagement rubric to distinguish explicit facts,
reasonable inferences, and unresolved clues.
Keep the original prompt and outputs for comparison.
Evaluate revisions on additional development stories.