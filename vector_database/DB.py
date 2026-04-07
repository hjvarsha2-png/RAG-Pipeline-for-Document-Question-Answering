from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma
from langchain_mistralai import MistralAIEmbeddings
load_dotenv()


from langchain_core.documents import Document


docs = [
    Document(page_content="Python is widely used in Artificial Intelligence.", metadata={"source": "AI_book"}),
    Document(page_content="Pandas is used for data analysis in Python.", metadata={"source": "DataScience_book"}),
    Document(page_content="Neural networks are used in deep learning.", metadata={"source": "DL_book"}),
]

embedding_model=MistralAIEmbeddings(model="mistral-embed")
vectorstores=Chroma.from_documents(docs,embedding=embedding_model,persist_directory="../chrom_database")

print("vector database created successfully")

result=vectorstores.similarity_search("What is AI?",k=2)

for r in result:
    print(r.page_content)


retriver = vectorstore.as_retriever()

docs = retriver.invoke("Explain deep learning")

for d in docs:
    print(d.page_content)