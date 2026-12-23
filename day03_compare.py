import time
from studybuddy.llm import get_llm

prompts = [
    "What is generative AI? Answer in one line.",
    "Explain overfitting using a simple real-world analogy in 2 sentences.",
    "Write 3 bullet points comparing open-weight and closed AI models.",
]

models = {
    "Groq Large (gpt-oss-120b)": get_llm(provider="groq", model="openai/gpt-oss-120b"),
    "Groq Small (gpt-oss-20b)": get_llm(provider="groq", model="openai/gpt-oss-20b"),
    "Ollama Local (llama3.2)": get_llm(provider="ollama", model="llama3.2"),
}

for prompt in prompts:
    print(f"\n================ PROMPT: {prompt} ================")
    for name, llm in models.items():
        start = time.time()
        answer = llm.invoke(prompt).content
        elapsed = time.time() - start
        print(f"\n[{name}] ({elapsed:.2f}s)\n{answer}\n")
