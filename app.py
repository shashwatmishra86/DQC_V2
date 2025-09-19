
import io
import streamlit as st
import PyPDF2

st.set_page_config(page_title="Minimal PDF Text Viewer", layout="wide")
st.title("📄 Minimal PDF Text Viewer")
st.caption("Sanity-check that Streamlit can read text from your PDFs. No QC logic yet.")

pdf = st.file_uploader("Upload any PDF", type=["pdf"])
if not pdf:
    st.info("Upload a small, text-based PDF (not scanned).")
    st.stop()

reader = PyPDF2.PdfReader(io.BytesIO(pdf.read()))

st.write(f"Pages detected: **{len(reader.pages)}**")
st.divider()

if len(reader.pages) > 0:
    txt = reader.pages[0].extract_text() or ""
    st.subheader("Page 1 — Text Preview")
    st.code(txt[:2000] or "[Empty page or image-only]", language="text")

idx = st.number_input("Preview another page number", min_value=1, max_value=len(reader.pages), value=1)
page_txt = reader.pages[idx-1].extract_text() or ""
st.subheader(f"Page {idx} — Text Preview")
st.code(page_txt[:4000] or "[Empty page or image-only]", language="text")
