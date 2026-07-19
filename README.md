# 🤖 Personal AI Assistant

An AI-powered Personal Assistant built using **FastAPI**, **Streamlit**, **Groq LLM**, **Gmail API**, **Google Calendar API**, and **Microsoft Outlook API**.

---

## 🚀 Features

- 💬 AI Chat Assistant
- 📧 Read Gmail Emails
- 📤 Send Gmail Emails
- 📅 View Google Calendar Events
- ➕ Create Calendar Events
- 📨 Microsoft Outlook Integration
- 🧠 AI Tool Routing
- ⚡ FastAPI Backend
- 🎨 Streamlit Frontend

---

## 🛠️ Tech Stack

- Python
- FastAPI
- Streamlit
- Groq LLM
- Gmail API
- Google Calendar API
- Microsoft Outlook API
- OAuth 2.0
- Python-dotenv

---

## 📂 Project Structure

```text
Personal-AI-Assistant/
│
├── app/
│   ├── main.py
│   ├── agent.py
│   ├── ai_agent.py
│   ├── gmail_service.py
│   ├── calendar_service.py
│   ├── outlook_service.py
│   ├── outlook_auth.py
│   ├── auth.py
│   ├── config.py
│   └── schemas.py
│
├── ui/
│   └── streamlit_app.py
│
├── tests/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/Vishalgoree/Personal-AI-Assistant.git
```

```bash
cd Personal-AI-Assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

---

## ▶️ Run FastAPI Server

```bash
uvicorn app.main:app --reload
```

API URL

```
http://127.0.0.1:8000
```

---

## ▶️ Run Streamlit

```bash
streamlit run ui/streamlit_app.py
```

---

## 📸 Screenshots

Add screenshots of your application here.

Example:

- Home Screen
- Chat Interface
- Gmail Integration
- Calendar Integration

---

## 📌 Future Improvements

- Voice Assistant
- WhatsApp Integration
- Memory Support
- Multi-Agent Workflow
- RAG Integration
- File Upload & Analysis

---

## 👨‍💻 Author

**Vishal Gore**

B.Tech Artificial Intelligence & Machine Learning

---

## ⭐ Support

If you like this project, please ⭐ star this repository.