# Day 06 — Stateless LLMs, Chat History, Trimming & Persona

## Why LLMs Need History Every Time
LLMs are stateless—every API call starts from zero, so the app has to send the conversation history list on every turn for the model to remember earlier messages.

## What I Learned
- **Stateless calls:** Without passing prior `HumanMessage` and `AIMessage` objects back in, the model has zero memory of previous turns.
- **Cost & context window:** Longer history adds more input tokens per call, slowing replies and eventually hitting context limits.
- **Trimming rule:** Keep `history[0]` (the `SystemMessage`) and only the last $N$ messages to cap tokens without losing the persona.
- **Avoiding duplicate SystemMessage:** Checking if len(history) <= max_messages + 1: return history before slicing [history[0]] + history[-max_messages:] stops history[0] from appearing twice on short chats.
- **Capped size:** With max_messages=4, the list never grows past 5 messages total (1 SystemMessage + 4 recent messages), dropping the oldest non-system message (index 1) first on every new turn.
- **Persona guardrails:** A clear system message sets tone (friendly, encouraging), habit (check-your-understanding question), and boundaries (what not to do).

## What I Built
- Added `studybuddy/chat.py` with:
  - `STUDYBUDDY_SYSTEM` persona message
  - `new_history()` and `trim_history()` (avoids duplicating `history[0]` when history is short)
  - `chat(history, user_text, max_messages=10)` returning `(reply, updated_history)`
- Built `day06_chat.py` to test full history vs. trimmed (`max_messages=4`) in the terminal.

## Before vs. After Trimming Observation
- **Full history (`max_messages=None`):** *[Note: remembered name & exam date after 4 turns.]*
- **Trimmed (`max_messages=4`):** *[Note: After during Turn 4, Turn 1 got evicted and StudyBuddy forgot my name/exam date, while keeping its StudyBuddy tone.]*
