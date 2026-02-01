from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

embeddings = OpenAIEmbeddings()
db = FAISS.load_local("resume_index", embeddings, allow_dangerous_deserialization=True)
retriever = db.as_retriever()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

prompt = ChatPromptTemplate.from_template("""
Answer strictly from the resume.

Resume:
{context}

Question:
{question}
""")

rag_chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | llm
)

while True:
    q = input("\nAsk: ")
    if q == "exit":
        break
    print(rag_chain.invoke(q).content)
