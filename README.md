# 🎓 Smart Admission Desk

An AI-powered college admission chatbot built with LangChain, FAISS, and Streamlit. Designed for a fictional college (Greenfield College) to answer student queries about courses, eligibility, and fees — while capturing interested leads directly into Google Sheets.

---

## 🚀 Features

- **Conversational RAG** — Answers queries based on college data using Retrieval-Augmented Generation
- **Multi-turn memory** — Retains conversation history using `ConversationBufferMemory`
- **Lead capture** — Collects student name, email, phone, and course interest into Google Sheets via `gspread`
- **Input validation** — Validates email and phone number formats before saving
- **Clean Streamlit UI** — Sidebar with college info, chat interface, and clear chat option

---

## 🛠️ Tech Stack

| Component | Tool |
|---|---|
| Framework | LangChain |
| LLM | Groq (LLaMA 3.3-70b-versatile) |
| Embeddings | HuggingFace MiniLM (all-MiniLM-L6-v2) |
| Vector Store | FAISS |
| Memory | ConversationBufferMemory |
| Chain | ConversationalRetrievalChain |
| Frontend | Streamlit |
| Lead Storage | Google Sheets (gspread) |

---

## 📁 Project Structure

```
Smart Admission Desk/
├── app.py                  # Main Streamlit app
├── rag_pipeline.py         # RAG pipeline — embeddings, FAISS, chain
├── sheets_handler.py       # Google Sheets lead capture logic
├── data/
│   └── college_data.txt    # Knowledge base for the chatbot
├── credentials.json        # Google Sheets service account (not pushed)
├── .env                    # API keys (not pushed)
├── requirements.txt        # Python dependencies
└── README.md
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/iBalaji18/smart-admission-desk.git
cd smart-admission-desk
```

### 2. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Create a `.env` file in the root directory:
```
GROQ_API_KEY=your_groq_api_key_here
```

### 5. Set up Google Sheets
- Create a Google Cloud project and enable the Sheets API
- Download the service account credentials as `credentials.json`
- Share your Google Sheet with the service account email

### 6. Run the app
```bash
streamlit run app.py
```

---

## 🔑 Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | Your Groq API key (free at console.groq.com) |

---

## 📌 Note

This project is built around a **fictional college (Greenfield College)** for demonstration purposes. The knowledge base, contact details, and college information are entirely made up.

---

## 👨‍💻 Author

**Balaji Kalyanakumar**  
[LinkedIn](https://www.linkedin.com/in/balaji-k18/) | [GitHub](https://github.com/iBalaji18)
