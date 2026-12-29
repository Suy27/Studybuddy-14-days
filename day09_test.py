import numpy as np
from studybuddy.kb import get_embeddings, split_docs
from studybuddy.loaders import load_all

# --- Part 1: Compare chunk sizes (300, 1000, 2000) ---
docs = load_all("data")
print(f"Loaded {len(docs)} document(s) from data/\n")

print("=== CHUNK SIZE COMPARISON ===")
for size in [300, 1000, 2000]:
    overlap = min(200, size // 5)  # 60 for 300, 200 for 1000 and 2000
    chunks = split_docs(docs, chunk_size=size, chunk_overlap=overlap)
    sample = chunks[0].page_content.replace("\n", " ")
    ends_cleanly = sample.rstrip().endswith((".", "!", "?"))
    print(
        f"chunk_size={size:4d} | overlap={overlap:3d} | chunks={len(chunks):3d} "
        f"| first chunk ends with sentence punctuation? {ends_cleanly}"
    )
    print(f"  Tail preview: ...{sample[-100:]}\n")

# --- Part 2: Embed 6 sentences (3 related + 3 unrelated) & print pairwise cosine similarity ---
sentences = [
    # 3 sentences about your topic (swap these to match your data/ topic if you like)
    "Power BI DAX measures calculate dynamic totals based on filter context.",
    "Star schema modeling keeps Power BI reports fast and easy to filter.",
    "Power Query cleans and transforms raw data before loading it into the model.",
    # 3 unrelated sentences
    "The monsoon season brings heavy rainfall across Kolkata in July.",
    "Boil pasta in salted water for ten minutes until al dente.",
    "Always keep your .env API keys out of public GitHub repositories.",
]

labels = ["S1", "S2", "S3", "S4", "S5", "S6"]

print("=== EMBEDDING & COSINE SIMILARITY MATRIX ===")
print("Loading embedding model (first run downloads model weights)...")
emb = get_embeddings()
vectors = emb.embed_documents(sentences)


def cosine(x, y) -> float:
    return float(np.dot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y)))


# Legend
for label, text in zip(labels, sentences):
    print(f"  {label}: {text}")

# Markdown-ready 6x6 similarity table
print("\n| Pair | " + " | ".join(labels) + " |")
print("| :--- | " + " | ".join([":---:"] * len(labels)) + " |")
for i, row_label in enumerate(labels):
    scores = [f"{cosine(vectors[i], vectors[j]):.2f}" for j in range(len(labels))]
    print(f"| **{row_label}** | " + " | ".join(scores) + " |")
