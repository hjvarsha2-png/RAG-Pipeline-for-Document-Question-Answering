# from langchain_community.document_loaders import WebBaseLoader

# url = "https://www.apple.com/in/macbook-pro/"

# data = WebBaseLoader(url)

# docs = data.load()

# print(docs[0].page_content)

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader = PyPDFLoader("PDFfile.pdf")
docs = loader.load()
#print(docs[12].page_content)
# we use tic model for textspliter
splitter=RecursiveCharacterTextSplitter(chunk_size=10, chunk_overlap=1)
chunks=splitter.split_documents(docs)
print(len(docs))
print(len(chunks))
print(chunks[0].page_content)
print(chunks[1].page_content)

for i in chunks:
    print(i.page_content)