import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # API Keys
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    # Model Settings
    EMBEDDING_MODEL = "all-MiniLM-L6-v2"
    LLM_MODEL = "llama-3.1-8b-instant"

    # Vector DB Settings
    PERSIST_DIR = "./data/chroma_db"
    COLLECTION_NAME = "resume_collection"

    # App Settings
    PAGE_TITLE = "HireMind AI"
    LAYOUT = "wide"

    # File Upload Settings
    MAX_FILE_SIZE_MB = 3
    ALLOWED_EXTENSIONS = ["pdf"]

    # Retrieval Settings
    SEARCH_K = 4
    CHUNK_SIZE = 400
    CHUNK_OVERLAP = 50