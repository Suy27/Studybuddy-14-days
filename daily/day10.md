# Day 10 — Vector Stores (Chroma), Semantic Search & Retrievers

## Why Semantic Search Beats Keyword Search
Keyword search only finds passages containing the exact words you type, while semantic search matches embeddings by meaning—so StudyBuddy still finds the right explanation even when your question uses different phrasing.

## What I Learned
- **Vector stores:** Chroma and FAISS run locally on disk; Pinecone and Astra DB run in the cloud.
- **Persistence:** Saving Chroma to `chroma_db/` avoids re-embedding `data/` on every run.
- **Duplicate prevention:** Checking `if not store.get(limit=1)["ids"]:` ensures documents are indexed only once (remember: if you add new files to `data/`, delete `chroma_db/` once so it re-indexes).
- **`k` vs. MMR:** Higher `k` gives broader context (and more tokens/noise). MMR balances relevance with diversity so results aren't repetitive—though when too few chunks are truly relevant, MMR can trade away a useful match for an unrelated chunk.

## What I Built
- Finished `studybuddy/kb.py` with `build_index()` and `get_retriever(k=4, search_type="similarity")`.
- Added `chroma_db/` to `.gitignore`.
- Indexed **75 chunks** across 2 PDFs (`decision-matrix.pdf` and `Frequently-Asked-Grammar-Questions.pdf`).
- Tested 5 mixed questions, `k=2` vs. `k=6`, and `similarity` vs. `mmr` in `day10_test.py`.

## 5-Question Retrieval Check
*(Note: Python page numbers are 0-indexed, so `page 0` = PDF page 1.)*

| # | Question | Source & Page Returned (`[1]` top match) | Right Chunk? (Yes/No) |
| :-: | :--- | :--- | :---: |
| 1 | What is the difference between affect and effect? | `Frequently-Asked-Grammar-Questions.pdf`, page 1 | Yes |
| 2 | What is the difference between a measure and a calculated column in Power BI? | `decision-matrix.pdf`, page 0 | Yes |
| 3 | What are the four main uses of an apostrophe? | `Frequently-Asked-Grammar-Questions.pdf`, page 2 | Partial (split across `[1]` and `[2]`) |
| 4 | What does Power Query do before data is loaded? | `decision-matrix.pdf`, page 0 | Yes |
| 5 | What is the memory trick for choosing between who and whom? | `Frequently-Asked-Grammar-Questions.pdf`, page 18 | Yes |

## Comparisons
- **`k=2` vs. `k=6`:** For the Power BI question (*measure vs. calculated column*), **`k=2` was much cleaner**—it returned only the 2 relevant chunks from `decision-matrix.pdf`. **`k=6` added noise**, pulling those same 2 Power BI chunks at `[1]`–`[2]` and padding slots `[3]`–`[6]` with 4 unrelated chunks from `Frequently-Asked-Grammar-Questions.pdf` (*Amount or Number*, *Data or Datum*, *continually/continuously*, and title capitalization).
- **Similarity vs. MMR (`k=4`):** **`similarity`** kept both `decision-matrix.pdf` chunks at `[1]` and `[2]` before adding 2 grammar chunks. **`mmr`** kept only 1 `decision-matrix.pdf` chunk at `[1]` and **dropped the second Power BI chunk** in favor of 3 different grammar chunks (pages 1, 6, and 1). MMR definitely increased diversity across pages/topics, though it traded away the second relevant Power BI chunk to do so.
