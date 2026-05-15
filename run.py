#!/usr/bin/env python3
"""
HireMind AI - Smart Resume Screener
Main Streamlit application.
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
print("Python path:", sys.path)
print("Current dir:", os.getcwd())

# Import and run the main app
import streamlit as st
from src.config.settings import Config
from src.services.resume_service import ResumeService
from src.services.vector_service import VectorService
from src.services.llm_service import LLMService
from src.services.action_service import ActionService
from src.utils.helpers import format_docs

# Page configuration
st.set_page_config(
    page_title=Config.PAGE_TITLE,
    layout=Config.LAYOUT
)

st.title("🚀 HireMind AI")

# Initialize services
vector_service = VectorService()
llm_service = LLMService()
action_service = ActionService()

# Custom CSS for file uploader
st.markdown("""
<style>
[data-testid="stFileUploader"] section {
    padding: 1rem;
}

[data-testid="stFileUploaderDropzoneInstructions"] div {
    display: none;
}

[data-testid="stFileUploaderDropzone"]::before {
    content: "Upload Candidate Resume (PDF Only • Max 3 MB)";
    font-size: 18px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)

# File uploader
uploaded_file = st.file_uploader(
    "Upload Resume",
    type=Config.ALLOWED_EXTENSIONS,
    label_visibility="collapsed"
)

if uploaded_file is not None:
    is_valid, error_msg = ResumeService.validate_file(uploaded_file)
    if not is_valid:
        st.error(f"❌ {error_msg}")
        st.stop()

# Job requirements input
job_requirement = st.text_area("Enter Job Requirements")

# Analyze button
if st.button("Analyze Candidate"):
    if uploaded_file and job_requirement:
        with st.spinner("Processing resume..."):
            # Process resume
            documents = ResumeService.process_resume(uploaded_file)

            # Create vectorstore
            vectorstore = vector_service.create_vectorstore(documents)

            # Get retriever
            retriever = vector_service.get_retriever()

            # Create analysis chain
            analysis_chain = llm_service.create_analysis_chain(retriever, format_docs)

            # Analyze
            result = analysis_chain.invoke(job_requirement)

        st.subheader("📊 Candidate Analysis")
        st.markdown(result)
        st.success("✅ Resume Stored Successfully")
    else:
        st.warning("⚠️ Upload Resume and Enter Job Requirements")

st.divider()

st.subheader("💬 Chat With Resume")

candidate_query = st.text_input("Ask anything about candidate")

if st.button("Ask AI"):
    if candidate_query:
        with st.spinner("Searching resume..."):
            # Get retriever
            retriever = vector_service.get_retriever(search_k=3)

            # Create chat chain
            chat_chain = llm_service.create_chat_chain(retriever, format_docs)

            # Get response
            response = chat_chain.invoke(candidate_query)

        st.write(response.content)
    else:
        st.warning("⚠️ Enter a question about the candidate")

st.divider()

st.subheader("⚡ AI Action Mode")

action_query = st.text_input("Example: Send email to selected candidate")

if st.button("Run Action"):
    if action_query:
        action = action_service.router(action_query)

        if action == "email":
            result = action_service.send_email("candidate@gmail.com", "SELECTED")
            st.success(result)

        elif action == "calendar":
            slots = action_service.check_calendar()
            st.write("📅 Available Interview Slots")
            for slot in slots:
                st.write(f"✅ {slot}")

        else:
            with st.spinner("Processing..."):
                response = llm_service.invoke_simple(action_query)
            st.write(response.content)
    else:
        st.warning("⚠️ Enter an action command")