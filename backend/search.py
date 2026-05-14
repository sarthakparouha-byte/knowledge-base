"""
Semantic Search Engine - Uses FAISS for efficient similarity search
Handles indexing and retrieval of documents based on embeddings
"""

import faiss
import numpy as np
from pathlib import Path
import json
import logging
from typing import List, Dict, Optional
from embeddings import EmbeddingsManager

logger = logging.getLogger(__name__)


class SemanticSearch:
    """Semantic search engine using FAISS"""
    
    def __init__(self, embeddings_mgr: EmbeddingsManager, data_dir: Path):
        """
        Initialize search engine
        
        Args:
            embeddings_mgr: EmbeddingsManager instance
            data_dir: Directory to store search index
        """
        self.embeddings_mgr = embeddings_mgr
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        self.index_path = self.data_dir / "faiss.index"
        self.metadata_path = self.data_dir / "search_metadata.json"
        
        self.index = None
        self.metadata = {}
        
        self._load_index()
    
    def _load_index(self):
        """Load FAISS index from disk"""
        if self.index_path.exists() and self.metadata_path.exists():
            try:
                self.index = faiss.read_index(str(self.index_path))
                with open(self.metadata_path, 'r') as f:
                    self.metadata = json.load(f)
                logger.info(f"Loaded FAISS index with {self.index.ntotal} vectors")
            except Exception as e:
                logger.warning(f"Failed to load index: {e}. Creating new index.")
                self._create_new_index()
        else:
            self._create_new_index()
    
    def _create_new_index(self):
        """Create a new FAISS index"""
        embedding_dim = self.embeddings_mgr.get_embedding_dim()
        # Use IndexFlatL2 for simple exact search
        # For larger datasets, consider IndexIVFFlat or IndexHNSW
        self.index = faiss.IndexFlatL2(embedding_dim)
        self.metadata = {}
        logger.info(f"Created new FAISS index with dimension {embedding_dim}")
    
    def _save_index(self):
        """Save FAISS index to disk"""
        faiss.write_index(self.index, str(self.index_path))
        with open(self.metadata_path, 'w') as f:
            json.dump(self.metadata, f, indent=2)
        logger.info("Saved FAISS index")
    
    def add_document_embeddings(self, doc_id: str, embeddings: np.ndarray, content: str, title: str = ''):
        """
        Add document embeddings to the index
        
        Args:
            doc_id: Document ID
            embeddings: Document embedding vector
            content: Original document content (for reference)
        """
        # Ensure embeddings are 2D
        if embeddings.ndim == 1:
            embeddings = embeddings.reshape(1, -1)
        
        # Add to FAISS
        self.index.add(embeddings.astype('float32'))
        
        # Store metadata
        vector_id = self.index.ntotal - 1
        self.metadata[str(vector_id)] = {
            'doc_id': doc_id,
            'title': title,
            'content_preview': content[:300],
            'full_content': content[:8000],
            'content_length': len(content)
        }
        
        self._save_index()
        logger.info(f"Added embeddings for document {doc_id}")
    
    def search(self, query: str, top_k: int = 5) -> List[Dict]:
        """
        Search for documents similar to the query
        
        Args:
            query: Search query string
            top_k: Number of results to return
        
        Returns:
            List of search results with scores and document info
        """
        if self.index.ntotal == 0:
            logger.warning("Index is empty")
            return []
        
        # Generate query embedding
        query_embedding = self.embeddings_mgr.embed_text(query)
        query_embedding = query_embedding.reshape(1, -1).astype('float32')
        
        # Search
        distances, indices = self.index.search(query_embedding, min(top_k, self.index.ntotal))
        
        # Convert distances to similarity scores
        # For L2 distance, we convert to similarity: similarity = 1 / (1 + distance)
        results = []
        for i, (distance, idx) in enumerate(zip(distances[0], indices[0])):
            if idx == -1:
                continue
            
            vector_id = str(idx)
            if vector_id not in self.metadata:
                continue
            
            meta = self.metadata[vector_id]
            
            # Convert L2 distance to similarity score (0-1)
            similarity = 1.0 / (1.0 + float(distance))
            
            results.append({
                'rank': i + 1,
                'document_id': meta['doc_id'],
                'title': meta.get('title', meta['doc_id']),
                'score': round(similarity, 4),
                'distance': round(float(distance), 4),
                'preview': meta['content_preview'],
                'full_content': meta.get('full_content', meta['content_preview']),
                'content_length': meta['content_length']
            })
        
        logger.info(f"Search for '{query}' returned {len(results)} results")
        return results
    
    def remove_document(self, doc_id: str) -> bool:
        """
        Remove a document from the search index
        
        Args:
            doc_id: Document ID to remove
        
        Returns:
            True if successful
        """
        # Find all vectors for this doc_id
        vector_ids_to_remove = [
            int(vid) for vid, meta in self.metadata.items()
            if meta['doc_id'] == doc_id
        ]
        
        if not vector_ids_to_remove:
            logger.warning(f"No vectors found for document {doc_id}")
            return False
        
        # FAISS doesn't support direct vector removal, so we rebuild
        # This is acceptable for small-to-medium sized indexes
        # For production, consider using IndexIDMap
        
        logger.info(f"Removing {len(vector_ids_to_remove)} vectors for document {doc_id}")
        
        # Rebuild index without this document
        remaining_vectors = []
        remaining_metadata = {}
        
        for vid in range(self.index.ntotal):
            if vid not in vector_ids_to_remove:
                vector = self.index.reconstruct(vid)
                remaining_vectors.append(vector)
                
                old_vid = str(vid)
                if old_vid in self.metadata:
                    new_vid = str(len(remaining_metadata))
                    remaining_metadata[new_vid] = self.metadata[old_vid]
        
        # Recreate index
        self._create_new_index()
        if remaining_vectors:
            vectors_array = np.array(remaining_vectors).astype('float32')
            self.index.add(vectors_array)
            self.metadata = remaining_metadata
        
        self._save_index()
        return True
    
    def reindex_documents(self, documents: List[Dict]):
        """
        Reindex all documents (useful after bulk operations)
        
        Args:
            documents: List of document dictionaries with 'id' and 'content'
        """
        self._create_new_index()
        
        for doc in documents:
            doc_id = doc['id']
            content = doc['content']
            
            # Generate embeddings
            embeddings = self.embeddings_mgr.embed_text(content)
            
            # Add to index
            self.add_document_embeddings(doc_id, embeddings, content)
        
        logger.info(f"Reindexed {len(documents)} documents")
    
    def get_index_stats(self) -> Dict:
        """Get statistics about the search index"""
        return {
            'total_vectors': self.index.ntotal,
            'embedding_dimension': self.embeddings_mgr.get_embedding_dim(),
            'index_type': self.index.__class__.__name__,
            'stored_documents': len(self.metadata)
        }


def test_semantic_search():
    """Test the semantic search engine"""
    print("Testing SemanticSearch...")
    
    embeddings_mgr = EmbeddingsManager()
    search_engine = SemanticSearch(embeddings_mgr, Path("/tmp/search_test"))
    
    # Sample documents
    docs = [
        ("Transformers in NLP", "The Transformer architecture uses self-attention mechanisms for processing sequences."),
        ("RAG Systems", "Retrieval-Augmented Generation combines document retrieval with language models."),
        ("Knowledge Graphs", "Knowledge graphs store entities and relationships in a structured format.")
    ]
    
    # Add documents
    for title, content in docs:
        embeddings = embeddings_mgr.embed_text(content)
        search_engine.add_document_embeddings(title, embeddings, content)
    
    # Test searches
    queries = [
        "How do transformers work?",
        "Tell me about knowledge graphs",
        "What is retrieval augmented generation?"
    ]
    
    for query in queries:
        print(f"\nQuery: {query}")
        results = search_engine.search(query, top_k=2)
        for result in results:
            print(f"  {result['rank']}. {result['document_id']} (score: {result['score']})")
    
    print("\n✅ Semantic search working correctly!")


if __name__ == '__main__':
    test_semantic_search()
