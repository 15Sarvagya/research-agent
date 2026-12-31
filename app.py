import time, uuid
import streamlit as st
import os
try:
    for key, value in st.secrets.items():
        os.environ[key] = str(value)
except FileNotFoundError:
    pass  # local run: .env is used
from agent import agent
st.set_page_config(page_title="Research Assistant", page_icon="🔎")

def new_chat():
    st.session_state.thread = str(uuid.uuid4())
    st.session_state.history = []

if "thread" not in st.session_state:
    new_chat()

history = st.session_state.history

def typing(text):
    for word in text.split(" "):
        yield word + " "
        time.sleep(0.02)

st.title("🔎 Research Assistant")
st.caption("I can search the web, calculate and read your PDF.")

with st.sidebar:
    st.button("🧹 New chat", on_click=new_chat, use_container_width=True)
    pdf = st.file_uploader("📄 Upload a PDF", type="pdf")
    st.metric("Questions asked", len(history) // 2)

path = None
if pdf:
    path = f"upload_{st.session_state.thread}.pdf"
    with open(path, "wb") as f:
        f.write(pdf.getbuffer())
    st.sidebar.success("PDF ready")

for m in history:
    with st.chat_message(m["role"]):
        st.write(m["text"])

q = st.chat_input("Ask me anything...")

if not history:
    st.write("**Try one of these:**")
    examples = ["What is the latest LangGraph release?",
                "What is 4587 * 329?",
                "Say hello in Hindi"]
    for example in examples:
        if st.button(example):
            q = example

if q:
    st.chat_message("user").write(q)
    prompt = f"{q}\n(Uploaded PDF path: {path})" if path else q
    config = {"configurable": {"thread_id": st.session_state.thread}}

    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                msgs = agent.invoke({"messages": [{"role": "user", "content": prompt}]}, config)["messages"]
            last = max(i for i, m in enumerate(msgs) if m.type == "human")
            for m in msgs[last:]:
                for t in getattr(m, "tool_calls", []):
                    st.caption(f"🛠️ Used {t['name']}")
            answer = msgs[-1].content.split("【functions.")[0].strip()
        except Exception as e:
            print(e)
            answer = "Rate limit reached, try later." if "429" in str(e) else "Something went wrong."
        st.write_stream(typing(answer))

    history += [{"role": "user", "text": q}, {"role": "assistant", "text": answer}]