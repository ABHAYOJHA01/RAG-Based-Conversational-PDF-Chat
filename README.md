# 📄 RAG-Based Conversational PDF Chatbot

An AI-powered document question-answering application that allows users to upload PDF documents and interact with them using natural language.

This project uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from uploaded documents and generate accurate, context-aware answers using Large Language Models.

---

# 🌐 Live Demo

Try the deployed application:

https://rag-based-conversational-pdf-chatbot-u8tsi4iv9sqm7ubdm7mopv.streamlit.app/

---

# 🚀 Features

- 📂 Upload one or multiple PDF documents
- 💬 Conversational AI with chat history
- 🔍 Retrieval-Augmented Generation (RAG)
- 🧠 Semantic search using vector embeddings
- ✂️ Automatic document chunking
- 📚 Context-aware answers from uploaded PDFs
- ⚡ Fast response generation using Groq LLM
- 🤖 Hugging Face sentence embeddings
- 🗂️ Vector storage using ChromaDB
- 🔎 Similarity-based document retrieval
- 💻 Modern Streamlit user interface
- 📄 Source document references
- 🧠 History-aware question answering

---

# 🏗️ Project Architecture

The application follows a complete **RAG pipeline**:

```
                 User
                  |
                  |
          Upload PDF Documents
                  |
                  ↓
          PDF Document Loader
                  |
                  ↓
           Text Extraction
                  |
                  ↓
        Text Chunking / Splitting
                  |
                  ↓
       Hugging Face Embedding Model
                  |
                  ↓
             ChromaDB
        (Vector Database Storage)
                  |
                  ↓
              Retriever
                  |
                  ↓
      History Aware Retriever
                  |
                  ↓
          Groq LLM (Llama 3.1)
                  |
                  ↓
          Contextual AI Response
```

---

# 🛠️ Tech Stack

## Programming Language

- Python

## Frontend

- Streamlit

## AI / LLM

- Groq API
- Llama 3.1 Model

## Frameworks

- LangChain

## Embeddings

- Hugging Face Embeddings
- Sentence Transformers

## Vector Database

- ChromaDB

## Document Processing

- PyPDF
- PyPDFLoader
- Recursive Character Text Splitter

## Deployment

- Streamlit Community Cloud

---

# 📂 Project Structure

```
RAG-Based-Conversational-PDF-Chatbot
│
├── app.py                       # Main Streamlit application
│
├── requirements.txt             # Python dependencies
│
├── README.md                    # Project documentation
│
├── .gitignore                   # Ignored files
│
└── assets
    │
    ├── Home.png                 # Application screenshot
    │
    └── Response.png             # Chat response screenshot
```

---

# ⚙️ Installation and Setup

## 1. Clone Repository

```bash
git clone https://github.com/shubh-888/RAG-Based-Conversational-PDF-Chatbot.git
```

Navigate into the project:

```bash
cd RAG-Based-Conversational-PDF-Chatbot
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv .venv
```

Activate environment:

```bash
.venv\Scripts\activate
```

---

## 3. Install Dependencies

Install required Python packages:

```bash
pip install -r requirements.txt
```

---

# 🔑 API Configuration

Create a secrets file:

```
.streamlit/secrets.toml
```

Add your API keys:

```toml
HF_TOKEN="YOUR_HUGGINGFACE_TOKEN"

GROQ_API_KEY="YOUR_GROQ_API_KEY"
```

### Required APIs

- Hugging Face Token
- Groq API Key

---

# ▶️ Run Application

Start Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser:

```
http://localhost:8501
```

---

# 📸 Application Preview


## 🏠 Home Page

<p align="center">
<img src="assets/Home.png" width="900">
</p>


---

## 💬 AI Response

<p align="center">
<img src="assets/Response.png" width="900">
</p>


---

# 🔄 How It Works

## Step 1: Upload Documents

Users upload one or multiple PDF files through the Streamlit interface.

---

## Step 2: PDF Processing

The uploaded documents are loaded using:

```
PyPDFLoader
```

The extracted text is processed for further steps.

---

## Step 3: Text Chunking

Large documents are divided into smaller chunks using:

```
RecursiveCharacterTextSplitter
```

This improves retrieval accuracy and helps the LLM process relevant information efficiently.

---

## Step 4: Generate Embeddings

Each document chunk is converted into numerical vectors using:

```
Hugging Face Embeddings
```

These vectors represent the semantic meaning of the text.

---

## Step 5: Store Embeddings

The generated embeddings are stored inside:

```
ChromaDB
```

which works as a vector database.

---

## Step 6: Retrieve Relevant Context

When a user asks a question:

1. The query is converted into embeddings.
2. Similar document chunks are retrieved.
3. Relevant context is provided to the LLM.

---

## Step 7: Generate Answer

The Groq LLM:

```
Llama 3.1
```

generates the final response using retrieved PDF context.

---

## Step 8: Maintain Conversation

Chat history is stored using LangChain memory, allowing follow-up questions.

Example:

```
User:
Explain the first chapter

AI:
Provides explanation

User:
Explain it with examples

AI:
Uses previous context
```

---

# 🎯 Why RAG?

Traditional LLM applications may:

- Generate incorrect information
- Lack access to private documents
- Produce hallucinated answers


RAG improves reliability by:

- Retrieving relevant information from documents
- Providing document context to the LLM
- Reducing hallucination
- Generating document-specific answers

---

# 💡 Future Improvements

- 🔐 User authentication system
- ☁️ AWS deployment
- 📄 Automatic PDF summarization
- 🎤 Voice-based interaction
- 📥 Export chat history
- 🌙 Advanced dark mode
- 🔎 Better source citation
- 🗃️ Support for multiple vector databases
- 📊 Analytics dashboard

---

# 👨‍💻 Author

## Shubham Maddhesiya

GitHub:

https://github.com/shubh-888


LinkedIn:

https://www.linkedin.com/in/shubham-maddhesiya-bb0031314/

---

# ⭐ Support

If you found this project useful, consider giving this repository a ⭐ on GitHub.
