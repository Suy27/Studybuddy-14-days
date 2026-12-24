# Day 04 — Prompt Templates, LCEL & Two-Step Workflows

## Workflow vs. Agent
In a **workflow**, you decide the steps and control flow in code; in an **agent**, the model dynamically decides which steps and tools to run next.

## What I Learned
- **Prompt templates (`ChatPromptTemplate`):** Keep system instructions and placeholders (`{level}`, `{topic}`) reusable and separate from calling code.
- **LCEL (`|` pipe operator):** Connects prompts, models, lambdas, and parsers into one readable runnable pipeline.
- **`StrOutputParser`:** Converts raw `AIMessage` objects into clean plain text strings.
- **`.batch()`:** Runs a chain across multiple inputs independently in one call instead of invoking one item at a time.

## What I Built
- Added `studybuddy/chains.py` with:
  - `explain_chain`: explains a topic at a chosen level (`school`, `college`, or `professional`) in under 120 words.
  - `study_chain`: two-step prompt-chaining workflow (`explain_chain` → 3 revision bullet points).
- Built an interactive `day04_test.py` using `input()` so I can enter any level and comma-separated topics at runtime without editing the file.
- Tested `study_chain.batch()` at the `professional` level on 3 topics: **`mean`, `median`, `mode`**.

## Chain Flow
```text
StudyBuddy — Day 4 LCEL Two-Step Chain

  {"level": "professional", "topic": "mean"}   (×3 via .batch(): mean, median, mode)
                   │
                   ▼
        ┌─────────────────────┐
        │   explain_prompt    │  (fills {level} & {topic})   ┐
        └──────────┬──────────┘                              │
                   ▼                                         │
        ┌─────────────────────┐                              │ STEP 1: Explain
        │    llm (get_llm)    │  (generates explanation)     │ (explain_chain)
        └──────────┬──────────┘                              │
                   ▼                                         │
        ┌─────────────────────┐                              │
        │   StrOutputParser   │  (AIMessage → plain text)    ┘
        └──────────┬──────────┘
                   │   lambda text: {"text": text}
                   ▼
        ┌─────────────────────┐
        │    points_prompt    │  (asks for 3 revision bullets) ┐
        └──────────┬──────────┘                                │
                   ▼                                           │
        ┌─────────────────────┐                                │ STEP 2: Distill
        │    llm (get_llm)    │  (distills key points)         │ (3 revision bullets)
        └──────────┬──────────┘                                │
                   ▼                                           │
        ┌─────────────────────┐                                │
        │   StrOutputParser   │  (final plain-text bullets)    ┘
        └─────────────────────┘
