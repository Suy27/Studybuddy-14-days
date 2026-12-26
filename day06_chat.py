from studybuddy.chat import chat, new_history

mode = input("History mode — enter '4' to trim to last 4 messages, or press Enter for full history: ").strip()
max_msgs = 4 if mode == "4" else None

print(f"\nStudyBuddy ready! (max_messages={max_msgs}). Type 'quit' to exit.\n")

history = new_history()

while True:
    user_text = input("You: ").strip()
    if user_text.lower() in {"quit", "exit"}:
        break
    if not user_text:
        continue

    reply, history = chat(history, user_text, max_messages=max_msgs)
    print(f"\nStudyBuddy: {reply.content}")
    print(f"[messages in history: {len(history)} (1 system + {len(history) - 1} chat)]\n")
