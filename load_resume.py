from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("data/resume.pdf")
docs = loader.load()

print("Pages:", len(docs))
print(docs[0].page_content[:300])
