# 📄 RAG-Based Conversational PDF Chatbot

An AI-powered document question-answering application that enables users to upload PDF files and interact with them using natural language. The application leverages Retrieval-Augmented Generation (RAG) to provide accurate, context-aware answers from uploaded documents.

---

## 🚀 Features

- 📂 Upload one or multiple PDF documents
- 💬 Conversational AI with chat history
- 🔍 Retrieval-Augmented Generation (RAG)
- 🧠 Semantic search using vector embeddings
- 📑 Automatic document chunking
- ⚡ Fast responses powered by Groq LLM
- 🤖 Hugging Face Embeddings
- 💻 Modern Streamlit Web Interface
- 📚 Context-aware answers from uploaded PDFs

---

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- ChromaDB
- Hugging Face Embeddings
- Groq API
- PyMuPDF
- PyPDF
- Sentence Transformers

---

## 📂 Project Structure

```
RAG-Based-Conversational-PDF-Chatbot
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit
│   └── secrets.toml
└── assets
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/ABHAYOJHA01/RAG-Based-Conversational-PDF-Chatbot.git
```

```bash
cd RAG-Based-Conversational-PDF-Chatbot
```

---

### 2️⃣ Create Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Configure Secrets

Create

```
.streamlit/secrets.toml
```

Add your Hugging Face token

```toml
HF_TOKEN="YOUR_HUGGINGFACE_TOKEN"
```

---

### 5️⃣ Run Application

```bash
streamlit run app.py
```

---

## 📸 Application Preview

## 📸 Application Preview

### 🏠 Home Page

<p align="center">
  <img src="assets/Home.png" alt="Home Page" width="900"/>
</p>

---

### 💬 AI Response

<p align="center">
  <img src="assets/Response.png" alt="AI Response" width="900"/>
</p>

---

## 🎯 How It Works

1. Upload one or multiple PDF files.
2. Documents are parsed using PyPDFLoader.
3. Text is split into smaller chunks.
4. Chunks are converted into embeddings.
5. Embeddings are stored in ChromaDB.
6. User questions retrieve the most relevant chunks.
7. Groq LLM generates context-aware answers.
8. Chat history is maintained for conversational interactions.

---

## 💡 Future Improvements

- Multiple Vector Database Support
- User Authentication
- PDF Summarization
- Source Citation
- Voice-based Queries
- Chat Export
- Dark/Light Theme
- Cloud Deployment

---

## 👨‍💻 Author

**Abhay Ojha**

- GitHub: https://github.com/ABHAYOJHA01
- LinkedIn: *(Add your LinkedIn profile here)*

---

## ⭐ If you found this project useful

Please consider giving this repository a ⭐ on GitHub.
