from studybuddy.kb import build_index, get_retriever

store = build_index()
print(f"Indexed chunks currently in Chroma: {len(store.get()['ids'])}\n")

# --- Part 1: 5 test questions (swap these to match your data/ docs) ---
questions = [
    "What is the difference between affect and effect?",
    "What is the difference between a measure and a calculated column in Power BI?",
    "What are the four main uses of an apostrophe?",
    "What does Power Query do before data is loaded?",
    "What is the memory trick for choosing between who and whom?",
]

print("=== 5-QUESTION RETRIEVAL CHECK (k=3) ===")
for i, q in enumerate(questions, start=1):
    print(f"\nQ{i}: {q}")
    results = store.similarity_search(q, k=3)
    for rank, doc in enumerate(results, start=1):
        source = doc.metadata.get("source", "unknown")
        page = doc.metadata.get("page", "N/A")
        preview = doc.page_content.replace("\n", " ")[:140]
        print(f"  [{rank}] {source} (page {page}) -> {preview}...")

# --- Part 2: Compare k=2 vs k=6 ---
compare_q = questions[1]  # "What is the difference between a measure and a calculated column in Power BI?"
print(f"\n=== COMPARE k=2 vs k=6 FOR: '{compare_q}' ===")
for k_val in [2, 6]:
    res = store.similarity_search(compare_q, k=k_val)
    print(f"\nk={k_val} ({len(res)} results):")
    for rank, doc in enumerate(res, start=1):
        print(f"  [{rank}] {doc.metadata.get('source')} | page {doc.metadata.get('page')} | {doc.page_content.replace(chr(10), ' ')[:90]}...")

# --- Part 3: Compare normal similarity search vs MMR ---
print(f"\n=== COMPARE SIMILARITY vs MMR (k=4) FOR: '{compare_q}' ===")
for stype in ["similarity", "mmr"]:
    retriever = get_retriever(k=4, search_type=stype)
    res = retriever.invoke(compare_q)
    print(f"\nsearch_type='{stype}':")
    for rank, doc in enumerate(res, start=1):
        print(f"  [{rank}] {doc.metadata.get('source')} | page {doc.metadata.get('page')} | {doc.page_content.replace(chr(10), ' ')[:90]}...")
