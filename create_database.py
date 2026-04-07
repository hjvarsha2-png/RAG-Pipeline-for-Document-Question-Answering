from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_mistralai import MistralAIEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv
import os

load_dotenv()

# ✅ Load PDF
data = PyPDFLoader(r"documents_loaders\DL.pdf")
doces = data.load()
print("lenght of doces",len(doces))

# ✅ Better chunking
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = splitter.split_documents(doces)
print("lenght of chunks",len(chunks))

# ✅ Correct embedding model
embedding_model = MistralAIEmbeddings(model="mistral-embed")

# ✅ Save inside project folder
BASE_DIR = os.path.dirname(__file__)
persist_path = os.path.join(BASE_DIR, "chroma_db")

# ✅ Create vector DB
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embedding_model,
    persist_directory=persist_path
)

vectorstore.persist()

print("✅ Vector database created successfully")