from studybuddy.chains import explain_chain, study_chain

level = input("Enter level (school, college, professional): ").strip() or "college"
raw_topics = input("Enter topics separated by commas (e.g., mean, median, mode): ").strip()

if not raw_topics:
    raw_topics = "mean, median, mode"

topic_list = [t.strip() for t in raw_topics.split(",") if t.strip()]
topics = [{"level": level, "topic": t} for t in topic_list]

print("\n=== SINGLE EXPLANATION (explain_chain) ===")
print(explain_chain.invoke(topics[0]))

print("\n=== TWO-STEP WORKFLOW BATCH (study_chain) ===")
for item, result in zip(topics, study_chain.batch(topics)):
    print(f"\n--- {item['topic'].upper()} ({item['level']}) ---")
    print(result)
