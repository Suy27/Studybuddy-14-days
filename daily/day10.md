# Day 08 — Document Loaders, Stuff vs. Map-Reduce Summarisation

## What I Learned
- **LangChain `Document`:** Holds `page_content` (text) plus `metadata` (source path/URL, page number).
- **Loaders:** `PyPDFLoader` returns one `Document` per page; `TextLoader` loads `.txt`/`.md` files; `WebBaseLoader` fetches and parses web pages.
- **Dynamic file discovery:** Using `pathlib.Path.glob()` in `day08_compare.py` avoids hardcoding filenames whenever new files are added to `data/`.
- **Stuff vs. Map-Reduce:** Stuff sends everything in one prompt (fast, best for short text). Map-reduce summarises each page/chunk first, then summarises the summaries (better for longer docs, more LLM calls).
- **Table-flattening quirk:** When a PDF contains a structured matrix/table (`decision-matrix.pdf`), plain-text extraction can blur columns together and lead the LLM to omit or misattribute specific ratings.

## Document Counts & Metadata
- **PDF (`data\decision-matrix.pdf`):** 1 doc(s) — metadata: `{'producer': 'Adobe PDF library 15.00', 'creator': 'Adobe Illustrator 25.0 (Windows)', 'creationdate': '2022-05-16T17:25:48+06:30', 'moddate': '2022-05-16T17:25:48+05:30', 'title': 'Matrix Only', 'source': 'data\\decision-matrix.pdf', 'total_pages': 1, 'page': 0, 'page_label': '1'}`
- **TXT (`data\day06.md`):** 1 doc(s) — metadata: `{'source': 'data\\day06.md'}`
- **Web (`https://en.wikipedia.org/wiki/Large_language_model`):** 1 doc(s) — metadata: `{'source': 'https://en.wikipedia.org/wiki/Large_language_model', 'title': 'Large language model - Wikipedia', 'language': 'en'}`

## Stuff vs. Map-Reduce Comparison
| Method | Source | Time (s) | Completeness Notes |
| :--- | :--- | :---: | :--- |
| Stuff | Web page (first 8,000 chars) | 1.06s | Clean, cohesive overview covering LLM definition, transformers/GPT, capabilities, training challenges, and evaluation/alignment in one call. |
| Map-Reduce | PDF (page by page) | 1.78s | Captured the general Power BI trade-offs (file size, RAM, refresh time, skill level), but dropped the **DAX Calculated Column** column and incorrectly implied Power Query creates larger files (it is rated Low for file size in the table). |

- **Which was faster?** **Stuff** (`1.06s` vs. `1.78s` for Map-Reduce), since it only made a single LLM call instead of separate map and reduce calls.
- **Which was more complete?** **Stuff** for this run — it gave a faithful summary of the 8,000-character Wikipedia snippet, whereas **Map-Reduce** lost table accuracy when flattening `decision-matrix.pdf` into plain text (dropping **DAX Calculated Column** and misattributing **Power Query** file size).

## App Upgrades (`app.py` & UI)
- Added **"Summarise my notes"** button in the sidebar using `load_all("data")` and `summarise_map_reduce()`, displayed inside a collapsible expander above chat.
- Added an interactive **5-question MCQ Quiz** using `QuizSet` (`min_length=5, max_length=5`), `st.radio` inside `st.form`, `index=None` defaults, grading/score feedback, and `st.session_state.pop(...)` cleanup when generating a new quiz.
- Configured a clean **light theme** in `.streamlit/config.toml` (`#FFFFFF` background, `#F1F5F9` sidebar, `#2563EB` primary blue, `#1E293B` text).
