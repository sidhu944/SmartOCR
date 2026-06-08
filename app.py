import streamlit as st
import tempfile

from ocr import choose_pipeline
from pdf_handler import extract_pdf_text
from translation import translate_text
from keyword_search import search_keyword
from pdf_export import create_pdf

st.set_page_config(
    page_title="SmartOCR",
    page_icon="📄",
    layout="wide"
)

st.markdown("""
<style>

.main {
    background-color: #0f172a;
}

h1 {
    color: white;
    text-align: center;
}

h2, h3 {
    color: #e2e8f0;
}

.stButton > button {
    background-color: #10b981;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #059669;
}

.stDownloadButton > button {
    background-color: #3b82f6;
    color: white;
    border-radius: 10px;
}

.stTextArea textarea {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


st.markdown("""
<h1>📄 SmartOCR</h1>
<p style='text-align:center; color:#94a3b8; font-size:18px;'>
Extract Text • Translate • Search • Export
</p>
""", unsafe_allow_html=True)

language = st.selectbox(
    "Select Translation Language",
    [
        "en",   # English
        "hi",   # Hindi
        "kn",   # Kannada
        "ml",   # Malayalam
        "ta"    # Tamil
    ]
)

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
        height=300
    )

    st.download_button(
    label="Download OCR Text (.txt)",
    data=st.session_state["ocr_text"],
    file_name="ocr_output.txt",
    mime="text/plain"
    )

    
    pdf_file = create_pdf(
    st.session_state["ocr_text"],
    "ocr_output.pdf"
    )

    with open(pdf_file, "rb") as file:

        st.download_button(
            label="Download OCR Text (.pdf)",
            data=file,
            file_name="ocr_output.pdf",
            mime="application/pdf"
        )
    

    keyword = st.text_input(
        "Enter Keyword to Search"
    )

    if st.button("Search Keyword"):

        matches = search_keyword(
            st.session_state["ocr_text"],
            keyword
        )

        st.success(
            f"Keyword found {len(matches)} time(s)"
        )

        if len(matches) > 0:

            st.subheader("Matching Lines")

            for line in matches:

                st.write(line)

        else:

            st.warning(
                "Keyword not found"
            )

    if st.button("Translate Text"):

        translated_text = translate_text(
            st.session_state["ocr_text"],
            language
        )

        st.session_state["translated_text"] = translated_text


if "translated_text" in st.session_state:

    st.subheader("Translated Text")

    st.text_area(
        "Translation",
        st.session_state["translated_text"],
        height=300
    )