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

```

## Sample Output (Level: `professional`)

### Single Explanation (`explain_chain` — `mean`)
**Mean (Arithmetic Average)**

The mean of a set of numbers is the sum of all values divided by how many values there are.

Formula: $\text{mean} = \frac{\sum_{i=1}^{n} x_i}{n}$

- $x_i$ = each individual value
- $n$ = total number of values

**Example:** For 4, 7, 9: $(4 + 7 + 9) / 3 = 20 / 3 \approx 6.67$.

The mean summarizes a data set with a single "central" value, useful for comparing groups, detecting trends, and serving as a basis for further statistics (variance, standard deviation, etc.). It's sensitive to extreme outliers, which can skew the result.

### Two-Step Workflow Batch (`study_chain.batch()`)

#### MEAN (`professional`)
- **Formula:** Mean = ($\Sigma$ data points) $\div$ (number of points) $\rightarrow \text{Mean} = \frac{\sum_{i=1}^{n} x_i}{n}$
- **Quick example:** $4 + 7 + 9 = 20$; $20 \div 3 \approx 6.67 \rightarrow$ the average of 4, 7, 9.
- **Key tip:** Great for "typical size," but watch out—extreme outliers can pull the mean away from the bulk of the data.

#### MEDIAN (`professional`)
- **Find the median:** sort the data $\rightarrow$ if odd $n$, pick the middle value; if even $n$, average the two middle values.
- **Why it matters:** the median splits the set 50% below / 50% above and isn't pulled by extreme outliers (unlike the mean).
- **Quick check:** `[3, 7, 9]` $\rightarrow$ 7 (odd); `[2, 4, 6, 8]` $\rightarrow$ `(4 + 6) / 2 = 5` (even).

#### MODE (`professional`)
- **Mode basics:** The value(s) that appear most often.
  - *Unimodal* = one top-frequency value; *multimodal* = two or more share it; *no mode* = all frequencies equal.
- **Why it's useful:** Shows the most common observation—ideal for categorical data where mean/median can't be computed (e.g., best-selling product).
- **Quick recall:** Not swayed by outliers, can be non-unique or absent, and works alongside mean (average) and median (middle) to describe a data set (e.g., `{2, 3, 3, 5, 7, 7, 7}` $\rightarrow$ mode = 7).
