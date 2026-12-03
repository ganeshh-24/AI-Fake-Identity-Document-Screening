import hashlib
import io
import re
from datetime import datetime

import streamlit as st
from PIL import Image, ImageChops, ImageStat

try:
    import pytesseract
    OCR_AVAILABLE = True
except ImportError:
    OCR_AVAILABLE = False

try:
    import fitz  # PyMuPDF
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False


st.set_page_config(page_title="AI Identity & Document Screening", page_icon="🔎", layout="wide")

st.title("🔎 AI-Based Fake Identity & Document Screening System")
st.caption("SIH 2026 • Team Innovators • Problem Statement ID: 26188")
st.warning(
    "Prototype/demo only. This tool does not prove that an identity document is genuine. "
    "A trained, authorized reviewer must make the final decision."
)

with st.sidebar:
    st.header("Screening overview")
    st.write("1. Document ingestion")
    st.write("2. OCR text extraction")
    st.write("3. Basic consistency checks")
    st.write("4. SHA-256 integrity fingerprint")
    st.write("5. Risk score and human review")

uploaded = st.file_uploader(
    "Upload an identity document for demo screening",
    type=["png", "jpg", "jpeg", "pdf"],
    help="Use only a test/sample document that you are authorized to process. Avoid uploading real personal documents."
)

def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def extract_text(data: bytes, filename: str) -> str:
    suffix = filename.lower().rsplit(".", 1)[-1]
    if suffix == "pdf":
        if not PDF_AVAILABLE:
            return ""
        doc = fitz.open(stream=data, filetype="pdf")
        return "\n".join(page.get_text() for page in doc)
    if not OCR_AVAILABLE:
        return ""
    image = Image.open(io.BytesIO(data)).convert("RGB")
    return pytesseract.image_to_string(image)

def image_basic_checks(data: bytes, filename: str):
    if filename.lower().endswith(".pdf"):
        return []
    try:
        image = Image.open(io.BytesIO(data)).convert("RGB")
        width, height = image.size
        findings = []
        if min(width, height) < 300:
            findings.append("Low image resolution may reduce text-reading reliability.")
        if width / max(height, 1) > 2.2 or height / max(width, 1) > 2.2:
            findings.append("Unusual image aspect ratio; check whether the document is fully visible.")
        return findings
    except Exception:
        return ["The image could not be inspected."]

def score_document(text: str, image_findings):
    score = 0
    reasons = []
    normalized = re.sub(r"\s+", " ", text).strip().lower()

    if not text.strip():
        score += 25
        reasons.append("No readable text extracted. OCR may be unavailable or the file may be unclear.")
    else:
        if len(normalized) < 35:
            score += 15
            reasons.append("Very little text was extracted; manual review is recommended.")
        date_like = re.findall(r"\b(?:\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{4}-\d{2}-\d{2})\b", normalized)
        if len(date_like) > 4:
            score += 10
            reasons.append("Several date-like values were detected; check field consistency.")
        if re.search(r"\b(sample|specimen|demo|dummy)\b", normalized):
            score += 5
            reasons.append("The text contains a sample/demo marker.")

    for finding in image_findings:
        score += 10
        reasons.append(finding)

    return min(score, 100), reasons

if uploaded:
    data = uploaded.getvalue()
    file_hash = sha256_bytes(data)

    left, right = st.columns(2)
    with left:
        st.subheader("File details")
        st.write("**Filename:**", uploaded.name)
        st.write("**File size:**", f"{len(data):,} bytes")
        st.write("**SHA-256 fingerprint:**")
        st.code(file_hash, language="text")
        st.caption("The hash is an integrity fingerprint for this uploaded file; it does not establish government-issued authenticity.")

    with right:
        st.subheader("Document preview")
        if uploaded.name.lower().endswith(".pdf"):
            st.info("PDF uploaded. Text extraction will be attempted if the PDF library is installed.")
        else:
            st.image(data, use_container_width=True)

    with st.spinner("Screening document..."):
        text = extract_text(data, uploaded.name)
        image_findings = image_basic_checks(data, uploaded.name)
        risk, reasons = score_document(text, image_findings)

    st.divider()
    st.subheader("OCR / extracted text")
    if text.strip():
        st.text_area("Extracted content (review carefully)", text, height=180)
    else:
        st.info(
            "No text was extracted. Install the required OCR/PDF tools as described in README.md, "
            "or use a clear test image."
        )

    st.subheader("Screening result")
    c1, c2 = st.columns(2)
    with c1:
        st.metric("Prototype risk indicator", f"{risk}/100")
    with c2:
        if risk < 20:
            st.success("LOW INDICATOR — still requires human verification")
        elif risk < 50:
            st.warning("MEDIUM INDICATOR — manual review recommended")
        else:
            st.error("HIGH INDICATOR — prioritize authorized manual review")

    if reasons:
        st.write("**Reasons / review flags:**")
        for reason in reasons:
            st.write("•", reason)
    else:
        st.write("No basic prototype flags were triggered. This is not proof of authenticity.")

    st.info(
        "Next verification stage (future scope): compare trusted issuer records, validate signed "
        "document/chip data where legally supported, and route suspicious cases to authorized officials."
    )
    report = f"""AI-Based Fake Identity & Document Screening System
Generated: {datetime.now().isoformat(timespec='seconds')}
Filename: {uploaded.name}
SHA-256: {file_hash}
Prototype risk indicator: {risk}/100
Flags:
{chr(10).join('- ' + r for r in reasons) if reasons else '- No basic flags triggered'}
NOTE: Prototype result only; not proof of authenticity. Human review required.
"""
    st.download_button("Download screening summary", report, file_name="screening_summary.txt")
else:
    st.info("Upload a permitted sample document to begin the demo.")
    st.markdown("**Prototype modules:** document ingestion • OCR • basic checks • SHA-256 fingerprint • risk indicator • human review")
