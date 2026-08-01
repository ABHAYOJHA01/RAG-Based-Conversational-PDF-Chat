# 📄 RAG-Based Conversational PDF Chat Assistant

<p align="center">

![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge)
![LangChain](https://img.shields.io/badge/LangChain-RAG-green?style=for-the-badge)
![ChromaDB](https://img.shields.io/badge/VectorDB-Chroma-orange?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-Llama%203.1-purple?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

</p>

---

# 🚀 Overview

An AI-powered **Conversational PDF Chatbot** built using **Retrieval-Augmented Generation (RAG)**.

Users can upload one or multiple PDF documents and ask questions in natural language. The chatbot retrieves the most relevant information from the uploaded documents using semantic search and generates accurate answers with **Groq's Llama 3.1** model.

---

# 🌟 Features

- 📂 Upload multiple PDF files
- 💬 Conversational AI
- 🧠 Retrieval-Augmented Generation (RAG)
- 🔍 Semantic Search
- 📚 ChromaDB Vector Database
- 🤖 Hugging Face Embeddings
- ⚡ Groq Llama 3.1
- 📄 Source References
- 🔄 Conversation Memory
- 🎨 Modern Streamlit UI
- 📑 Automatic Text Chunking
- 📖 Multi-document Question Answering

---

# 🏗️ Architecture

```
                User
                  │
                  ▼
          Upload PDF Files
                  │
                  ▼
          PyPDF Document Loader
                  │
                  ▼
         Text Chunking (LangChain)
                  │
                  ▼
      Hugging Face Embeddings
                  │
                  ▼
          Chroma Vector Database
                  │
                  ▼
         Similarity Search
                  │
                  ▼
    History Aware Retriever
                  │
                  ▼
      Groq Llama 3.1 LLM
                  │
                  ▼
        AI Generated Answer
```

---

# 🛠 Tech Stack

## Language

- Python

## Frontend

- Streamlit

## AI Framework

- LangChain

## LLM

- Groq API
- Llama 3.1

## Embeddings

- Hugging Face Embeddings
- Sentence Transformers

## Vector Database

- ChromaDB

## Document Loader

- PyPDFLoader

## Deployment

- Streamlit Community Cloud

---

# 📂 Project Structure

```
RAG-Based-Conversational-PDF-Chat
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit
│     └── secrets.toml
│
└── assets
      ├── Home.png
      └── Response.png
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/ABHAYOJHA01/RAG-Based-Conversational-PDF-Chat.git
```

Move into the project

```bash
cd RAG-Based-Conversational-PDF-Chat
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Configure API Keys

Create

```
.streamlit/secrets.toml
```

Add

```toml
HF_TOKEN="YOUR_HUGGINGFACE_TOKEN"

GROQ_API_KEY="YOUR_GROQ_API_KEY"
```

---

# ▶️ Run

```bash
streamlit run app.py
```

Open

```
http://localhost:8501
```

---

# 📸 Screenshots

## Home Page

```
assets/Home.png
```

## AI Response

```
assets/Response.png
```

---

# 🔄 Workflow

### 1️⃣ Upload PDFs

↓

### 2️⃣ Extract Text

↓

### 3️⃣ Split into Chunks

↓

### 4️⃣ Generate Embeddings

↓

### 5️⃣ Store in ChromaDB

↓

### 6️⃣ Retrieve Relevant Context

↓

### 7️⃣ Generate AI Response

↓

### 8️⃣ Maintain Conversation History

---

# 💡 Why RAG?

Traditional LLMs may hallucinate or lack access to private documents.

This project improves accuracy by:

- Retrieving relevant document chunks
- Providing context to the LLM
- Reducing hallucinations
- Answering only from uploaded PDFs

---

# 🚀 Skills Demonstrated

- Retrieval-Augmented Generation (RAG)
- LangChain
- Prompt Engineering
- Semantic Search
- ChromaDB
- Hugging Face Embeddings
- Groq API Integration
- Streamlit Development
- Conversational AI
- Vector Databases
- Large Language Models (LLMs)

---

# 🔮 Future Improvements

- 🔐 Authentication
- 📄 PDF Summarization
- 🎤 Voice Chat
- 🌙 Dark Mode
- 📥 Export Chat
- 📊 Analytics Dashboard
- ☁️ AWS Deployment
- 🔍 Hybrid Search (BM25 + Vector Search)
- 📑 OCR Support for Scanned PDFs

---

# 📈 Resume Highlights

- Built an AI-powered Conversational PDF Assistant using Retrieval-Augmented Generation (RAG).
- Integrated LangChain, ChromaDB, Hugging Face Embeddings, and Groq Llama 3.1.
- Enabled semantic document retrieval and context-aware conversations.
- Developed a responsive Streamlit interface supporting multiple PDF uploads.

---

# 👨‍💻 Author

## Abhay Ojha

**B.Tech – Information Technology**

GL Bajaj Institute of Technology and Management

### GitHub

https://github.com/ABHAYOJHA01



# ⭐ Support

If you found this project useful, please give it a ⭐ on GitHub!

Happy Coding! 🚀
