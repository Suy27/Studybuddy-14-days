import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage
from studybuddy.chains import make_flashcards, study_chain, summarise_map_reduce
from studybuddy.chat import chat, new_history
from studybuddy.loaders import load_all
from studybuddy.rag import ask_notes

st.set_page_config(page_title="StudyBuddy v0.2", page_icon="📚", layout="wide")
st.title("📚 StudyBuddy v0.2")
st.caption("Your AI study companion — Chat, Ask My Notes (RAG), Explain, Flashcards & Notes Summary.")

# --- Initialize session state ---
if "history" not in st.session_state:
    st.session_state.history = new_history()
if "rag_history" not in st.session_state:
    st.session_state.rag_history = []
if "explain_output" not in st.session_state:
    st.session_state.explain_output = None
if "flashcards" not in st.session_state:
    st.session_state.flashcards = None
if "last_topic" not in st.session_state:
    st.session_state.last_topic = ""
if "notes_summary" not in st.session_state:
    st.session_state.notes_summary = None

# --- Sidebar: Mode + Study Tools ---
with st.sidebar:
    st.header("🧭 Mode")
    mode = st.radio(
        "Choose how to interact:",
        ["Chat", "Ask my notes (RAG)"],
        index=1,
    )

    st.divider()
    st.header("🛠️ Study Tools")
    topic = st.text_input("Topic", placeholder="e.g., DAX, star schema, grammar")
    level = st.selectbox("Level (for Explain)", ["school", "college", "professional"], index=1)

    col1, col2 = st.columns(2)
    with col1:
        explain_clicked = st.button("Explain", use_container_width=True)
    with col2:
        cards_clicked = st.button("Flashcards", use_container_width=True)

    summarise_clicked = st.button("Summarise my notes", use_container_width=True)

    st.divider()
    if mode == "Chat":
        max_messages = st.slider("History trim limit (messages)", min_value=4, max_value=20, value=10, step=2)
    else:
        top_k = st.slider("Chunks to retrieve (k)", min_value=2, max_value=8, value=4, step=1)

    if st.button("Clear Current View", use_container_width=True):
        st.session_state.history = new_history()
        st.session_state.rag_history = []
        st.session_state.explain_output = None
        st.session_state.flashcards = None
        st.session_state.notes_summary = None
        st.rerun()

# --- Handle sidebar button clicks ---
if explain_clicked:
    if not topic.strip():
        st.sidebar.warning("Enter a topic first.")
    else:
        with st.spinner(f"Explaining '{topic}' at {level} level..."):
            st.session_state.explain_output = study_chain.invoke({"level": level, "topic": topic.strip()})
            st.session_state.last_topic = topic.strip()

if cards_clicked:
    if not topic.strip():
        st.sidebar.warning("Enter a topic first.")
    else:
        with st.spinner(f"Generating flashcards for '{topic}'..."):
            st.session_state.flashcards = make_flashcards(topic.strip(), count=5)
            st.session_state.last_topic = topic.strip()

if summarise_clicked:
    with st.spinner("Loading documents from data/ and summarising..."):
        docs = load_all("data")
        st.session_state.notes_summary = (len(docs), summarise_map_reduce(docs))

# --- Render sidebar tool outputs above chat ---
if st.session_state.notes_summary:
    doc_count, summary_text = st.session_state.notes_summary
    with st.expander(f"📄 Summary of my notes ({doc_count} docs loaded)", expanded=True):
        st.markdown(summary_text)

if st.session_state.explain_output:
    with st.expander(f"📝 Revision Points: {st.session_state.last_topic}", expanded=True):
        st.markdown(st.session_state.explain_output)

if st.session_state.flashcards:
    st.subheader(f"🃏 Flashcards: {st.session_state.flashcards.topic}")
    for i, card in enumerate(st.session_state.flashcards.cards, start=1):
        with st.expander(f"Card {i}: {card.question}"):
            st.write(card.answer)
    st.divider()

# --- Main Area: Chat vs Ask my notes (RAG) ---
if mode == "Chat":
    for msg in st.session_state.history[1:]:
        if isinstance(msg, HumanMessage):
            st.chat_message("user").write(msg.content)
        elif isinstance(msg, AIMessage):
            st.chat_message("assistant").write(msg.content)

    if prompt := st.chat_input("Ask StudyBuddy anything you are studying..."):
        st.chat_message("user").write(prompt)
        with st.spinner("Thinking..."):
            reply, updated_history = chat(
                st.session_state.history,
                prompt,
                max_messages=max_messages,
            )
        st.session_state.history = updated_history
        st.chat_message("assistant").write(reply.content)

else:
    for item in st.session_state.rag_history:
        st.chat_message("user").write(item["question"])
        with st.chat_message("assistant"):
            st.markdown(item["answer"])
            with st.expander(f"🔎 Sources retrieved ({len(item['sources'])} chunks)"):
                for idx, doc in enumerate(item["sources"], start=1):
                    src = doc.metadata.get("source", "unknown")
                    pg = doc.metadata.get("page", "-")
                    st.markdown(f"**[{idx}] `{src}` (p.{pg})**")
                    st.caption(doc.page_content[:400] + ("..." if len(doc.page_content) > 400 else ""))

    if question := st.chat_input("Ask a question grounded in your data/ notes..."):
        st.chat_message("user").write(question)
        with st.spinner("Searching notes and generating grounded answer..."):
            answer, source_docs = ask_notes(question, k=top_k)

        st.session_state.rag_history.append({
            "question": question,
            "answer": answer,
            "sources": source_docs,
        })

        with st.chat_message("assistant"):
            st.markdown(answer)
            with st.expander(f"🔎 Sources retrieved ({len(source_docs)} chunks)"):
                for idx, doc in enumerate(source_docs, start=1):
                    src = doc.metadata.get("source", "unknown")
                    pg = doc.metadata.get("page", "-")
                    st.markdown(f"**[{idx}] `{src}` (p.{pg})**")
                    st.caption(doc.page_content[:400] + ("..." if len(doc.page_content) > 400 else ""))
