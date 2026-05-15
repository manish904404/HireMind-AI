import pytest
from src.utils.helpers import split_text, create_documents_from_chunks, format_docs
from langchain_core.documents import Document

def test_split_text():
    text = "This is a test text for splitting."
    chunks = split_text(text, chunk_size=10, overlap=5)
    assert len(chunks) > 0
    assert all(len(chunk) <= 10 for chunk in chunks)

def test_create_documents_from_chunks():
    chunks = ["Chunk 1", "Chunk 2"]
    metadata = {"source": "test"}
    docs = create_documents_from_chunks(chunks, metadata)
    assert len(docs) == 2
    assert all(isinstance(doc, Document) for doc in docs)
    assert all(doc.metadata == metadata for doc in docs)

def test_format_docs():
    docs = [
        Document(page_content="Content 1"),
        Document(page_content="Content 2")
    ]
    formatted = format_docs(docs)
    assert "Content 1" in formatted
    assert "Content 2" in formatted
    assert "\n\n" in formatted