# Day 2 – Virtual Environments, LangChain & First Live LLM Call

**Challenge:** #14DaysOfAIAgents (Indian Data Club × Codebasics)  
**Date:** December 22, 2026  
**Model Used:** `gemini-3.5-flash-lite` (via `langchain-google-genai`)

---

## What I Learned & Built

- **Virtual environments (`.venv`):** Created an isolated Python environment (`python -m venv .venv`) so project packages stay separate from the global Windows Python installation. Adjusted PowerShell execution policy (`RemoteSigned`) to activate it in VS Code.
- **Reproducible dependencies (`requirements.txt`):** Installed `langchain-core`, `langchain-google-genai`, and `python-dotenv`, then captured exact versions with `pip freeze > requirements.txt`.
- **Secrets management:** Kept `.env` (real `GOOGLE_API_KEY`) strictly local and ignored in `.gitignore` alongside `.venv/`. Committed only `.env.example` with placeholder key names.
- **Reusable LLM helper:** Created `studybuddy/llm.py` with `get_llm(temperature, model)` and an empty `studybuddy/__init__.py` so `studybuddy` works as a clean Python package.
- **Message roles:** Used `SystemMessage` to define the model's persona/rules and `HumanMessage` for the user's question.

---

## Experiment 1: 3 System Messages (Same Question)

**Question:** *"What is an LLM?"*  
**Personas tested:** Patient Teacher, Strict Educator, Trading Buddy

### Highlight: Trading Buddy
> "Think of an LLM as a massive data-hoarding algorithm that backtested the entire internet to spot recurring word patterns. Instead of trading charts, it hunts for linguistic liquidity sweeps, predicting your next word like a trader spotting an Order Block—just don't ask it for financial advice unless you want it to hallucinate a bullish pennant."

---

## Experiment 2: Temperature `0.0` vs `1.0` (Trading Buddy)

### Run A (`temperature=0.0`)
> "An LLM is just a mega-whale algorithm trained on billions of historical data candles to predict the next macro green or red candle. It hunts for hidden order blocks in human text, sweeping up context so well it feels sentient instead of just backtesting autocomplete. Think of it as TradingView for language: you input a prompt, and it prints the highest-probability text trade without blowing up your mental account."

### Run B (`temperature=1.0`)
> "An LLM is basically a massive training data pool where the AI backtests trillions of human words to spot macro trends. Instead of trading charts, it hunts for linguistic liquidity sweeps, predicting your next word like a trader spotting an Order Block. It’s the ultimate chart-pattern recognizer for text—just don't ask it for financial advice unless you want it to hallucinate a bullish pennant."

---

## Key Observation: Fixed Sampling Defaults

During execution, LangChain printed the following `UserWarning`:

```text
UserWarning: Model 'gemini-3.5-flash-lite' uses fixed sampling defaults; the sampling parameter(s) temperature will be ignored.
