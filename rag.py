import os
import re
import pickle
import numpy as np
import faiss

from pypdf import PdfReader
from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

ARTIFACT_DIR = "artifacts"
INDEX_PATH = os.path.join(ARTIFACT_DIR, "faiss.index")
CHUNKS_PATH = os.path.join(ARTIFACT_DIR, "chunks.pkl")

_model = None


# ---------------------------------------------------------------------------
# Model Singleton
# ---------------------------------------------------------------------------

def get_model():
    global _model

    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)

    return _model


# ---------------------------------------------------------------------------
# Text Cleaning
# ---------------------------------------------------------------------------

def clean_text(text: str) -> str:
    if not text:
        return ""

    text = text.replace("\u00ad", "")
    text = re.sub(r"(\w)-\s+(\w)", r"\1\2", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


# ---------------------------------------------------------------------------
# PDF / TXT Extraction
# ---------------------------------------------------------------------------

def extract_pages_from_pdf(pdf_file):
    path = pdf_file.name if hasattr(pdf_file, "name") else str(pdf_file)

    reader = PdfReader(path)

    pages = []

    for i, page in enumerate(reader.pages, start=1):
        text = clean_text(page.extract_text() or "")

        if text:
            pages.append(
                {
                    "page": i,
                    "text": text,
                }
            )

    return pages


def extract_text_from_txt(txt_file):
    path = txt_file.name if hasattr(txt_file, "name") else str(txt_file)

    with open(
        path,
        "r",
        encoding="utf-8",
        errors="ignore",
    ) as f:
        return clean_text(f.read())


# ---------------------------------------------------------------------------
# Chunking
# ---------------------------------------------------------------------------

def chunk_text(
    text,
    page_num=None,
    chunk_size=500,
    chunk_overlap=100,
):
    text = clean_text(text)

    if not text:
        return []

    paras = [
        p.strip()
        for p in re.split(r"\n\s*\n", text)
        if p.strip()
    ]

    raw_chunks = []

    for para in paras:

        if len(para) <= chunk_size:
            raw_chunks.append(para)

        else:
            sentences = re.split(
                r"(?<=[.!?])\s+",
                para,
            )

            current = ""

            for sentence in sentences:

                sentence = sentence.strip()

                if not sentence:
                    continue

                if (
                    len(current)
                    + len(sentence)
                    + 1
                    <= chunk_size
                ):
                    current = (
                        current
                        + " "
                        + sentence
                    ).strip()

                else:
                    if current:
                        raw_chunks.append(current)

                    current = sentence

            if current:
                raw_chunks.append(current)

    chunks = []

    for i, chunk in enumerate(raw_chunks):

        if i == 0:
            chunks.append(
                {
                    "page": page_num,
                    "text": chunk,
                }
            )

        else:
            prev = chunks[-1]["text"]

            overlap = (
                prev[-chunk_overlap:]
                if len(prev) > chunk_overlap
                else prev
            )

            merged = clean_text(
                overlap + " " + chunk
            )

            chunks.append(
                {
                    "page": page_num,
                    "text": merged,
                }
            )

    dedup = []
    seen = set()

    for chunk in chunks:

        key = re.sub(
            r"\s+",
            " ",
            chunk["text"].lower(),
        )

        if key not in seen:
            seen.add(key)
            dedup.append(chunk)

    return dedup


# ---------------------------------------------------------------------------
# Index Building
# ---------------------------------------------------------------------------

def build_index_from_pages(
    pages,
    chunk_size=500,
    chunk_overlap=100,
):
    os.makedirs(
        ARTIFACT_DIR,
        exist_ok=True,
    )

    all_chunks = []

    for page in pages:
        all_chunks.extend(
            chunk_text(
                page["text"],
                page_num=page["page"],
                chunk_size=chunk_size,
                chunk_overlap=chunk_overlap,
            )
        )

    if not all_chunks:
        raise ValueError(
            "No text could be extracted."
        )

    texts = [
        chunk["text"]
        for chunk in all_chunks
    ]

    model = get_model()

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False,
    ).astype(np.float32)

    index = faiss.IndexFlatIP(
        embeddings.shape[1]
    )

    index.add(embeddings)

    faiss.write_index(
        index,
        INDEX_PATH,
    )

    with open(
        CHUNKS_PATH,
        "wb",
    ) as f:
        pickle.dump(
            all_chunks,
            f,
        )

    return len(all_chunks)


def build_index_from_file(
    file_obj,
    chunk_size=500,
    chunk_overlap=100,
):
    filename = file_obj.name.lower()

    if filename.endswith(".pdf"):
        pages = extract_pages_from_pdf(
            file_obj
        )

    elif filename.endswith(".txt"):
        text = extract_text_from_txt(
            file_obj
        )

        pages = [
            {
                "page": 1,
                "text": text,
            }
        ]

    else:
        raise ValueError(
            "Only PDF and TXT files are supported."
        )

    return build_index_from_pages(
        pages,
        chunk_size,
        chunk_overlap,
    )


# ---------------------------------------------------------------------------
# Load Index
# ---------------------------------------------------------------------------

def load_index():
    if (
        not os.path.exists(INDEX_PATH)
        or not os.path.exists(CHUNKS_PATH)
    ):
        return None, None

    index = faiss.read_index(
        INDEX_PATH
    )

    with open(
        CHUNKS_PATH,
        "rb",
    ) as f:
        chunks = pickle.load(f)

    return index, chunks


# ---------------------------------------------------------------------------
# Retrieval
# ---------------------------------------------------------------------------

def retrieve(
    query,
    top_k=5,
):
    index, chunks = load_index()

    if index is None:
        raise ValueError(
            "Index not found. Build index first."
        )

    model = get_model()

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False,
    ).astype(np.float32)

    scores, ids = index.search(
        query_embedding,
        min(top_k, len(chunks)),
    )

    results = []

    for score, idx in zip(
        scores[0],
        ids[0],
    ):

        if idx == -1:
            continue

        chunk = chunks[idx]

        results.append(
            {
                "score": float(score),
                "page": chunk.get("page"),
                "chunk_id": int(idx),
                "chunk": chunk["text"],
            }
        )

    return results


# ---------------------------------------------------------------------------
# Answer Generation (No API Required)
# ---------------------------------------------------------------------------

def answer_question(
    question,
    top_k=5,
):
    results = retrieve(
        question,
        top_k=top_k,
    )

    if not results:
        return (
            "No relevant content found.",
            [],
        )

    answer_parts = []

    for item in results[:3]:
        answer_parts.append(
            item["chunk"]
        )

    answer = "\n\n".join(
        answer_parts
    )

    if results[0]["score"] < 0.35:
        answer += (
            "\n\n⚠️ Low confidence answer."
        )

    return answer, results
