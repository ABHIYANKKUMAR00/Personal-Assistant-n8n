# 🤝 Personal Assistant - n8n + Streamlit

An AI-powered personal assistant built with **n8n** automation workflows and **Streamlit** frontend.

## Features

- 💬 Natural language chat interface
- 📅 Google Calendar management (create & fetch events)
- 📧 Gmail integration (read & send emails)
- ✅ Google Tasks management
- 📝 Notes via Google Docs
- 💰 Expense tracking via Google Sheets
- 🔍 General question answering

## Tech Stack

- **Frontend:** Streamlit (Python)
- **Automation:** n8n (self-hosted)
- **AI Model:** Groq (Llama 3.3 - free tier)
- **Integrations:** Google Calendar, Gmail, Google Tasks, Google Docs, Google Sheets

## Setup

### Prerequisites
- Python 3.10+
- n8n (self-hosted)
- Groq API key (free at console.groq.com)
- Google OAuth credentials

### Installation

1. Clone the repository:
```bash
git clone https://github.com/abhiyankkumar00/Personal-Assistant-n8n.git
cd Personal-Assistant-n8n
```

2. Install dependencies:
```bash
pip install streamlit requests
```

3. Import n8n workflow:
   - Open n8n
   - Go to **Workflows → Import**
   - Upload `workflow.json`
   - Add your credentials (Google OAuth, Groq API)
   - Activate the workflow

4. Update webhook URL in `app.py`:
```python
"http://localhost:5678/webhook/YOUR-WEBHOOK-ID"
```

5. Run the app:
```bash
streamlit run app.py
```

## Usage

Open `http://localhost:8501` and start chatting with your assistant!

### Example Commands
- "What are my tasks today?"
- "Show my last 3 emails"
- "Create a meeting tomorrow at 3pm"
- "Add expense - Lunch 250 rupees"
- "Create a note - Project ideas"

## n8n Workflow

Import `workflow.json` into your n8n instance to get the complete automation workflow.

---
Made with ❤️ using n8n + Streamlit
