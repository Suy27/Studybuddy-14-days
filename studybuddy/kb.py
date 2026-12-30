from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from studybuddy.loaders import load_all

DEFAULT_CHUNK_SIZE = 1000
DEFAULT_CHUNK_OVERLAP = 200
DEFAULT_EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
DEFAULT_COLLECTION = "studybuddy"
DEFAULT_PERSIST_DIR = "./chroma_db"
DEFAULT_DATA_DIR = "data"


def split_docs(
    docs: list[Document],
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    chunk_overlap: int = DEFAULT_CHUNK_OVERLAP,
) -> list[Document]:
    """Split LangChain Documents into overlapping chunks for retrieval."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(docs)


def get_embeddings(model_name: str = DEFAULT_EMBEDDING_MODEL) -> HuggingFaceEmbeddings:
    """Return a free local Hugging Face embedding model."""
    return HuggingFaceEmbeddings(model_name=model_name)


def build_index(
    data_dir: str = DEFAULT_DATA_DIR,
    persist_dir: str = DEFAULT_PERSIST_DIR,
    collection_name: str = DEFAULT_COLLECTION,
) -> Chroma:
    """Load/open the local Chroma store and index `data_dir` only if empty."""
    store = Chroma(
        collection_name=collection_name,
        embedding_function=get_embeddings(),
        persist_directory=persist_dir,
    )

    if not store.get(limit=1)["ids"]:
        docs = load_all(data_dir)
        chunks = split_docs(docs)
        if chunks:
            store.add_documents(chunks)

    return store


def get_retriever(
    k: int = 4,
    search_type: str = "similarity",
    persist_dir: str = DEFAULT_PERSIST_DIR,
    collection_name: str = DEFAULT_COLLECTION,
):
    """Return a LangChain retriever ('similarity' or 'mmr') over the Chroma store."""
    store = build_index(persist_dir=persist_dir, collection_name=collection_name)
    return store.as_retriever(search_type=search_type, search_kwargs={"k": k})
