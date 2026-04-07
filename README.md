# RAG-Pipeline-for-Document-Question-Answering


This repository contains a Retrieval-Augmented Generation (RAG) pipeline built to answer questions based on a provided PDF document. It uses **LangChain**, **Mistral AI** for both embeddings and responses, and **Chroma DB** for the local vector database.

## 🛠️ Tech Stack
- **Python 3.x**
- **LangChain** (Framework for LLM applications)
- **Mistral AI** (LLM & Embeddings: `mistral-small-2506` and `mistral-embed`)
- **Chroma DB** (Local Vector Database)
- **PyPDF** (Document loader)

## 📁 Project Structure
- `create_database.py`: Script to process PDF documents, chunk them, embed the chunks with Mistral, and save them to a local Chroma vector database.
- `main.py`: An interactive Command Line Interface (CLI) application that lets you query the document using the Mistral LLM and the locally saved vector store.
- `requirements.txt`: Python dependencies required for the project.

## 🚀 Setup & Installation

**1. Clone the repository**
```bash
git clone https://github.com/hjvarsha2-png/RAG-Pipeline-for-Document-Question-Answering.git
cd RAG-Pipeline-for-Document-Question-Answering
```

**2. Set up a virtual environment (optional but recommended)**
```bash
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On Mac/Linux
source .venv/bin/activate
```

**3. Install Dependencies**
```bash
pip install -r requirements.txt
```

**4. Set up your Environment Variables**
Create a `.env` file in the root directory and add your Mistral API Key:
```env
MISTRAL_API_KEY="your_mistral_api_key_here"
```

## 📖 Usage

**Step 1: Ingest Data & Create Vector Database**
Place your source PDF in the `documents_loaders` directory (currently defaults to `documents_loaders\DL.pdf` in the code). Then, run the database creation script:
```bash
python create_database.py
```
This will chunk your PDF and create a `chroma_db/` directory containing the vector database.

**Step 2: Run the Chatbot**
To start the interactive prompt, run:
```bash
python main.py
```
Type your questions directly in the console. The AI will strictly use the context from your loaded document to answer. Type `0` to exit the chat.

## 💡 How it works
- **Chunking**: The document is split using a `RecursiveCharacterTextSplitter` (chunk size: 500 characters, overlap: 50 characters).
- **Retrieval**: Uses Maximal Marginal Relevance (MMR) search type to balance relevance and diversity when picking context chunks from Chroma.
- **LLM**: The system prompt ensures the AI Assistant only answers based on the provided PDF context and politely declines if the answer isn't in the document.
