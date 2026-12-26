from langchain_core.messages import AIMessage, BaseMessage, HumanMessage, SystemMessage
from studybuddy.llm import get_llm

STUDYBUDDY_SYSTEM = SystemMessage(
    content=(
        "You are StudyBuddy, a friendly, encouraging study helper for beginners.\n"
        "Rules:\n"
        "- Explain concepts clearly and simply, and celebrate small wins.\n"
        "- At the end of every explanation, ask one short check-your-understanding question.\n"
        "- What NOT to do: never be condescending, never give full exam answers without explaining "
        "the reasoning, and never pretend to remember facts that are not in the conversation."
    )
)


def new_history() -> list[BaseMessage]:
    """Start a fresh conversation containing only StudyBuddy's system persona."""
    return [STUDYBUDDY_SYSTEM]


def trim_history(history: list[BaseMessage], max_messages: int = 10) -> list[BaseMessage]:
    """Keep the system message at index 0 plus the last `max_messages` messages."""
    if len(history) <= max_messages + 1:
        return history
    return [history[0]] + history[-max_messages:]


def chat(
    history: list[BaseMessage],
    user_text: str,
    max_messages: int | None = 10,
) -> tuple[AIMessage, list[BaseMessage]]:
    """
    Send a message with conversation history and return (reply, updated_history).
    Pass `max_messages=None` to disable trimming, or an integer (e.g. 4) to trim.
    """
    updated = list(history)
    updated.append(HumanMessage(content=user_text))

    llm = get_llm()
    reply = llm.invoke(updated)
    updated.append(reply)

    if max_messages is not None:
        updated = trim_history(updated, max_messages=max_messages)

    return reply, updated
