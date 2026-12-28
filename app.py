import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage
from studybuddy.chains import make_flashcards, study_chain, summarise_map_reduce, make_quiz
from studybuddy.chat import chat, new_history
from studybuddy.loaders import load_all

st.set_page_config(page_title="StudyBuddy v0.1", page_icon="📚", layout="wide")
st.title("📚 StudyBuddy v0.1")
st.caption("Your AI study companion — Chat, Explain, Flashcards & Notes Summary powered by LangChain.")

# --- Initialize session state ---
if "history" not in st.session_state:
    st.session_state.history = new_history()
if "explain_output" not in st.session_state:
    st.session_state.explain_output = None
if "flashcards" not in st.session_state:
    st.session_state.flashcards = None
if "last_topic" not in st.session_state:
    st.session_state.last_topic = ""
if "notes_summary" not in st.session_state:
    st.session_state.notes_summary = None
if "quiz" not in st.session_state:
    st.session_state.quiz = None
if "quiz" not in st.session_state:
    st.session_state.quiz = None
if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False


# --- Sidebar: Explain, Flashcards & Summarise Notes ---
with st.sidebar:
    st.header("🛠️ Study Tools")
    topic = st.text_input("Topic", placeholder="e.g., prompt templates, mean, Hiragana")
    level = st.selectbox("Level (for Explain)", ["school", "college", "professional"], index=1)
    

    col1, col2 = st.columns(2)
    with col1:
        explain_clicked = st.button("Explain", use_container_width=True)
    with col2:
        cards_clicked = st.button("Flashcards", use_container_width=True)

    summarise_clicked = st.button("Summarise my notes", use_container_width=True)
    quiz_clicked = st.button("Generate 5-Q Quiz", use_container_width=True)


    st.divider()
    max_messages = st.slider("History trim limit (messages)", min_value=4, max_value=20, value=10, step=2)
    if st.button("Clear Chat", use_container_width=True):
        st.session_state.history = new_history()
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

if quiz_clicked:
    if not topic.strip():
        st.sidebar.warning("Enter a topic first.")
    else:
        with st.spinner("Generating 5 quiz questions..."):
            st.session_state.quiz = make_quiz(topic, count=5)
            st.session_state.quiz_submitted = False
            for i in range(5):
                st.session_state.pop(f"quiz_q_{i}", None)




# --- Render sidebar tool outputs above chat (persisted in session_state) ---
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

if st.session_state.quiz:
    labels = ["A", "B", "C", "D"]
    with st.expander(f"📝 Quiz: {st.session_state.quiz.topic}", expanded=True):
        with st.form("quiz_form"):
            user_choices = []
            for i, q in enumerate(st.session_state.quiz.questions):
                display_options = [f"{labels[idx]}. {opt}" for idx, opt in enumerate(q.options)]
                choice = st.radio(
                    f"**{i + 1}. {q.question}**",
                    options=range(len(q.options)),
                    format_func=lambda idx, opts=display_options: opts[idx],
                    index=None,
                    key=f"quiz_q_{i}",
                )
                user_choices.append(choice)

            submitted = st.form_submit_button("Check Answers")

        if submitted:
            st.session_state.quiz_submitted = True

        if st.session_state.quiz_submitted:
            score = 0
            st.divider()
            for i, q in enumerate(st.session_state.quiz.questions):
                picked = user_choices[i]
                correct_text = f"{labels[q.correct_index]}. {q.options[q.correct_index]}"
                if picked is None:
                    st.warning(f"Q{i + 1}: Not answered — Correct answer: **{correct_text}**")
                elif picked == q.correct_index:
                    score += 1
                    st.success(f"Q{i + 1}: Correct! (**{correct_text}**)")
                else:
                    picked_text = f"{labels[picked]}. {q.options[picked]}"
                    st.error(f"Q{i + 1}: You picked **{picked_text}** — Correct: **{correct_text}**")

            st.info(f"**Final Score: {score} / {len(st.session_state.quiz.questions)}**")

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
