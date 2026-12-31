from studybuddy.rag import rag_chain

answerable_questions = [
    "What is the difference between affect and effect?",
    "What is the difference between a measure and a calculated column in Power BI?",
    "What are the four main uses of an apostrophe?",
    "What does Power Query do before data is loaded?",
    "What is the memory trick for choosing between who and whom?",
]

unanswerable_questions = [
    "Who won the FIFA World Cup in 2022?",
    "What is the recipe for authentic butter chicken?",
]

print("=== 5 ANSWERABLE QUESTIONS (Should cite real source + page) ===")
for i, q in enumerate(answerable_questions, start=1):
    print(f"\n[A{i}] Q: {q}")
    print(rag_chain.invoke(q))

print("\n=== 2 UNANSWERABLE QUESTIONS (Should say 'I don't know from these notes.') ===")
for i, q in enumerate(unanswerable_questions, start=1):
    print(f"\n[U{i}] Q: {q}")
    print(rag_chain.invoke(q))
