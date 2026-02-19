import io
from datetime import datetime

import ollama
from PIL import Image
import streamlit as st


st.set_page_config(
    page_title="Photo to Electronic Document",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)


def run_ocr(image_bytes: bytes) -> str:
    """Run OCR with Llama 3.2 vision and return markdown text."""
    response = ollama.chat(
        model="llama3.2-vision",
        messages=[
            {
                "role": "user",
                "content": (
                    "Read this photographed document and convert it into a clean electronic "
                    "document format. Keep original structure, titles, tables, and lists when "
                    "possible. Return only well-formatted Markdown."
                ),
                "images": [image_bytes],
            }
        ],
    )
    return response.message.content


def build_export_text(results: dict[str, str]) -> str:
    """Create a single exportable text document from OCR results."""
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    parts = [f"# Electronic Document Export\n\nGenerated: {generated_at}\n"]
    for file_name, extracted_text in results.items():
        parts.append(f"\n---\n\n## Source: {file_name}\n\n{extracted_text}\n")
    return "\n".join(parts)


st.title("📄 Photo to Electronic Document Converter")
st.markdown(
    "Convert each photographed document into structured electronic text using Llama Vision."
)

col1, col2 = st.columns([6, 1])
with col2:
    if st.button("Clear 🗑️"):
        st.session_state.pop("ocr_results", None)
        st.rerun()

with st.sidebar:
    st.header("Upload document photos")
    uploaded_files = st.file_uploader(
        "Choose one or more images...",
        type=["png", "jpg", "jpeg", "webp"],
        accept_multiple_files=True,
    )

    if uploaded_files and st.button("Convert to electronic document ✨", type="primary"):
        st.session_state["ocr_results"] = {}

        progress = st.progress(0)
        for index, uploaded_file in enumerate(uploaded_files, start=1):
            with st.spinner(f"Processing {uploaded_file.name}..."):
                try:
                    image = Image.open(uploaded_file)
                    image_bytes_io = io.BytesIO()
                    image.save(image_bytes_io, format="PNG")
                    extracted = run_ocr(image_bytes_io.getvalue())
                    st.session_state["ocr_results"][uploaded_file.name] = extracted
                except Exception as exc:
                    st.session_state["ocr_results"][uploaded_file.name] = (
                        f"⚠️ Could not process this file: {exc}"
                    )

            progress.progress(index / len(uploaded_files))

results: dict[str, str] = st.session_state.get("ocr_results", {})

if results:
    st.subheader("Electronic document output")

    for file_name, content in results.items():
        with st.expander(f"{file_name}", expanded=True):
            st.markdown(content)

    export_content = build_export_text(results)
    st.download_button(
        label="Download merged electronic document (.md)",
        data=export_content.encode("utf-8"),
        file_name="electronic_document_export.md",
        mime="text/markdown",
    )
else:
    st.info("Upload photos of your documents and click convert.")

st.markdown("---")
st.caption("Built with Streamlit + Ollama (llama3.2-vision)")
