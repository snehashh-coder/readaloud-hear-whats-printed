import io
import re
import numpy as np
import streamlit as st
from PIL import Image
import easyocr
from gtts import gTTS

st.set_page_config(page_title="ReadAloud: Hear What's Printed", page_icon="🔊")
st.title("🔊 ReadAloud: Hear What's Printed")
st.write("Upload a photo of a medicine strip, bill, or notice to read it aloud.")

@st.cache_resource
def load_reader():
    return easyocr.Reader(["en"])

def extract_priority_text(text: str) -> str:
    priority = []
    patterns = [
        r"(exp(?:iry)?\.?\s*[:\-]?\s*[\w/\-]+)",
        r"(dose|dosage|mg|ml)\s*[:\-]?\s*[\w\s/\-]{0,20}",
        r"(total|amount|rs\.?|inr|₹)\s*[:\-]?\s*[\d,\.]+",
    ]
    for pattern in patterns:
        matches = re.findall(pattern, text, flags=re.IGNORECASE)
        for m in matches:
            priority.append(m if isinstance(m, str) else " ".join(m))
    return " ".join(priority)

uploaded = st.file_uploader("Upload an image (JPG/PNG)", type=["jpg", "jpeg", "png"])

if uploaded is not None:
    image = Image.open(uploaded).convert("RGB")
    st.image(image, caption="Uploaded image", use_container_width=True)

    with st.spinner("Reading text from the image..."):
        reader = load_reader()
        results = reader.readtext(np.array(image), detail=0)
        full_text = " ".join(results).strip()

    if not full_text:
        st.warning("No readable text found. Try a clearer photo with better lighting.")
    else:
        priority = extract_priority_text(full_text)
        spoken_text = f"Important details: {priority}. Full text: {full_text}" if priority else full_text

        if priority:
            st.subheader("⭐ Important Details First")
            st.info(priority)

        st.subheader("Extracted Text")
        st.write(full_text)

        with st.spinner("Generating audio..."):
            tts = gTTS(text=spoken_text, lang="en")
            audio_fp = io.BytesIO()
            tts.write_to_fp(audio_fp)
            audio_fp.seek(0)

        st.subheader("Listen")
        st.audio(audio_fp, format="audio/mp3")
## How to run
```bash
pip install -r requirements.txt
streamlit run app.py
