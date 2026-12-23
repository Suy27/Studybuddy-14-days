import os
from dotenv import load_dotenv

load_dotenv()

def get_llm(provider: str | None = None, model:str | None = None, temperature: float = 0.0):
    """Return a LangChain chat model based on LLM_PROVIDER ('groq' or 'ollama')."""
    selected_provider = (provider or os.getenv("LLM_PROVIDER", "groq")).strip().lower()

    if selected_provider == "groq":
        from langchain_groq import ChatGroq

        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY is missing in your .env file.")
        return ChatGroq(
            model=model or os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
            groq_api_key=api_key,
            temperature=temperature,
        )

    if selected_provider == "ollama":
        from langchain_ollama import ChatOllama

        return ChatOllama(
            model=model or os.getenv("OLLAMA_MODEL", "llama3.2"),
            temperature=temperature,
        )

    raise ValueError(f"Unsupported LLM_PROVIDER: '{selected_provider}'. Use 'groq' and 'ollama'.")
    
