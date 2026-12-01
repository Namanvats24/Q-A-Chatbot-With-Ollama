<div align="center">

# 💬 Q&A Chatbot With Ollama

**A Streamlit chatbot that answers questions using an open-source LLM running locally with Ollama and LangChain. No API key and no cloud costs.**

<br>

<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
<img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain" />
<img src="https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white" alt="Ollama" />
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" />

</div>

---

## 📖 About

This project connects a Streamlit interface to a local large language model served by **Ollama**. A LangChain chain (prompt template, model, output parser) turns each question into an answer, and everything runs on your own machine.

## ✨ Features

- Chat with an open-source model (`gemma2:2b`) running locally
- Sidebar controls for **temperature** and **max tokens**
- LangChain pipeline: `ChatPromptTemplate | ChatOllama | StrOutputParser`
- Loading spinner while the model responds
- Clear error message if Ollama isn't running or the model isn't downloaded
- Optional **LangSmith** tracing, enabled automatically when a key is present in `.env`

## ⚙️ How It Works

1. You type a question in the Streamlit app
2. The question is inserted into a LangChain prompt template with a system message
3. `ChatOllama` sends it to your local Ollama server with your chosen temperature and token limit
4. The model's reply is parsed to plain text and shown in the app

## 🛠️ Tech Stack

- **Language:** Python
- **LLM framework:** LangChain (`langchain`, `langchain_core`, `langchain_community`, `langchain_ollama`)
- **Model runtime:** Ollama with `gemma2:2b`
- **UI:** Streamlit
- **Config:** python-dotenv

## 📁 Project Structure

```
├── app.py             # Streamlit app and LangChain chain
├── requirements.txt   # Python dependencies
├── .env               # Optional LangSmith key (not committed)
└── README.md
```

## 💻 Run Locally

**1. Install Ollama** from [ollama.com](https://ollama.com), then download the model:

```bash
ollama pull gemma2:2b
```

**2. Clone the repo and install dependencies:**

```bash
git clone https://github.com/Namanvats24/QnA-Chatbot-Ollama.git
cd QnA-Chatbot-Ollama
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**3. (Optional) Enable LangSmith tracing** by creating a `.env` file:

```
LANGCHAIN_API_KEY=your_langsmith_key
```

**4. Make sure Ollama is running, then start the app:**

```bash
streamlit run app.py
```

Open http://localhost:8501 and ask a question.

## ⚠️ Notes and Limitations

- The app needs Ollama running on the same machine, so it can't be hosted on Streamlit Cloud as is.
- Each question is answered independently. The chatbot has no conversation memory yet.
- Responses appear all at once, not streamed token by token.

## 🚀 Ideas for Next Steps

- [ ] Add conversation memory
- [ ] Stream responses as they are generated
- [ ] Let users choose from more models
- [ ] Add a hosted-LLM option so the app can be deployed online

## 👤 Author

**Naman Vats**

[![GitHub](https://img.shields.io/badge/GitHub-Namanvats24-bd93f9?style=flat-square&logo=github&logoColor=white&labelColor=282a36)](https://github.com/Namanvats24)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Naman_Vats-ff79c6?style=flat-square&logo=linkedin&logoColor=white&labelColor=282a36)](https://www.linkedin.com/in/naman-vats-191954340)

---

<p align="center">⭐ If you like this project, give it a star! ⭐</p>
