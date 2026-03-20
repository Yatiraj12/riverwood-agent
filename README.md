# 🎙️ Riverwood Voice Agent

An AI-powered **voice-based customer call assistant** built for the Riverwood Internship Challenge.

This system simulates a **real estate sales call agent** that interacts with users using voice, understands queries, and responds intelligently using a knowledge base.

---

## 🚀 Features

- 🎤 Voice Input (Speech-to-Text)
- 🔊 Voice Output (Text-to-Speech)
- 🧠 RAG (Retrieval-Augmented Generation)
- 💬 Conversation Memory
- 🌐 English + Hindi Language Support
- 📞 Real Call-like Experience
- ⚡ Low Latency Responses
- 🧱 Scalable FastAPI Backend

---

## 🏗️ Architecture

```
User Voice
  ↓
Speech-to-Text (STT)
  ↓
Conversation Manager
  ↓
Retriever (FAISS)
  ↓
LLM (Groq - LLaMA 3)
  ↓
Text-to-Speech (TTS)
  ↓
Audio Response
```

---

## 🧠 Tech Stack

- **Backend:** FastAPI
- **LLM:** Groq (LLaMA 3.3 70B)
- **RAG:** FAISS Vector Database
- **Embeddings:** Sentence Transformers (MiniLM)
- **STT:** Whisper / Local STT
- **TTS:** Edge TTS
- **Frontend:** HTML, CSS, JS
- **Deployment:** Docker (Render-ready)

---

## 📂 Project Structure

```
riverwood-agent/
│
├── app/
│   ├── api/
│   ├── services/
│   ├── rag/
│   ├── memory/
│   ├── models/
│   ├── utils/
│   └── main.py
│
├── data/
│   ├── documents/
│   └── faiss_index/
│
├── recordings/
├── terminal_run.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the repo

```bash
git clone https://github.com/Yatiraj12/riverwood-agent.git
cd riverwood-agent
```

### 2. Create virtual environment

```bash
uv venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 4. Set environment variable

```bash
set GROQ_API_KEY=your_api_key_here
```

### 5. Create FAISS index

```bash
set PYTHONPATH=.
python app/rag/ingest.py
```

### 6. Run the application

```bash
uvicorn app.main:app --reload
```

### 7. Run voice agent (terminal mode)

```bash
python terminal_run.py
```

---

## 🎬 Demo Flow

1. Agent calls user:
   - "Hello, this is Riverwood Estates calling..."
2. User speaks (English / Hindi)
3. Agent:
   - Understands speech
   - Retrieves relevant knowledge
   - Responds with voice
4. Conversation continues naturally
5. Ends call on "thank you"

---

## 🧠 Key Highlights

- ✅ Handles noisy speech inputs
- ✅ Corrects STT mistakes (e.g., "riva" → "riverwood")
- ✅ Uses RAG to avoid hallucination
- ✅ Human-like conversational responses
- ✅ Supports multilingual interaction

---

## ⚡ Evaluation Criteria Coverage

| Criteria | Implementation |
|----------|---------------|
| Latency | Fast Groq inference |
| Memory | Session-based conversation memory |
| Cost | Lightweight models + efficient pipeline |
| Scalability | Modular FastAPI + RAG architecture |

---

## 📌 Future Improvements

- Real-time streaming voice (no fixed delay)
- Twilio integration for real phone calls
- Better STT (Whisper large)
- Emotion-aware responses

---

## 👨‍💻 Author

**Yatiraj Kulkarni**  
AI Voice Agent Developer