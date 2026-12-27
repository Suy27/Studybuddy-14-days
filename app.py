import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage
from studybuddy.chains import make_flashcards, study_chain
from studybuddy.chat import chat, new_history

st.set_page_config(page_title="StudyBuddy v0.1", page_icon="📚", layout="wide")
st.title("📚 StudyBuddy v0.1")
st.caption("Your AI study companion — Chat, Explain & Flashcards powered by LangChain.")

# --- Initialize session state ---
if "history" not in st.session_state:
    st.session_state.history = new_history()
if "explain_output" not in st.session_state:
    st.session_state.explain_output = None
if "flashcards" not in st.session_state:
    st.session_state.flashcards = None
if "last_topic" not in st.session_state:
    st.session_state.last_topic = ""

# --- Sidebar: Explain & Flashcards ---
with st.sidebar:
    st.header("🛠️ Study Tools")
    topic = st.text_input("Topic", placeholder="e.g., prompt templates, mean, Hiragana")
    level = st.selectbox("Level (for Explain)", ["school", "college", "professional"], index=1)

    col1, col2 = st.columns(2)
    with col1:
        explain_clicked = st.button("Explain", use_container_width=True)
    with col2:
        cards_clicked = st.button("Flashcards", use_container_width=True)

    st.divider()
    max_messages = st.slider("History trim limit (messages)", min_value=4, max_value=20, value=10, step=2)
    if st.button("Clear Chat", use_container_width=True):
        st.session_state.history = new_history()
        st.session_state.explain_output = None
        st.session_state.flashcards = None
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

# --- Render sidebar tool outputs above chat (persisted in session_state) ---
if st.session_state.explain_output:
    with st.expander(f"📝 Revision Points: {st.session_state.last_topic}", expanded=True):
        st.markdown(st.session_state.explain_output)

if st.session_state.flashcards:
    st.subheader(f"🃏 Flashcards: {st.session_state.flashcards.topic}")
    for i, card in enumerate(st.session_state.flashcards.cards, start=1):
        with st.expander(f"Card {i}: {card.question}"):
            st.write(card.answer)
    st.divider()

# --- Render existing chat history (skip index 0 SystemMessage) ---
for msg in st.session_state.history[1:]:
    if isinstance(msg, HumanMessage):
        st.chat_message("user").write(msg.content)
    elif isinstance(msg, AIMessage):
        st.chat_message("assistant").write(msg.content)

# --- Chat input ---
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
