import streamlit as st
from file_utils import extract_text_from_pdf, extract_text_from_docx
from ai_service import analyze_resume

# Page Config
st.set_page_config(page_title="Resume Intel AI", layout="wide")

# Sidebar - Session 5 Controls
with st.sidebar:
    st.title("Settings")
    analysis_mode = st.selectbox("Choose Analysis Mode", ["ATS Optimization", "Professional Summary", "Interview Prep"])
    st.info("Upload your resume to get started.")

st.title("🚀 Professional Resume Optimizer")

uploaded_file = st.file_uploader("Upload PDF or DOCX", type=["pdf", "docx"])

if uploaded_file:
    # Extraction Logic
    if uploaded_file.type == "application/pdf":
        text = extract_text_from_pdf(uploaded_file)
    else:
        text = extract_text_from_docx(uploaded_file)

    # Session 5: Tabs for UI Organization
    tab1, tab2 = st.tabs(["📊 Analysis Result", "📑 Raw Text"])

    with tab2:
        st.text_area("Extracted Content", text, height=400)

    with tab1:
        if st.button("Run AI Analysis"):
            with st.spinner("Processing..."):
                result = analyze_resume(text, analysis_mode)
                st.markdown(result)
                
                # Session 5: Download Button
                st.download_button(
                    label="Download Report as Text",
                    data=result,
                    file_name="resume_analysis.txt",
                    mime="text/plain"
                )