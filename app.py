import streamlit as st
from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

st.set_page_config(page_title="Resume AI Chatbot", layout="centered")
st.title("💬 Resume AI Assistant")

# Load vector DB
embeddings = OllamaEmbeddings(model="nomic-embed-text")
db = FAISS.load_local("resume_index", embeddings, allow_dangerous_deserialization=True)
retriever = db.as_retriever()

# LLM
llm = OllamaLLM(model="qwen2.5:3b")

# Prompt
prompt = ChatPromptTemplate.from_template("""
You are an HR assistant. Answer ONLY using the resume.

Resume:
{context}

Question:
{question}
""")

rag_chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | llm
)

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display messages
for msg in st.session_state.messages:
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.markdown(msg["content"])
    else:
        with st.chat_message("assistant"):
            st.markdown(msg["content"])

# Input box
user_input = st.chat_input("Ask about your resume...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Get response
    response = rag_chain.invoke(user_input)

    # Show bot response
    st.session_state.messages.append({"role": "assistant", "content": response})

    # Refresh
    st.rerun()
