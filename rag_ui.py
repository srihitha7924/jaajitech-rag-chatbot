import streamlit as st
from rag_chatbot import build_qa_chain  # Import your RAG setup
import os

# Set up Streamlit page
st.set_page_config(page_title="📚 RAG Chatbot", layout="centered")
st.title("💬 RAG Chatbot - JaajiTech Data")

# Initialize QA Chain
if "qa" not in st.session_state:
    st.session_state.qa = build_qa_chain()

# Initialize chat history
if "history" not in st.session_state:
    st.session_state.history = []

# User input
user_input = st.text_input("🙋 Type your question (or type 'q' to quit):", key="input")

if st.button("Send") and user_input:
    if user_input.lower().strip() == "q":
        st.success("👋 Chat ended. Refresh to start a new session.")
    else:
        # Append user message
        st.session_state.history.append(("User", user_input))

        # Get bot response
        with st.spinner("🤔 Thinking..."):
            result = st.session_state.qa.invoke({"query": user_input})
            answer = result.get("result", "🤖 No answer found.")
            st.session_state.history.append(("Bot", answer))

# Display chat history
for role, msg in st.session_state.history:
    if role == "User":
        st.markdown(f"**🙋 You:** {msg}")
    else:
        st.markdown(f"**🤖 Bot:** {msg}")
