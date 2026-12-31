import time
from dotenv import load_dotenv
from langchain.tools import tool
from tavily import TavilyClient

load_dotenv()
client = TavilyClient()  # reads TAVILY_API_KEY from .env

@tool
def web_search(query: str) -> str:
    """Search the web for current information."""
    start = time.time()
    try:
        data = client.search(query, max_results=3, timeout=15)
    except Exception as e:
        return f"Search failed: {e}"
    finally:
        print(f"  [search took {time.time() - start:.1f}s]")
    return "\n\n".join(
        f"{r['title']}\n{r['url']}\n{r['content'][:500]}" for r in data["results"]
    )
from simpleeval import simple_eval

@tool
def calculator(expression: str) -> str:
    """Use this for ALL arithmetic, including simple sums. Never calculate yourself.
        Pass the whole expression, for example '(1250 + 3780) / 5'."""
    try:
        return str(simple_eval(expression))
    except Exception as e:
        return f"Could not calculate: {e}"
from pypdf import PdfReader

@tool
def read_pdf(path: str) -> str:
    """Read text from a local PDF file, for example 'sample.pdf'."""
    if "/" in path or "\\" in path:
        return "Could not read PDF: only files in the app folder are allowed."
    try:
        text = "\n".join(p.extract_text() or "" for p in PdfReader(path).pages)
    except Exception as e:
        return f"Could not read PDF: {e}"
    print(f"  [read_pdf] {path}: {len(text)} characters")
    if not text.strip():
        return "No text found. The PDF may be a scanned image."
    return text[:8000]
if __name__ == "__main__":
    print(web_search.invoke({"query": "latest LangGraph release"}))