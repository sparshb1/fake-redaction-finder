import json

import streamlit as st
from PIL import ImageDraw

from redaction import SCALE, scan

st.set_page_config(page_title="Fake Redaction Finder")
st.title("Fake Redaction Finder")
st.write("A black box can hide text from your eyes while leaving it in the file. Upload a PDF to check.")

upload = st.file_uploader("PDF file", type="pdf")
if upload:
    try:
        results = scan(upload)
    except Exception as error:
        st.error(f"Could not read this PDF: {error}")
        st.stop()
    total = sum(len(r["runs"]) for r in results)
    if total:
        st.error(f"{total} piece(s) of hidden text can still be extracted.")
    else:
        st.success("No text found under dark covers. This is not proof the file is safe.")
    for r in results:
        if not r["runs"]:
            continue
        st.subheader(f"Page {r['page']}")
        draw = ImageDraw.Draw(r["image"])
        for run in r["runs"]:
            draw.rectangle([run[k] * SCALE for k in ("x0", "top", "x1", "bottom")], outline="red", width=3)
        st.image(r["image"])
        for run in r["runs"]:
            st.code(run["text"], language=None)
    report = [{"page": r["page"], "text": run["text"]} for r in results for run in r["runs"]]
    st.download_button("Download report (JSON)", json.dumps(report, indent=2), "report.json")
