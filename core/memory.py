"""
Document management and vector store operations
"""

from langchain.schema import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from .config import CHUNK_SIZE, CHUNK_OVERLAP


class MemoryManager:
    """Handles document additions and vector store operations"""
    
    def __init__(self, vectordb):
        """Initialize with a vector database instance"""
        self.vectordb = vectordb
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE, 
            chunk_overlap=CHUNK_OVERLAP
        )
    
    def add_text_to_vectorstore(self, text, metadata=None):
        """Split a long text and add to vectorstore."""
        splits = self.splitter.split_text(text)
        docs = [Document(page_content=s, metadata=(metadata or {})) for s in splits]
        self.vectordb.add_documents(docs)
        self.vectordb.persist()
        print(f"Added {len(docs)} chunks to vector store.")
        return len(docs)
    
    def add_document(self, document_path, metadata=None):
        """Add a document from file to vector store"""
        try:
            with open(document_path, 'r', encoding='utf-8') as file:
                content = file.read()
            
            file_metadata = metadata or {}
            file_metadata['source'] = document_path
            
            return self.add_text_to_vectorstore(content, file_metadata)
        except Exception as e:
            print(f"Error reading file {document_path}: {e}")
            return 0
    
    def get_collection_count(self):
        """Get the number of documents in the collection"""
        try:
            return len(self.vectordb._collection.get()["ids"])
        except Exception:
            return 0
