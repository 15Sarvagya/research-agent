<div align="center">

# 🔎 Research Assistant Agent

**Ask a question. The agent picks the right tool.**

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-Agent-1C3C3C?logo=langchain&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/LLM-gpt--oss--20b%20on%20Groq-F55036)

### [🚀 Try the live demo](https://sarvagya-research-agent.streamlit.app/)

[Features](#-features) • [How it works](#-how-it-works) • [Run it](#-run-it-locally) • [Results](#-results) • [Roadmap](#-roadmap)

</div>

---

## ✨ Features

| Tool | What it does | Try asking |
|---|---|---|
| 🌐 **Web search** | Finds current information with Tavily | *What is the latest LangGraph release?* |
| 🧮 **Calculator** | Handles arithmetic | *What is 4587 × 329?* |
| 📄 **PDF reader** | Answers from your uploaded file | *Summarise this PDF* |

## 🧠 How it works

```mermaid
flowchart LR
    U([You]) --> A{Agent}
    A -->|current facts| S[Web search]
    A -->|maths| C[Calculator]
    A -->|documents| P[PDF reader]
    S --> A
    C --> A
    P --> A
    A --> R([Answer])
```

The model reads your question, decides whether it needs a tool, uses the result and writes the answer.

## ⚙️ Run it locally

<details>
<summary><b>Click to see the setup steps</b></summary>

1. Clone the repository
   ```bash
   git clone https://github.com/15Sarvagya/research-agent.git
   cd research-agent
   ```
2. Create and activate a virtual environment
   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   source .venv/bin/activate     # Mac or Linux
   ```
3. Install the packages
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file
   ```
   GROQ_API_KEY=your_key
   GROQ_MODEL=openai/gpt-oss-20b
   TAVILY_API_KEY=your_key
   ```
5. Start the app
   ```bash
   streamlit run app.py
   ```

</details>

## 📊 Results

Tested on a 20-question set (`test_cases.csv`).

| Measure | Result |
|---|---|
| Correct tool chosen, first run | **15 / 20** |
| Answers confirmed correct, first run | **At least 12 / 20** |

After prompt changes and a retry step, the problem questions that were retested used the expected tool.

<details>
<summary><b>🐞 What failed and what I learned</b></summary>

| Problem | Response |
|---|---|
| Model skipped the calculator | Made the tool instructions stricter |
| Badly formed tool calls | Added a retry in the test script |
| Outdated web answers | Still a limitation |
| Token and request limits | Spaced out test runs |

</details>

## ⚠️ Limitations

- Web answers can be outdated, so check the sources.
- Only the first 8,000 characters of a PDF are read.
- The app runs on free API limits.
- Do not upload private files.

## 🗺️ Roadmap

- [x] Web search, calculator and PDF tools
- [x] Streamlit app and deployment
- [ ] Search across long PDFs (RAG)
- [ ] Better source checking
- [ ] Multi-agent version

---

<div align="center">

Built by **Sarvagya** • ⭐ Star the repo if you find it useful

</div>
