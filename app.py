# pyright: reportMissingImports=false

import streamlit as st
import os
import tempfile


# ===============================
# LANGCHAIN IMPORTS
# ===============================

from langchain_classic.chains import (
    create_history_aware_retriever,
    create_retrieval_chain
)

from langchain_classic.chains.combine_documents import (
    create_stuff_documents_chain
)

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from langchain_core.runnables.history import (
    RunnableWithMessageHistory
)

from langchain_core.chat_history import (
    InMemoryChatMessageHistory
)

from langchain_community.document_loaders import (
    PyPDFLoader
)

from langchain_chroma import Chroma

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from langchain_huggingface import (
    HuggingFaceEmbeddings
)

from langchain_groq import (
    ChatGroq
)



# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="PDF AI Assistant",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)



# =====================================================
# GLOBAL CSS
# =====================================================

st.markdown("""

<style>


@import url(
'https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap'
);


*{

font-family:'Inter',sans-serif;

}



/* Hide Streamlit */

#MainMenu{

visibility:hidden;

}


footer{

visibility:hidden;

}


header{

visibility:hidden;

}



/* Background */

.stApp{

background:#F4F7FB;

}



/* Container */

.block-container{

max-width:1450px;

padding-top:1.5rem;

padding-left:2rem;

padding-right:2rem;

}



/* Sidebar */

section[data-testid="stSidebar"]{

background:white;

border-right:1px solid #E5E7EB;

}



/* Hero */

.hero{

background:
linear-gradient(
135deg,
#2563EB,
#4F46E5
);

padding:45px;

border-radius:25px;

color:white;

margin-bottom:25px;

box-shadow:
0 20px 40px rgba(37,99,235,.25);

}



.hero h1{

font-size:42px;

font-weight:700;

margin-bottom:10px;

}



.hero p{

font-size:18px;

opacity:.9;

}



/* Cards */

.metric{

background:white;

padding:22px;

border-radius:18px;

text-align:center;

border:1px solid #E5E7EB;

box-shadow:
0 10px 25px rgba(0,0,0,.05);

transition:.3s;

}



.metric:hover{

transform:translateY(-5px);

box-shadow:
0 20px 35px rgba(0,0,0,.12);

}



.metric h2{

margin:0;

font-size:34px;

color:#2563EB;

}



.metric p{

color:#64748B;

margin-top:8px;

}



/* Upload Box */

[data-testid="stFileUploader"]{

border:2px dashed #2563EB;

border-radius:18px;

padding:15px;

background:#FAFBFF;

}



/* Chat */

[data-testid="stChatInput"]{

border-radius:18px;

}



/* Buttons */

.stButton button{

background:#2563EB;

color:white;

border:none;

border-radius:12px;

padding:10px 15px;

font-weight:600;

}



.stButton button:hover{

background:#1D4ED8;

}



/* Scroll */

::-webkit-scrollbar{

width:8px;

}


::-webkit-scrollbar-thumb{

background:#CBD5E1;

border-radius:20px;

}

/* ==========================================
   FIX TEXT COLOR
========================================== */

html,
body,
.stApp,
.stMarkdown,
.stText,
.stCaption,
p,
span,
label,
li,
ul,
ol,
h1,
h2,
h3,
h4,
h5,
h6 {
    color: #1F2937 !important;
}

/* Chat message */
[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    color: #1F2937 !important;
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 12px;
    border: 1px solid #E5E7EB;
}

[data-testid="stChatMessage"] * {
    color: #1F2937 !important;
}

/* Chat input */
[data-testid="stChatInput"] textarea {
    color: #1F2937 !important;
    background: white !important;
}

/* Source cards */
[data-testid="stVerticalBlock"] {
    color: #1F2937 !important;
}

/* Info / Warning / Success */
[data-testid="stAlert"] {
    color: #1F2937 !important;
}

/* Sidebar */
section[data-testid="stSidebar"] * {
    color: #1F2937 !important;
}

/* Keep hero text white */
.hero,
.hero h1,
.hero p {
    color: white !important;
}
</style>

""",
unsafe_allow_html=True
)



# =====================================================
# LOAD API KEYS
# =====================================================


HF_TOKEN = st.secrets["HF_TOKEN"]

GROQ_API_KEY = st.secrets["GROQ_API_KEY"]


os.environ["HUGGINGFACEHUB_API_TOKEN"] = HF_TOKEN




# =====================================================
# LOAD EMBEDDINGS
# =====================================================


@st.cache_resource
def load_embeddings():


    return HuggingFaceEmbeddings(

        model_name="all-MiniLM-L6-v2"

    )



embeddings = load_embeddings()




# =====================================================
# LOAD LLM
# =====================================================


@st.cache_resource
def load_llm():


    return ChatGroq(

        groq_api_key=GROQ_API_KEY,

        model_name="llama-3.1-8b-instant",

        temperature=0

    )



llm = load_llm()





# =====================================================
# HERO SECTION
# =====================================================


st.markdown("""

<div class="hero">

<h1>
📄 PDF AI Assistant
</h1>


<p>
Upload multiple PDF documents and chat with them using
AI powered RAG.
<br>
Fast • Accurate • Context Aware
</p>


</div>

""",
unsafe_allow_html=True
)




# =====================================================
# DASHBOARD CARDS
# =====================================================


c1,c2,c3,c4 = st.columns(4)


with c1:

    st.markdown("""

    <div class="metric">

    <h2>∞</h2>

    <p>Questions</p>

    </div>

    """,
    unsafe_allow_html=True)



with c2:

    st.markdown("""

    <div class="metric">

    <h2>AI</h2>

    <p>Llama 3.1</p>

    </div>

    """,
    unsafe_allow_html=True)



with c3:

    st.markdown("""

    <div class="metric">

    <h2>RAG</h2>

    <p>Semantic Search</p>

    </div>

    """,
    unsafe_allow_html=True)



with c4:

    st.markdown("""

    <div class="metric">

    <h2>⚡</h2>

    <p>Groq Powered</p>

    </div>

    """,
    unsafe_allow_html=True)



st.write("")


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <h2>📄 PDF AI</h2>

    <p style="color:#64748B">
    Intelligent Document Assistant
    </p>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### 🆔 Workspace")

    session_id = st.text_input(
        "Session Name",
        value="default_session"
    )

    st.divider()

    st.markdown("### ⚙ Settings")

    show_sources = st.toggle(
        "Show Sources",
        value=True
    )

    st.caption("LangChain • Chroma • HuggingFace • Groq")
    # =====================================================
# PDF UPLOAD (MAIN PAGE)
# =====================================================

st.markdown("## 📂 Upload PDF Documents")

uploaded_files = st.file_uploader(
    "Drag & Drop PDF files here",
    type=["pdf"],
    accept_multiple_files=True,
    help="Upload one or more PDF documents."
)

if uploaded_files:

    st.success(f"✅ {len(uploaded_files)} PDF(s) uploaded successfully!")

    cols = st.columns(2)

    for i, pdf in enumerate(uploaded_files):
        with cols[i % 2]:
            st.info(f"📄 {pdf.name}")

else:
    st.warning("👆 Please upload one or more PDF files.")
    # =====================================================
# PDF PROCESSING + RAG PIPELINE
# =====================================================


if uploaded_files:


    documents = []


    with st.spinner("📖 Reading PDF documents..."):


        for uploaded_file in uploaded_files:


            with tempfile.NamedTemporaryFile(

                delete=False,

                suffix=".pdf"

            ) as temp_file:


                temp_file.write(
                    uploaded_file.getvalue()
                )


                temp_path = temp_file.name



            loader = PyPDFLoader(
                temp_path
            )


            docs = loader.load()


            documents.extend(docs)



            os.remove(
                temp_path
            )



    st.success(
        f"Loaded {len(documents)} pages"
    )



    # =================================================
    # TEXT SPLITTING
    # =================================================


    text_splitter = RecursiveCharacterTextSplitter(

        chunk_size=800,

        chunk_overlap=150

    )



    splits = text_splitter.split_documents(

        documents

    )



    st.info(
        f"Created {len(splits)} chunks"
    )




    # =================================================
    # VECTOR DATABASE
    # =================================================


    @st.cache_resource(show_spinner=False)
    def create_vectorstore(_splits):


        return Chroma.from_documents(

            documents=_splits,

            embedding=embeddings

        )



    vectorstore = create_vectorstore(
        splits
    )




    # =================================================
    # RETRIEVER
    # =================================================


    retriever = vectorstore.as_retriever(

        search_type="similarity",

        search_kwargs={

            "k":3

        }

    )




    # =================================================
    # HISTORY AWARE RETRIEVER PROMPT
    # =================================================


    contextualize_prompt = ChatPromptTemplate.from_messages(

        [

            (

                "system",

                """
                Given the chat history and the latest user question,
                convert the question into a standalone question.

                Do not answer the question.
                Only rewrite it if needed.

                Chat history:
                {chat_history}

                """

            ),


            MessagesPlaceholder(
                "chat_history"
            ),


            (

                "human",

                "{input}"

            )

        ]

    )





    # =================================================
    # CREATE HISTORY RETRIEVER
    # =================================================


    history_retriever = create_history_aware_retriever(

        llm,

        retriever,

        contextualize_prompt

    )






    # =================================================
    # PDF QA PROMPT
    # =================================================


    qa_prompt = ChatPromptTemplate.from_messages(

        [

            (

                "system",

                """

You are a PDF Question Answering Assistant.

Rules:

1. Answer only from the provided context.
2. Do not use outside knowledge.
3. Do not guess.
4. If information is missing reply:

"I cannot find this information in the PDF."

Context:

{context}

"""

            ),


            MessagesPlaceholder(
                "chat_history"
            ),



            (

                "human",

                "{input}"

            )

        ]

    )





    # =================================================
    # DOCUMENT CHAIN
    # =================================================


    document_chain = create_stuff_documents_chain(

        llm,

        qa_prompt

    )






    # =================================================
    # FINAL RAG CHAIN
    # =================================================


    rag_chain = create_retrieval_chain(

        history_retriever,

        document_chain

    )





    # =================================================
    # CHAT MEMORY
    # =================================================


    if "store" not in st.session_state:

        st.session_state.store = {}





    def get_session_history(session_id: str):


        if session_id not in st.session_state.store:


            st.session_state.store[session_id] = (

                InMemoryChatMessageHistory()

            )


        return st.session_state.store[session_id]







    # =================================================
    # CONVERSATIONAL RAG CHAIN
    # =================================================


    conversational_chain = RunnableWithMessageHistory(

        rag_chain,

        get_session_history,

        input_messages_key="input",

        history_messages_key="chat_history",

        output_messages_key="answer"

    )
    # =====================================================
# CHAT UI
# =====================================================


st.markdown("## 💬 AI Chat Assistant")



# =====================================================
# CHECK PDF UPLOAD
# =====================================================


if "conversational_chain" not in locals():


    st.warning(
        "📂 Please upload PDF documents first to start chatting."
    )


    st.stop()






# =====================================================
# STORE CHAT UI MESSAGES
# =====================================================


if "messages" not in st.session_state:


    st.session_state.messages = []





# =====================================================
# DISPLAY OLD MESSAGES
# =====================================================


for message in st.session_state.messages:


    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )







# =====================================================
# CHAT INPUT
# =====================================================


question = st.chat_input(

    "Ask anything about your PDF..."

)






if question:


    # -----------------------------
    # USER MESSAGE
    # -----------------------------


    st.session_state.messages.append(

        {

            "role":"user",

            "content":question

        }

    )



    with st.chat_message(

        "user"

    ):


        st.markdown(
            question
        )






    # -----------------------------
    # AI RESPONSE
    # -----------------------------


    with st.chat_message(

        "assistant"

    ):


        with st.spinner(

            "Thinking..."

        ):


            response = conversational_chain.invoke(

                {

                    "input":question

                },


                config={

                    "configurable":{

                        "session_id":session_id

                    }

                }

            )



            answer = response["answer"]



            st.markdown(
                answer
            )





    # Save assistant message


    st.session_state.messages.append(

        {

            "role":"assistant",

            "content":answer

        }

    )







    # =================================================
    # SOURCES
    # =================================================


    if show_sources:


        st.divider()


        st.markdown(
            "### 📚 Sources"
        )



        if "context" in response:


            for i,doc in enumerate(

                response["context"],

                start=1

            ):


                with st.container(
                    border=True
                ):


                    page = (

                        doc.metadata.get(
                            "page",
                            0
                        )

                        +1

                    )


                    st.markdown(

                        f"### 📄 Source {i}"

                    )


                    st.caption(

                        f"Page Number : {page}"

                    )


                    content = doc.page_content



                    if len(content) > 500:

                        content = content[:500] + "..."



                    st.write(
                        content
                    )




        else:


            st.info(
                "No source information available."
            )







    # =================================================
    # FEEDBACK BUTTONS
    # =================================================


    st.write("")


    col1,col2,col3 = st.columns(3)



    with col1:


        st.button(

            "👍 Helpful",

            key=f"help_{len(st.session_state.messages)}"

        )




    with col2:


        st.button(

            "👎 Not Helpful",

            key=f"not_help_{len(st.session_state.messages)}"

        )




    with col3:


        st.button(

            "🔄 New Question",

            key=f"new_{len(st.session_state.messages)}"

        )