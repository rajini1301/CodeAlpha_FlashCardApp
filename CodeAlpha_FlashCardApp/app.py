import streamlit as st

st.title("📚 Flashcard Quiz App")

# Flashcards list
flashcards = [
    {"question": "What is the capital of India?", "answer": "New Delhi"},
    {"question": "What is 5 + 3?", "answer": "8"},
    {"question": "Who developed Python?", "answer": "Guido van Rossum"},
    {"question": "What is the largest planet?", "answer": "Jupiter"}
]

# Initialize session state
if "index" not in st.session_state:
    st.session_state.index = 0

card = flashcards[st.session_state.index]

st.subheader("Question:")
st.write(card["question"])

if st.button("Show Answer"):
    st.success(card["answer"])

col1, col2 = st.columns(2)

with col1:
    if st.button("Previous"):
        if st.session_state.index > 0:
            st.session_state.index -= 1

with col2:
    if st.button("Next"):
        if st.session_state.index < len(flashcards) - 1:
            st.session_state.index += 1
