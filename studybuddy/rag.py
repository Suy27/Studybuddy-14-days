from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from studybuddy.kb import get_retriever
from studybuddy.llm import get_llm

retriever = get_retriever(k=4)

rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are StudyBuddy answering questions strictly from the provided study notes.\n"
        "Rules:\n"
        "- Answer ONLY using facts present in the Context below.\n"
        '- If the answer is not clearly covered in the Context, say exactly: "I don\'t know from these notes."\n'
        "- Do not use outside knowledge to fill gaps.\n"
        "- When you answer (not when refusing), end on a new line with 'Sources:' listing the exact [source p.page] tags you used.\n\n"
        "Context:\n{context}",
    ),
    ("human", "{question}"),
])


def format_docs(docs: list[Document]) -> str:
    """Format retrieved Documents with [source p.page] headers for citation."""
    if not docs:
        return "No relevant context found."
    return "\n\n".join(
        f"[{d.metadata.get('source', 'unknown')} p.{d.metadata.get('page', '-')}]\n{d.page_content}"
        for d in docs
    )


rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)


def ask_notes(question: str, k: int = 4) -> tuple[str, list[Document]]:
    """Retrieve chunks, run grounded RAG, and return (answer, source_docs)."""
    local_retriever = get_retriever(k=k)
    docs = local_retriever.invoke(question)
    context = format_docs(docs)
    answer = (rag_prompt | get_llm() | StrOutputParser()).invoke(
        {"context": context, "question": question}
    )
    return answer, docs
