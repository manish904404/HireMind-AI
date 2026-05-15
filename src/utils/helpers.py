from langchain_core.documents import Document

def split_text(text, chunk_size=400, overlap=50):
    """
    Split text into chunks with overlap.

    Args:
        text (str): The text to split
        chunk_size (int): Size of each chunk
        overlap (int): Overlap between chunks

    Returns:
        list: List of text chunks
    """
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

def create_documents_from_chunks(chunks, metadata=None):
    """
    Create Document objects from text chunks.

    Args:
        chunks (list): List of text chunks
        metadata (dict): Metadata to attach to documents

    Returns:
        list: List of Document objects
    """
    if metadata is None:
        metadata = {}
    return [Document(page_content=chunk, metadata=metadata) for chunk in chunks]

def format_docs(docs):
    """
    Format documents for context.

    Args:
        docs (list): List of Document objects

    Returns:
        str: Formatted context string
    """
    return "\n\n".join([doc.page_content for doc in docs])