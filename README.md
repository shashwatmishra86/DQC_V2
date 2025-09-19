
# Minimal PDF Text Viewer (Streamlit + PyPDF2)

Use this to confirm Streamlit Cloud can extract text from your PDFs before adding QC logic.

## Files
- app.py
- requirements.txt  (very small: streamlit + pypdf2)
- README.md

## Deploy (Fresh)
1. Create a new GitHub repo (e.g., `pdf-text-viewer-fresh`).
2. Upload these three files to the repo root.
3. Go to https://share.streamlit.io → **New app** → select your repo → set *Main file path* to `app.py` → **Deploy**.

## Test
- Upload a small **text-based** PDF (not a scan).
- You should see page count and page text previews.
- If previews are empty, the PDF likely has no text layer (OCR it first).

Once this works, you can replace `app.py` and `requirements.txt` with your QC app versions.
