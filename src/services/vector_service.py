from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from ..config.settings import Config
import os

class VectorService:
    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(model_name=Config.EMBEDDING_MODEL)
        self.persist_dir = Config.PERSIST_DIR
        self.collection_name = Config.COLLECTION_NAME
        # Ensure persist directory exists
        os.makedirs(self.persist_dir, exist_ok=True)

    def create_vectorstore(self, documents):
        """
        Create and persist vectorstore from documents.

        Args:
            documents (list): List of Document objects

        Returns:
            Chroma: Vectorstore instance
        """
        vectorstore = Chroma.from_documents(
            documents=documents,
            embedding=self.embeddings,
            persist_directory=self.persist_dir,
            collection_name=self.collection_name
        )
        return vectorstore

    def get_retriever(self, search_k=None):
        """
        Get retriever from existing vectorstore.

        Args:
            search_k (int): Number of documents to retrieve

        Returns:
            Retriever: Vectorstore retriever
        """
        if search_k is None:
            search_k = Config.SEARCH_K

        db = Chroma(
            persist_directory=self.persist_dir,
            embedding_function=self.embeddings,
            collection_name=self.collection_name
        )

        return db.as_retriever(search_kwargs={"k": search_k})