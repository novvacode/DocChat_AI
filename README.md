---
title: DocChat AI
emoji: 📄
colorFrom: blue
colorTo: indigo
sdk: gradio
app_file: app.py
pinned: false
---

# DocChat AI

DocChat AI is a simple RAG-based document question answering app built with Gradio, Sentence Transformers, and FAISS. Users can upload a PDF or TXT file, build a searchable index, and ask questions about the document in natural language.

## Live Demo

Add your Hugging Face Spaces link here.

## Features

- Upload PDF or TXT documents.
- Build a semantic search index from document text.
- Ask questions and retrieve the most relevant chunks.
- Clean Gradio UI for fast demo and client use.
- Lightweight and easy to deploy on Hugging Face Spaces.

## Tech Stack

- Python
- Gradio
- Sentence Transformers
- FAISS
- pypdf
- NumPy

## Project Structure

```text
docchat-ai/
├── app.py
├── rag.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── sample.pdf
│   └── .gitkeep
│
├── artifacts/
│   ├── faiss.index
│   └── chunks.pkl
│
└── assets/
    └── screenshots/
```

## How It Works

1. User uploads a PDF or TXT file.
2. The app extracts text from the file.
3. The text is split into smaller chunks.
4. Sentence Transformer embeddings are created for each chunk.
5. FAISS stores the vectors for similarity search.
6. When the user asks a question, the app retrieves the most relevant chunks.

## Installation

```bash
git clone https://github.com/your-username/docchat-ai.git
cd docchat-ai
pip install -r requirements.txt
```

## Run Locally

```bash
python app.py
```

## Usage

1. Open the app.
2. Upload a PDF or TXT document.
3. Click **Build Index**.
4. Enter a question.
5. Read the top retrieved answers.

## Screenshots

Add screenshots inside `assets/screenshots/` and place them here.

## Example Use Cases

- FAQ assistant for company documents.
- Internal knowledge base chatbot.
- PDF question answering demo.
- Client document support tool.

## Future Improvements

- Support DOCX files.
- Add answer generation with an LLM.
- Add multi-document support.
- Add chat history and source highlighting.

## Contact

Built by **Your Name**.

Add your email or GitHub profile here.