from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import TokenTextSplitter

loader = PyPDFLoader("PDFfile.pdf")
docs = loader.load()
#print(docs[12].page_content)
# we use tic model for textspliter
splitter=TokenTextSplitter(chunk_size=10, chunk_overlap=1)
chunks=splitter.split_documents(docs)
print(len(docs))
print(len(chunks))
print(chunks[0].page_content)
print(chunks[1].page_content)

# for i in chunks:
#     print(i.page_content)