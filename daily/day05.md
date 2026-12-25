# Day 05 — Structured Outputs with Pydantic

## What I Learned
- **Why free text breaks code:** Unstructured replies are fragile to parse; apps need predictable, typed fields.
- **Pydantic models:** `BaseModel` and `Field(description=...)` define both the schema sent to the LLM and Python-side validation.
- **`with_structured_output()`:** Returns a validated Pydantic object directly instead of a raw `AIMessage`.
- **Shape vs. accuracy:** A schema validates field types and bounds (like `0 <= correct_index <= 3`), not factual correctness—you still need to review outputs for wrong answers or ambiguous options.
- **Provider quirks (`json_mode`):** Smaller Groq models can trip on strict case-sensitive tool calling; switching to `method="json_mode"` (and explicitly including the word `JSON` in the prompt) avoids those crashes.

## What I Built
- Added `studybuddy/schemas.py` with `Flashcard`, `FlashcardSet`, `QuizQuestion`, and `QuizSet`.
- Updated `studybuddy/chains.py` with `make_flashcards(topic)` and `make_quiz(topic)` (using `method="json_mode"` for reliable Groq responses).
- Built `day05_quiz.py` to accept a topic via `input()`, generate 5 flashcards, validate `correct_index` (`0–3`) in code, and run a 3-question interactive terminal quiz with score tracking.

## Model Mistakes Spotted (`openai/gpt-oss-20b`)

### 1. Case-Sensitive Tool-Call Crash (`quizSet` vs. `QuizSet`)
When running `make_quiz()` on Groq (`openai/gpt-oss-20b`), the model generated valid quiz questions in JSON—but accidentally lowercased the tool name to `quizSet` instead of `QuizSet`. Groq's strict tool validation rejected the entire response with a `400 BadRequestError` before the quiz could even start:

```text
groq.BadRequestError: Error code: 400 - {
  'error': {
    'message': "Tool call validation failed: attempted to call tool 'quizSet' which was not in request.tools",
    'type': 'invalid_request_error',
    'code': 'tool_use_failed'
  }
}
```

### 2. Weak Giveaway Question (Inside `failed_generation`)
Even inside that rejected JSON, Question 2 gave away the answer right inside the prompt:
- **Q:** *"In SQL, when using the ROW_NUMBER() window function, which numbering starts at 1 by default?"*
- **Options:** `["0", "1", "-1", "Both 0 and 1"]` → `correct_index: 1`

### 3. Multiple Correct Answers (After Switching to `json_mode`)
- **Q1:** *"Which language uses 0-based indexing for arrays/lists?"*
- **Options:** `0. Python`, `1. SQL`, `2. Java`, `3. C++` → `correct_index: 0`
- **Issue:** Python, Java, **and** C++ are all 0-based—three out of four options are technically right.

### 4. Factual Error on SQL `OFFSET` (Flashcard 2)
- **Q:** *"In SQL, which index value refers to the first element of a row in a result set when using OFFSET?"*
- **Model Answer:** `1`
- **Correction:** SQL `OFFSET` is **0-based** (`OFFSET 0` starts at the first row; `OFFSET 1` skips it).

### 5. Another Giveaway Question (Q2 in `json_mode` Run)
- **Q2:** *"In SQL, which clause is used to retrieve rows starting from a specific **offset**?"* → `0. OFFSET`
- **Issue:** The exact answer word appears inside the question.

---

**Takeaway:** Structured outputs validate the *shape* of the response (and can still fail on tiny formatting quirks like tool-name casing), not the factual accuracy or quality of the questions.
