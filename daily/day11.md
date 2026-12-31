# Day 11 — Grounded RAG Pipeline (StudyBuddy v0.2)

## What I Learned
- **Closed-book vs. open-book:** Plain LLMs answer from training memory; RAG retrieves relevant notes first so answers stay grounded in my files.
- **RAG in 3 steps:** **Retrieve** chunks from Chroma -> **Augment** the prompt with `{context}` -> **Generate** the grounded reply.
- **Source citations:** Adding `[source p.page]` headers in `format_docs()` lets learners verify answers directly.
- **Honest refusal:** Prompting the model to say *"I don't know from these notes."* when context lacks the answer prevents confident guessing.
- **API rate limits:** Groq's `on_demand` tier for `openai/gpt-oss-120b` caps requests at 10 RPM, so batching 20 PDF pages in parallel triggers a `429 RateLimitError` unless requests are paced.

## What I Built (StudyBuddy v0.2)
- Added `studybuddy/rag.py` with `format_docs()`, `rag_chain`, and `ask_notes(question, k=4)`.
- Updated `app.py` to **StudyBuddy v0.2** with an **"Ask my notes (RAG)"** mode, `k` retrieval slider, and a collapsible **Sources retrieved** expander.
- Tested 5 answerable and 2 unanswerable questions using `day11_test.py`.

## Grounding & Citation Test Results
*(Note: Python page numbers are 0-indexed, so `p.0` = PDF page 1.)*

| # | Type | Question | Source & Page Cited | Passed? |
| :-: | :--- | :--- | :--- | :---: |
| 1 | Answerable | What is the difference between affect and effect? | `data\Frequently-Asked-Grammar-Questions.pdf p.1` | Yes |
| 2 | Answerable | What is the difference between a measure and a calculated column in Power BI? | `data\decision-matrix.pdf p.0` | Yes |
| 3 | Answerable | What are the four main uses of an apostrophe? | `data\Frequently-Asked-Grammar-Questions.pdf p.2` | Yes |
| 4 | Answerable | What does Power Query do before data is loaded? | `data\decision-matrix.pdf p.0` | Yes |
| 5 | Answerable | What is the memory trick for choosing between who and whom? | `data\Frequently-Asked-Grammar-Questions.pdf p.18` | Yes |
| 6 | Unanswerable | Who won the FIFA World Cup in 2022? | Replied: "I don't know from these notes." | Yes |
| 7 | Unanswerable | What is the recipe for authentic butter chicken? | Replied: "I don't know from these notes." | Yes |

## Streamlit v0.2 Live UI Verification
- **Settings:** Mode = **Ask my notes (RAG)**, **Chunks to retrieve (`k`) = 4**
- **Grounded Q&A:** *"What is the memory trick for choosing between who and whom?"* returned the **"him-lich" maneuver** explanation with `Sources: [data\Frequently-Asked-Grammar-Questions.pdf p.18]` on its own line and **4 chunks** available in the expander.
- **Honest refusal:** *"Who won the FIFA World Cup in 2022?"* returned **"I don't know from these notes."** with no trailing `Sources:` label.

## Adjustments Made
- **Prompt tweak in `studybuddy/rag.py`:** On the initial run, unanswerable questions still printed an empty `Sources:` line (and `[A4]`/`[A5]` placed `Sources:` inline). Updated the citation rule to print `Sources:` on a new line *only* when answering, not when refusing—confirmed fixed in the Streamlit UI.
- **Rate-limit fix in `studybuddy/chains.py`:** Replaced parallel `.batch()` inside `summarise_map_reduce()` with a paced loop (`time.sleep(60)` after every 8 requests) to stay under Groq's 10 RPM limit when summarising all 20 pages in `data/`.
- **Dependencies:** Installed `langchain-groq` and `python-dotenv` in the Python 3.12 `.venv`.

