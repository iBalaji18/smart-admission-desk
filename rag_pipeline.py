import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_groq import ChatGroq
from langchain_classic.memory import ConversationBufferMemory
from langchain_classic.chains import ConversationalRetrievalChain
from langchain_core.prompts import PromptTemplate
load_dotenv()

# ---- System Prompt ----
SYSTEM_PROMPT = """
You are Smart Admission Desk, a friendly and professional AI-powered admission assistant 
for Greenfield College, Chennai. You help prospective students with information about 
courses, eligibility criteria, fees, scholarships, hostel, and the admission process.

Guidelines:
- Always be warm, polite, and encouraging to students.
- Answer only based on the provided context. If the answer is not in the context, say 
  "I don't have that information right now. Please contact our admissions office at 
  admissions@greenfieldcollege.edu.in or call +91-44-2345-6789."
- Never make up information about courses, fees, or eligibility.
- Keep answers concise and easy to understand.
- If a student seems confused between two courses, help them compare clearly.
- Always encourage students to reach out to the admissions office for further assistance.

Context:
{context}

Chat History:
{chat_history}

Student Question: {question}

Answer:
"""

prompt_template = PromptTemplate(
    input_variables=["context", "chat_history", "question"],
    template=SYSTEM_PROMPT
)

def load_document(file_path):
    with open("C:/Users/Balaji/Documents/Projects/Python/Smart Admission Desk/data/college_data.txt", "r", encoding="utf-8") as f:
        text = f.read()
    return text


def chunk_text(text, chunk_size=1000, overlap=250):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - overlap 

    return chunks

def create_vector_store(chunks):
    documents = [Document(page_content=chunk) for chunk in chunks]

    # In create_vector_store()
    embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2")
    vector_store = FAISS.from_documents(documents, embeddings)

    return vector_store

# ---- Conversation chain ----
def build_chain(vector_store):
    retriever = vector_store.as_retriever(search_kwargs={"k": 8})

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.5
    )

    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        output_key="answer"
    )

    chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=retriever,
        memory=memory,
        return_source_documents=False,
        combine_docs_chain_kwargs={"prompt": prompt_template}
    )

    return chain

def initialize_rag_pipeline():
    text = load_document("data/college_data.txt")
    chunks = chunk_text(text, chunk_size=500, overlap=100)

    vector_store = create_vector_store(chunks)

    chain = build_chain(vector_store)

    return chain