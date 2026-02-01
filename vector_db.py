from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_ollama import OllamaEmbeddings

# Load resume
loader = PyPDFLoader("data/llms research.pdf")
docs = loader.load()

# Split into chunks
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(docs)

# Use FREE local embeddings
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# Create FAISS DB
db = FAISS.from_documents(chunks, embeddings)

# Save DB
db.save_local("llms_research_index")

print("Vector DB created using Ollama (FREE)")
