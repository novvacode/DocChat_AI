````md
---
title: DocChat AI
emoji: 📄
colorFrom: blue
colorTo: indigo
sdk: gradio
app_file: app.py
pinned: false
---

# 📄 DocChat AI

DocChat AI is a lightweight Retrieval-Augmented Generation (RAG) style document question-answering application built with **Gradio**, **Sentence Transformers**, and **FAISS**.

Users can upload PDF or TXT documents, build a semantic search index, and ask natural-language questions to retrieve the most relevant information from the document.

---

## 🚀 Live Demo

👉 **Hugging Face Space:**    https://huggingface.co/spaces/Jiraiyaa/DocChat-AI

---

## 📸 Application Preview

![DocChat AI Demo](assets/huggingface-demo.png)

*DocChat AI running on Hugging Face Spaces.*

---

## ✨ Features

- 📄 Upload PDF and TXT documents
- 🧹 Automatic text cleaning and normalization
- ✂️ Configurable chunk size and chunk overlap
- 🧠 Semantic embeddings using Sentence Transformers
- ⚡ Fast similarity search with FAISS
- 📑 Page-aware source tracking
- 🎯 Top-k retrieval with similarity scores
- ⚠️ Confidence warning for weak matches
- 🌐 Interactive Gradio web interface
- ☁️ Deployable on Hugging Face Spaces

---

## 🏗️ Tech Stack

| Component | Technology |
|------------|------------|
| Language | Python |
| UI | Gradio |
| Embeddings | Sentence Transformers |
| Vector Search | FAISS |
| PDF Parsing | pypdf |
| Numerical Processing | NumPy |

---

## 📂 Project Structure

```text
docchat-ai/
├── app.py
├── rag.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── artifacts/
│   ├── faiss.index
│   └── chunks.pkl
│
├── assets/
│   └── screenshots/
│
└── data/
    ├── sample.pdf
    └── .gitkeep
````

---

## ⚙️ How It Works

### Step 1 — Upload Document

The user uploads a PDF or TXT file through the Gradio interface.

### Step 2 — Text Processing

The document text is extracted, cleaned, and normalized.

### Step 3 — Chunking

The text is split into overlapping chunks to preserve context and improve retrieval quality.

### Step 4 — Embedding Generation

Each chunk is converted into a dense vector representation using a Sentence Transformer model.

### Step 5 — Index Creation

The embeddings are stored inside a FAISS vector index for efficient similarity search.

### Step 6 — Question Answering

When a user asks a question:

1. The question is embedded.
2. Similar chunks are retrieved from FAISS.
3. Relevant passages are displayed as the answer.
4. Source chunks and similarity scores are shown for transparency.

---

## 🛠 Installation

Clone the repository:

```bash
git clone https://github.com/novvacode/DocChat_AI.git
cd docchat-ai
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Locally

```bash
python app.py
```

The application will launch in your browser.

---

## 📖 Usage

1. Upload a PDF or TXT file.
2. Adjust chunk size and overlap if required.
3. Click **Build Index**.
4. Enter your question.
5. View the retrieved answer.
6. Inspect retrieved chunks and similarity scores.

---

## 💡 Example Questions

### Physics Notes

* What are Newton's three laws of motion?
* What is momentum?
* Explain the concept of force.
* What is an inertial frame?

### Research Papers

* What problem does this paper address?
* What methodology is proposed?
* What are the main contributions?
* Summarize the paper in three bullet points.
* What are the future research directions?

---

## 🔍 Retrieval Pipeline

```text
Document
   │
   ▼
Text Extraction
   │
   ▼
Chunking
   │
   ▼
Sentence Transformer Embeddings
   │
   ▼
FAISS Index
   │
   ▼
Semantic Retrieval
   │
   ▼
Relevant Chunks
```

---

## 📈 Current Capabilities

✅ Semantic document search

✅ Page-aware retrieval

✅ Similarity scoring

✅ Adjustable chunking strategy

✅ Hugging Face deployment

---

## 🚧 Future Improvements

* Multi-document indexing
* DOCX support
* Local LLM integration (Ollama)
* Answer generation from retrieved context
* Chat history
* Highlighted source passages
* Hybrid retrieval (BM25 + Dense Retrieval)

---

## 👨‍💻 Author

**Daksh**

M.Tech (AI & ML)
MIT Bengaluru

GitHub: https://github.com/novvacode

---

## 📜 License

This project is released under the MIT License.

```
```
