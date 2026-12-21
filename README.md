# 📧 AI Email Assistant

**Smart Gmail Management with Local AI**

AI Email Assistant is a Python-based application that connects to Gmail and uses a locally running AI model to summarize emails and generate intelligent email replies.

## 🚀 Features

- Gmail account integration
- Fetch unread emails
- View full email content
- AI-powered email summarization
- Automatic AI reply generation
- Edit AI-generated replies before sending
- Send email replies through Gmail
- Local AI processing using Ollama

## 🛠️ Technologies Used

- Python
- Streamlit
- Ollama
- Llama 3.2
- LangChain
- Gmail API

## 📂 Project Structure

```text
AI-Email-Assistant/
│
├── main.py
├── email_tool.py
├── gmail_test.py
├── graph.py
├── requriment.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Akashya101802/AI-Email-Assistant.git
```

### 2. Open the project folder

```bash
cd AI-Email-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requriment.txt
```

### 6. Install and run Ollama

Install Ollama and download the model:

```bash
ollama pull llama3.2
```

### 7. Configure Gmail API

- Create a Gmail API project in Google Cloud Console.
- Enable the Gmail API.
- Download your OAuth credentials.
- Save the credentials file locally as `credentials.json`.

**Security:** Never upload `credentials.json` or `.env` to GitHub.

### 8. Run the application

```bash
streamlit run main.py
```

## 💡 How It Works

1. Connects to Gmail.
2. Fetches unread emails.
3. Displays email content.
4. Generates summaries using local AI.
5. Creates suggested replies.
6. Allows users to edit and send replies.

## 👩‍💻 Developer

**Akshaya G.**

GitHub: https://github.com/Akashya101802

## 📌 Project Status

Developed as a practical AI-powered email automation project using Python, Streamlit, Gmail API and Ollama.

---

*Built with Python and Local AI ❤️*
