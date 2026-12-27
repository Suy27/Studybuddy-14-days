# Studybuddy-14-days
Daily notes and builds for the 14 Days AI Agents Challenge (IDC x Codebasics)

## StudyBuddy v0.1 (Streamlit Web App) Day- 7

![StudyBuddy v0.1 Screenshot](assets/studybuddy_v0.1.png)

### Features
- **Chat with Memory:** Uses `st.session_state` + Day 6 `chat()` with persona and configurable history trimming.
- **Explain Tool:** Sidebar `Explain` button runs the Day 4 two-step `study_chain` for any topic and level (`school`, `college`, `professional`).
- **Flashcards Tool:** Sidebar `Flashcards` button runs the Day 5 `make_flashcards()` Pydantic chain and renders each card inside a collapsible `st.expander`.

### Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
