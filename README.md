# Research Assistant Agent
An agent that chooses between web search, a calculator and a PDF reader.

**Live demo:** <your link>

**Built with:** Python, LangChain, Groq (gpt-oss-20b), Tavily, Streamlit

## Results
- Tool selection: 15/20 in the first test run
- After prompt changes and retries, 5 of 6 retested questions and then
  question 9 used the expected tool

## Limitations
- Web answers can be outdated
- PDF reading covers only the first 8,000 characters
- Free API limits apply

## Run locally
1. pip install -r requirements.txt
2. Add GROQ_API_KEY, GROQ_MODEL and TAVILY_API_KEY to .env
3. streamlit run app.py
