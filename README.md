Love it — this is the final professional touch 💼🚀
Here is a **ready-to-use README.md** for your GitHub repo **`resume-rag-chatbot`**.

You can copy–paste this directly into `README.md`.

---

# 📄 Resume RAG Chatbot

**An AI-powered Resume Assistant using Retrieval Augmented Generation (RAG)**

---

## 🚀 Overview

This project is an **AI-powered chatbot** that reads a resume (PDF) and answers questions like an HR or interviewer.
It uses **Retrieval Augmented Generation (RAG)** so that answers are generated **only from the resume**, not from general knowledge.

The system runs **100% locally** using **Ollama**, so it is **free, private, and offline**.

---

## 🎯 Features

* 📄 Upload or use a resume (PDF)
* 💬 WhatsApp-style chat interface
* 🤖 Ask questions like:

  * “What are my skills?”
  * “What projects have I done?”
  * “What is my experience?”
* 🧠 AI answers only from the resume
* 🔐 Fully private — no OpenAI, no cloud APIs

---

## 🧩 Tech Stack

| Component  | Technology                    |
| ---------- | ----------------------------- |
| LLM        | **Qwen 2.5 (Ollama)**         |
| Embeddings | **Nomic Embed Text (Ollama)** |
| Vector DB  | **FAISS**                     |
| Framework  | **LangChain (LCEL)**          |
| Backend    | **Python**                    |
| UI         | **Streamlit**                 |

---

## 🏗️ Architecture

```
Resume (PDF)
     ↓
Text Splitter
     ↓
Embeddings (Nomic)
     ↓
FAISS Vector Database
     ↓
Retriever
     ↓
Qwen LLM (Ollama)
     ↓
Chat UI (Streamlit)
```

---

## 📁 Project Structure

```
resume-rag-chatbot/
│
├── data/
│   └── resume.pdf
│
├── resume_index/
│   ├── index.faiss
│   └── index.pkl
│
├── vector_db.py
├── app.py
├── requirements.txt
├── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Install Ollama

Download from:
[https://ollama.com](https://ollama.com)

Run:

```bash
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

---

### 2️⃣ Create Virtual Environment

```bash
python3 -m venv env
source env/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
pip install langchain-ollama langchain-text-splitters
```

---

### 4️⃣ Add Resume

Place your resume here:

```
data/resume.pdf
```

---

### 5️⃣ Build Vector Database

```bash
python3 vector_db.py
```

---

### 6️⃣ Run the Chatbot

```bash
streamlit run app.py
```

Open browser at:

```
http://localhost:8501
```

---

## 💡 Example Questions

* “Summarize my profile”
* “What skills do I have?”
* “What projects have I worked on?”
* “What internships have I done?”
* “Am I suitable for an AI Engineer role?”

---

## 🎥 Demo

Check the LinkedIn post for a working demo video.
https://www.linkedin.com/posts/vulapu-chandrika-689061291_ai-machinelearning-rag-activity-7423641611143847936-3j56?utm_source=share&utm_medium=member_desktop&rcm=ACoAAEaqQIkBSeo205vjkvJL6l19quFBbdSHZQg

---

## 🧠 What I Learned

* How **RAG** works in real-world applications
* How to build **private, offline AI assistants**
* How **vector search + LLMs** create document-based AI

---



## ⭐ If you like this project

Give it a star ⭐ and feel free to fork it!

