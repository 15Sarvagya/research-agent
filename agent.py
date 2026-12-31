import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from tools import web_search, calculator, read_pdf
from langgraph.checkpoint.memory import InMemorySaver
from datetime import date
load_dotenv()

agent = create_agent(
    model=ChatGroq(model=os.environ["GROQ_MODEL"], timeout=30, max_retries=1),
            tools=[web_search, calculator, read_pdf],
            system_prompt=(
        "You are a research assistant. Use web_search for current information "
        "and calculator for any arithmetic. Search only once per question. "
        "Never write tool calls in your answer. "
        "If you searched, end with the source URL in plain text."
        "Use read_pdf when the user mentions a PDF file. "
        f" Today is {date.today()}. For versions, prefer pypi.org or python.org. "
        "For news, include the current month and year in the search."
        " If a PDF path is given, call read_pdf before answering about it. "
        "Never say a file is scanned unless read_pdf says so."
    ),
    checkpointer=InMemorySaver(),
)
if __name__ == "__main__":
    config = {"configurable": {"thread_id": "1"}}

    while (q := input("You: ")) != "exit":
        for attempt in range(3):
            try:
                result = agent.invoke({"messages": [{"role": "user", "content": q}]}, config)
            except Exception as e:
                print("  [error, attempt", attempt + 1, "]", e)
                continue
            messages = result["messages"]
            start = max(i for i, m in enumerate(messages) if m.type == "human")
            for m in messages[start:]:  # only this question's tool calls
                for call in getattr(m, "tool_calls", []):
                    print("  [tool]", call["name"], call["args"])
            print("Agent:", messages[-1].content.split("【functions.")[0].strip())
            break