# Day 09 — Chunking, Local Embeddings & Cosine Similarity

## What I Learned
- **Why chunk documents:** Smaller pieces make retrieval accurate and prevent overflowing the prompt context window.
- **`RecursiveCharacterTextSplitter`:** Splits on paragraphs, then lines, then words, keeping overlap so context isn't lost at chunk boundaries.
- **Embeddings:** Dense numeric vectors representing semantic meaning—similar texts have closer vectors.
- **Cosine similarity:** Scores closeness between two embeddings from `-1` to `1` (`1.00` = identical direction).
- **Local Hugging Face embeddings:** `all-MiniLM-L6-v2` runs locally (~90.9 MB download on first run) with no API key or rate limits.

## Chunk Size Comparison
*(Tested on 1 document from `data/`: `decision-matrix.pdf`)*

| `chunk_size` | `chunk_overlap` | Total Chunks | Mid-Sentence Cuts? | Notes |
| :---: | :---: | :---: | :---: | :--- |
| 300 | 60 | 5 | Yes | Cuts mid-phrase (`...Higher memory consumption can affect`)—tiny chunks lose surrounding context. |
| 1000 | 200 | 2 | Yes | Splits the 1-page PDF roughly in half (`...table sizes. Low Medium`), balancing size and context. |
| 2000 | 200 | 1 | Yes (no punctuation) | Fits the entire PDF into a single chunk; ends on table ratings (`...Low High Low Medium`) without a period. |

## Chosen Chunk Size & Reason
- **Chosen:** `chunk_size=1000`, `chunk_overlap=200`
- **Why:** For normal multi-page notes, `1000 / 200` balances keeping complete ideas together while still letting multiple retrieved chunks fit comfortably in a single LLM prompt. (On this 1-page table PDF, all three sizes reported `False` for ending with sentence punctuation simply because table cells and labels don't end in `.`, `!`, or `?`.)

## Cosine Similarity Matrix (6 Sentences)
- **S1:** Power BI DAX measures calculate dynamic totals based on filter context.
- **S2:** Star schema modeling keeps Power BI reports fast and easy to filter.
- **S3:** Power Query cleans and transforms raw data before loading it into the model.
- **S4:** The monsoon season brings heavy rainfall across Kolkata in July.
- **S5:** Boil pasta in salted water for ten minutes until al dente.
- **S6:** Always keep your .env API keys out of public GitHub repositories.

| Pair | S1 | S2 | S3 | S4 | S5 | S6 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **S1** | 1.00 | 0.50 | 0.34 | 0.03 | -0.05 | -0.05 |
| **S2** | 0.50 | 1.00 | 0.50 | 0.01 | -0.07 | 0.13 |
| **S3** | 0.34 | 0.50 | 1.00 | 0.02 | 0.04 | -0.00 |
| **S4** | 0.03 | 0.01 | 0.02 | 1.00 | 0.03 | 0.01 |
| **S5** | -0.05 | -0.07 | 0.04 | 0.03 | 1.00 | 0.00 |
| **S6** | -0.05 | 0.13 | -0.00 | 0.01 | 0.00 | 1.00 |

## Surprising Pair
- **S2 vs. S6 (`0.13`) — surprisingly high for unrelated topics:** Even though *star schema modeling* (`S2`) and *keeping `.env` API keys out of GitHub* (`S6`) are completely different subjects, they scored noticeably higher than every other unrelated pair (all others stayed between `-0.07` and `0.04`). Most likely, the embedding model picked up shared "technical best-practice / keeping things clean and safe" framing in both sentences.
- **Related check:** `S1`–`S3` clearly clustered together (`0.34` to `0.50`) compared to `S4`–`S6` (`-0.07` to `0.13`), with **`S1` vs. `S3` (`0.34`)** slightly lower than `S1`–`S2` (`0.50`) and `S2`–`S3` (`0.50`) because `S2` bridges both modeling and data performance concepts.
