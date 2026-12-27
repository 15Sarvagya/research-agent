import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
model = ChatGroq(model=os.environ["GROQ_MODEL"])
print(model.invoke("hello").content)