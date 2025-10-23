"""
LangChain and Chroma setup and management
"""

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
from langchain.schema import Document
from .config import (
    PERSIST_DIR, 
    CHROMA_COLLECTION_NAME, 
    TEMPERATURE, 
    TOP_K, 
    SEED_TEXT
)
from .memory import MemoryManager


class SimpleQAChain:
    """Simple QA Chain that uses LLM with retrieval"""
    
    def __init__(self, llm, retriever):
        self.llm = llm
        self.retriever = retriever
    
    def __call__(self, inputs):
        """Process a question and return an answer"""
        try:
            # Get relevant documents
            docs = self.retriever.get_relevant_documents(inputs["question"])
            context = "\n".join([doc.page_content for doc in docs])
            
            # Create prompt for the LLM
            prompt = f"""Based on the following context, answer the question. If the context doesn't contain relevant information, say so.

Context: {context}

Question: {inputs["question"]}

Answer:"""
            
            # Get response from LLM
            response = self.llm(prompt)
            return {"answer": response}
        except Exception as e:
            return {"answer": f"Error: {str(e)}"}


class LLMChainManager:
    """Manages LangChain components and vector store"""
    
    def __init__(self):
        """Initialize embeddings, vector store, and LLM"""
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.vectordb = None
        self.llm = None
        self.qa_chain = None
        self.memory_manager = None
    
    def initialize(self):
        """Initialize all components"""
        # Initialize vector store
        self.vectordb = Chroma(
            persist_directory=PERSIST_DIR,
            collection_name=CHROMA_COLLECTION_NAME,
            embedding_function=self.embeddings
        )
        
        # Initialize memory manager
        self.memory_manager = MemoryManager(self.vectordb)
        
        # Check if DB is empty and seed if necessary
        if self.memory_manager.get_collection_count() == 0:
            self._seed_database()
        
        # Initialize LLM
        self.llm = Ollama(model="tinyllama")
        
        # Initialize retriever and QA chain
        retriever = self.vectordb.as_retriever(
            search_type="similarity", 
            search_kwargs={"k": TOP_K}
        )
        self.qa_chain = SimpleQAChain(self.llm, retriever)
        
        return self.vectordb, self.qa_chain, self.memory_manager
    
    def _seed_database(self):
        """Seed the database with initial content"""
        print("Seeding vector DB with a small helper document...")
        docs = [Document(page_content=SEED_TEXT, metadata={"source": "seed"})]
        self.vectordb.add_documents(docs)
        self.vectordb.persist()
        print("Seeded.")
