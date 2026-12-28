from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document


def load_all(folder: str = "data") -> list[Document]:
    """Load all PDF and text/Markdown files from `folder` into LangChain Documents."""
    base_path = Path(folder)
    if not base_path.exists():
        raise FileNotFoundError(f"Folder '{folder}' does not exist.")

    documents: list[Document] = []

    for file_path in sorted(base_path.iterdir()):
        if not file_path.is_file():
            continue

        suffix = file_path.suffix.lower()
        if suffix == ".pdf":
            loader = PyPDFLoader(str(file_path))
            documents.extend(loader.load())
        elif suffix in {".txt", ".md"}:
            loader = TextLoader(str(file_path), encoding="utf-8")
            documents.extend(loader.load())

    return documents
