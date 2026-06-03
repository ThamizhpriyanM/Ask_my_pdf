# Ask My PDF

A Retrieval-Augmented Generation (RAG) application that allows users to upload a PDF and ask questions about its content using AI.

Built with Python, Streamlit, OpenAI Embeddings, and vector search.

---

## Features

* Upload any text-based PDF
* Extract and clean PDF text
* Split text into semantic chunks
* Generate embeddings using OpenAI
* Store vectors locally
* Retrieve relevant chunks using similarity search
* Generate grounded answers with source citations
* Interactive Streamlit chat UI

---

## Tech Stack

* Python
* Streamlit
* PyMuPDF
* OpenAI API
* ChromaDB

---

## Project Structure

```bash
Ask_my_pdf/
│
├── app.py
├── extractor.py
├── chunker.py
├── embedder.py
├── retriever.py
├── rag.py
├── generator.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## How It Works

1. Upload PDF
2. Extract text from document
3. Split text into overlapping chunks
4. Convert chunks into embeddings
5. Store embeddings in vector database
6. Embed user question
7. Retrieve most relevant chunks
8. Generate grounded response using LLM

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/Ask_my_pdf.git
cd Ask_my_pdf
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

#### Windows

```bash
.venv\Scripts\activate
```

#### Mac/Linux

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key
```

---

## Run The App

```bash
streamlit run app.py
```

---

## Example Workflow

* Upload a PDF
* Ask:

  * "What are the main topics?"
  * "Summarize chapter 2"
  * "What does the document say about GenAI?"

The system answers only using retrieved document context.

---

## Learning Outcomes

This project helped me understand:

* RAG pipelines
* Embeddings
* Vector databases
* Semantic search
* Prompt engineering
* Streamlit deployment
* AI application architecture

---

## Future Improvements

* PDF highlighting
* Chat history persistence
* Multi-document support
* FastAPI backend
* Cloud deployment
* Authentication
* Streaming responses

---

## Author

Built by Thamizh Priyan as part of hands-on Generative AI learning.
