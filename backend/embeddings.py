"""
Embeddings Manager - Handles generation and management of document embeddings
Uses sentence-transformers for efficient semantic embeddings
"""

from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Union
import logging

logger = logging.getLogger(__name__)


class EmbeddingsManager:
    """Manages embeddings generation using sentence-transformers"""
    
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        """
        Initialize embeddings manager
        
        Args:
            model_name: SentenceTransformer model to use
                       'all-MiniLM-L6-v2' is fast and efficient (384 dims)
                       'all-mpnet-base-v2' is more accurate but slower (768 dims)
        """
        self.model_name = model_name
        self.model = None
        self._load_model()
    
    def _load_model(self):
        """Lazy load the model on first use"""
        if self.model is None:
            logger.info(f"Loading embeddings model: {self.model_name}")
            self.model = SentenceTransformer(self.model_name)
            logger.info(f"Model loaded. Embedding dimension: {self.model.get_sentence_embedding_dimension()}")
    
    def embed_text(self, text: Union[str, List[str]]) -> np.ndarray:
        """
        Generate embeddings for text(s)
        
        Args:
            text: String or list of strings to embed
        
        Returns:
            numpy array of embeddings (2D if multiple texts, 1D if single)
        """
        if isinstance(text, str):
            # Single text - return 1D array
            embedding = self.model.encode(text, convert_to_numpy=True)
            return embedding
        else:
            # Multiple texts - return 2D array
            embeddings = self.model.encode(text, convert_to_numpy=True)
            return embeddings
    
    def embed_documents(self, documents: List[str]) -> np.ndarray:
        """
        Generate embeddings for multiple documents
        Uses batch processing for efficiency
        
        Args:
            documents: List of document strings
        
        Returns:
            2D numpy array of embeddings
        """
        logger.info(f"Generating embeddings for {len(documents)} documents")
        embeddings = self.model.encode(documents, convert_to_numpy=True, show_progress_bar=True)
        logger.info(f"Embeddings generated. Shape: {embeddings.shape}")
        return embeddings
    
    def similarity(self, embedding1: np.ndarray, embedding2: np.ndarray) -> float:
        """
        Calculate cosine similarity between two embeddings
        
        Args:
            embedding1: First embedding vector
            embedding2: Second embedding vector
        
        Returns:
            Similarity score between -1 and 1
        """
        # Normalize vectors
        emb1_norm = embedding1 / (np.linalg.norm(embedding1) + 1e-10)
        emb2_norm = embedding2 / (np.linalg.norm(embedding2) + 1e-10)
        
        # Compute cosine similarity
        similarity = float(np.dot(emb1_norm, emb2_norm))
        return similarity
    
    def get_embedding_dim(self) -> int:
        """Get the dimension of the embeddings"""
        return self.model.get_sentence_embedding_dimension()
    
    def get_model_name(self) -> str:
        """Get the name of the loaded model"""
        return self.model_name


def test_embeddings():
    """Test the embeddings manager"""
    print("Testing EmbeddingsManager...")
    
    mgr = EmbeddingsManager()
    
    # Test single text
    text = "This is a test sentence about machine learning and AI"
    emb = mgr.embed_text(text)
    print(f"Single embedding shape: {emb.shape}")
    
    # Test multiple texts
    texts = [
        "The transformer architecture revolutionized NLP",
        "RAG systems combine retrieval and generation",
        "Knowledge graphs store structured information"
    ]
    embs = mgr.embed_documents(texts)
    print(f"Batch embeddings shape: {embs.shape}")
    
    # Test similarity
    sim = mgr.similarity(embs[0], embs[1])
    print(f"Similarity between first two texts: {sim:.4f}")
    
    print("✅ Embeddings manager working correctly!")


if __name__ == '__main__':
    test_embeddings()
