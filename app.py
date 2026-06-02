import streamlit as st
from ocr import choose_pipeline
import tempfile

st.title("📄 SmartOCR")

st.write("Upload an image and extract text using OCR.")

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:

    st.image(uploaded_file, caption="Uploaded Image")

    if st.button("Extract Text"):

        with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp_file:
            tmp_file.write(uploaded_file.read())
            temp_path = tmp_file.name

        extracted_text = choose_pipeline(temp_path)

        st.subheader("Extracted Text")

        st.text_area(
            "OCR Output",
            extracted_text,
            height=300
        )