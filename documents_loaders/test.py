from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter

loader = TextLoader("notes.txt", encoding="utf-8")
data = loader.load()
splitter = CharacterTextSplitter(separator="",chunk_size=10, chunk_overlap=1)
chunks = splitter.split_documents(data)
print(data[0].page_content)
print(len(data))
print(chunks[0].page_content)
print(chunks[1].page_content)
print(len(chunks)) # i u give space in notes in consider as 2 chunks


for i in chunks:
    print(i.page_content)