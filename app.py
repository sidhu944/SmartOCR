import streamlit as st
import tempfile

from ocr import choose_pipeline
from pdf_handler import extract_pdf_text
from spell_checker import correct_text

st.title("📄 SmartOCR")

st.write("Upload an Image or PDF and extract text.")

uploaded_file = st.file_uploader(
    "Choose a file",
    type=["png", "jpg", "jpeg", "pdf"]
)

if uploaded_file is not None:

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".pdf"):
        st.success("PDF Uploaded")
    else:
        st.image(uploaded_file, caption="Uploaded Image")

    if st.button("Extract Text"):

        if file_name.endswith(".pdf"):

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
            ) as tmp_file:

                tmp_file.write(uploaded_file.read())
                temp_path = tmp_file.name

            extracted_text = extract_pdf_text(temp_path)

        else:

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".png"
            ) as tmp_file:

                tmp_file.write(uploaded_file.read())
                temp_path = tmp_file.name

            extracted_text = choose_pipeline(temp_path)

        st.session_state["ocr_text"] = extracted_text

if "ocr_text" in st.session_state:

    st.subheader("Raw OCR Text")

    st.text_area(
        "OCR Output",
        st.session_state["ocr_text"],
        height=250
    )

    if st.button("Correct Spelling"):

        corrected_text = correct_text(
            st.session_state["ocr_text"]
        )

        st.session_state["corrected_text"] = corrected_text

if "corrected_text" in st.session_state:

    st.subheader("Corrected Text")

    st.text_area(
        "Corrected Output",
        st.session_state["corrected_text"],
        height=250
    )