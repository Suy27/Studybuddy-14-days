# Day 03 — Open-Weight vs Closed Models, Ollama vs Groq & LangChain Ecosystem

## What I Learned
- **Open-weight vs. closed models:** Open-weight models (Llama, Gemma, Mistral, GPT-OSS) offer local control and privacy; closed models (GPT, Gemini, Claude) offer API convenience and frontier quality.
- **Ollama vs. Groq:** Ollama runs locally (private, $0 API cost, hardware-dependent speed). Groq runs in the cloud (~500–1,000 tok/s, 131K context window, needs API key & internet).
- **LangChain ecosystem:** `langchain-core` holds the base abstractions, integration packages (`langchain-groq`, `langchain-ollama`) handle providers, LangGraph orchestrates agent loops, and LangSmith handles tracing/evaluation.
- **Swappability:** Reading `LLM_PROVIDER` from `.env` inside `get_llm()` lets the rest of StudyBuddy switch models without code changes.

## Scoring Index (1–5)
- **Criteria:** Time taken (lower latency = higher score) and output quality weighted toward **ease of understanding**.
- **Penalties (negative marking):** Points deducted for slow response times or overly complex, jargon-heavy sentences.
- **Scale:** `5` = Fast, clear, immediately understandable · `3` = Acceptable speed or slightly wordy/technical · `1` = Too slow, confusing, or overly complex.

## Model Comparison Results

| Prompt | Model | Time (s) | Quality (1–5) | Notes |
| :--- | :--- | :---: | :---: | :--- |
| 1. One-line GenAI definition | Groq Large (`openai/gpt-oss-120b`) | _0.65s_ | _5/5_ | |
| 1. One-line GenAI definition | Groq Small (`openai/gpt-oss-20b`) | _0.48s_ | _4/5_ | |
| 1. One-line GenAI definition | Ollama Local (`llama3.2`) | _164.55s_ | _3/5_ | |
| 2. Overfitting analogy | Groq Large (`openai/gpt-oss-120b`) | _0.63s_ | _5/5_ | |
| 2. Overfitting analogy | Groq Small (`openai/gpt-oss-20b`) | _0.66s_ | _4/5_ | |
| 2. Overfitting analogy | Ollama Local (`llama3.2`) | _14.38s_ | _2/5_ | |
| 3. Open vs closed bullets | Groq Large (`openai/gpt-oss-120b`) | _0.85s_ | _x4/5_ | |
| 3. Open vs closed bullets | Groq Small (`openai/gpt-oss-20b`) | _0.47s_ | _x5/5_ | |
| 3. Open vs closed bullets | Ollama Local (`llama3.2`) | _2.43s_ | _x3/5_ | |

## Model Pick for StudyBuddy
- **Chosen default:** `LLM_PROVIDER=groq` with `openai/gpt-oss-120b` (or `openai/gpt-oss-20b` for fast loops).
- **Why:** Best balance of latency, answer quality, and 131K context window without bottlenecking my local hardware—while keeping Ollama ready as a private offline fallback.
