import os
import tempfile
from langchain_community.document_loaders import PyPDFLoader
from ..utils.helpers import split_text, create_documents_from_chunks
from ..config.settings import Config

class ResumeService:
    @staticmethod
    def validate_file(uploaded_file):
        """
        Validate uploaded file.

        Args:
            uploaded_file: Streamlit uploaded file object

        Returns:
            tuple: (is_valid, error_message)
        """
        if uploaded_file is None:
            return False, "No file uploaded"

        file_size_mb = uploaded_file.size / (1024 * 1024)
        if file_size_mb > Config.MAX_FILE_SIZE_MB:
            return False, f"File size exceeds {Config.MAX_FILE_SIZE_MB} MB limit"

        file_extension = uploaded_file.name.split('.')[-1].lower()
        if file_extension not in Config.ALLOWED_EXTENSIONS:
            return False, f"Only {', '.join(Config.ALLOWED_EXTENSIONS)} files are allowed"

        return True, ""

    @staticmethod
    def process_resume(uploaded_file):
        """
        Process uploaded resume PDF.

        Args:
            uploaded_file: Streamlit uploaded file object

        Returns:
            list: List of Document objects
        """
        # Save to temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
            temp_file.write(uploaded_file.read())
            temp_path = temp_file.name

        try:
            # Load PDF
            loader = PyPDFLoader(temp_path)
            documents = loader.load()

            # Process chunks
            chunks = []
            for doc in documents:
                parts = split_text(
                    doc.page_content,
                    chunk_size=Config.CHUNK_SIZE,
                    overlap=Config.CHUNK_OVERLAP
                )
                chunks.extend(parts)

            # Create documents
            metadata = {"candidate": uploaded_file.name}
            processed_docs = create_documents_from_chunks(chunks, metadata)

            return processed_docs

        finally:
            # Clean up temp file
            os.unlink(temp_path)