import gradio as gr
from rag import build_index_from_file, answer_question, retrieve

# ---------------------------------------------------------------------------
# Callbacks
# ---------------------------------------------------------------------------

def process_document(file, chunk_size_slider, overlap_slider):
    if file is None:
        return (
            "⚠️ Please upload a PDF or TXT file.",
            gr.update(visible=False),
            gr.update(visible=False),
            gr.update(visible=False),
            "",
            "",
        )
    try:
        n_chunks = build_index_from_file(
            file,
            chunk_size=int(chunk_size_slider),
            chunk_overlap=int(overlap_slider),
        )
        status = f"✅ Index built — {n_chunks} chunks created from your document."
        return (
            status,
            gr.update(visible=True),   # question_box
            gr.update(visible=True),   # ask_btn
            gr.update(visible=True),   # clear_btn
            "",                        # answer_box
            "",                        # sources_box
        )
    except Exception as e:
        return (
            f"❌ Error: {e}",
            gr.update(visible=False),
            gr.update(visible=False),
            gr.update(visible=False),
            "",
            "",
        )


def ask_question(question):
    if not question or not question.strip():
        return "Please type a question.", ""

    try:
        answer, results = answer_question(question, top_k=5)

        # --- sources panel ---
        source_lines = ["### Retrieved Chunks\n"]
        for i, item in enumerate(results, start=1):
            page_info = f"Page {item['page']}" if item.get("page") else "Page ?"
            bar = "█" * int(item["score"] * 20)  # visual score bar (max 20 chars)
            source_lines.append(
                f"**Result {i}** | Score: `{item['score']:.4f}` {bar} | {page_info}\n"
                f"```\n{item['chunk'][:400]}{'...' if len(item['chunk']) > 400 else ''}\n```\n"
            )

        return answer, "\n".join(source_lines)

    except Exception as e:
        return f"❌ Error: {e}", ""


def clear_all():
    return "", "", ""


# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------

EXAMPLES = [
    "What are the three Newton's laws of motion?",
    "What is the definition of momentum?",
    "Explain the concept of force.",
    "Summarise the document in 3 bullet points.",
]

CSS = """
#title { text-align: center; }
#subtitle { text-align: center; color: #666; margin-top: -10px; }
.answer-box textarea { font-size: 15px !important; line-height: 1.6 !important; }
"""

with gr.Blocks(title="DocChat AI", css=CSS, theme=gr.themes.Soft()) as demo:

    gr.Markdown("# 📄 DocChat AI", elem_id="title")
    gr.Markdown(
        "Upload a PDF or TXT file, build the index, then ask any question about it.",
        elem_id="subtitle",
    )

    # ── Upload & settings ──────────────────────────────────────────────────
    with gr.Row():
        with gr.Column(scale=3):
            file_input = gr.File(
                label="Upload Document (PDF or TXT)",
                file_types=[".pdf", ".txt"],
            )
        with gr.Column(scale=2):
            chunk_size_slider = gr.Slider(
                minimum=200, maximum=1200, value=500, step=50,
                label="Chunk size (characters)",
                info="Smaller = more precise retrieval. Larger = more context per chunk.",
            )
            overlap_slider = gr.Slider(
                minimum=0, maximum=300, value=100, step=25,
                label="Chunk overlap (characters)",
                info="Overlap between consecutive chunks to avoid splitting ideas.",
            )

    build_btn = gr.Button("⚙️ Build Index", variant="primary")
    status_box = gr.Textbox(label="Status", interactive=False, lines=1)

    gr.Markdown("---")

    # ── Q&A ────────────────────────────────────────────────────────────────
    question_box = gr.Textbox(
        label="Your Question",
        placeholder="e.g. What are the three Newton's laws of motion?",
        lines=2,
        visible=False,
    )

    gr.Examples(
        examples=EXAMPLES,
        inputs=question_box,
        label="Example questions",
    )

    with gr.Row():
        ask_btn = gr.Button("🔍 Ask Question", variant="primary", visible=False)
        clear_btn = gr.Button("🗑️ Clear", variant="secondary", visible=False)

    # ── Output ─────────────────────────────────────────────────────────────
    with gr.Row():
        with gr.Column(scale=3):
            answer_box = gr.Textbox(
                label="Answer",
                lines=10,
                interactive=False,
                elem_classes=["answer-box"],
            )
        with gr.Column(scale=2):
            sources_box = gr.Markdown(label="Sources")

    # ── Event wiring ───────────────────────────────────────────────────────
    build_btn.click(
        fn=process_document,
        inputs=[file_input, chunk_size_slider, overlap_slider],
        outputs=[status_box, question_box, ask_btn, clear_btn, answer_box, sources_box],
    )

    ask_btn.click(
        fn=ask_question,
        inputs=[question_box],
        outputs=[answer_box, sources_box],
    )

    question_box.submit(          # allow pressing Enter to submit
        fn=ask_question,
        inputs=[question_box],
        outputs=[answer_box, sources_box],
    )

    clear_btn.click(
        fn=clear_all,
        inputs=[],
        outputs=[question_box, answer_box, sources_box],
    )


if __name__ == "__main__":
    demo.launch()