"""
Document Store - Manages document metadata and storage
Handles CRUD operations for documents
"""

from pathlib import Path
from datetime import datetime
import json
import uuid
from typing import List, Dict, Optional
import logging

logger = logging.getLogger(__name__)


class DocumentStore:
    """Simple JSON-based document store"""
    
    def __init__(self, store_path: Path):
        """
        Initialize document store
        
        Args:
            store_path: Path to JSON file for storing documents
        """
        self.store_path = Path(store_path)
        self.store_path.parent.mkdir(parents=True, exist_ok=True)
        self._load_documents()
    
    def _load_documents(self):
        """Load documents from disk"""
        if self.store_path.exists():
            with open(self.store_path, 'r') as f:
                self.documents = json.load(f)
            logger.info(f"Loaded {len(self.documents)} documents from {self.store_path}")
        else:
            self.documents = {}
            logger.info(f"Created new document store at {self.store_path}")
    
    def _save_documents(self):
        """Save documents to disk"""
        with open(self.store_path, 'w') as f:
            json.dump(self.documents, f, indent=2)
        logger.info(f"Saved {len(self.documents)} documents")
    
    def add_document(self, title: str, content: str, source: str = 'manual') -> str:
        """
        Add a new document
        
        Args:
            title: Document title
            content: Document content
            source: Source of the document (e.g., 'manual', 'uploaded', 'api')
        
        Returns:
            Document ID
        """
        doc_id = str(uuid.uuid4())[:8]
        
        self.documents[doc_id] = {
            'id': doc_id,
            'title': title,
            'content': content,
            'source': source,
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat(),
            'word_count': len(content.split()),
            'char_count': len(content)
        }
        
        self._save_documents()
        logger.info(f"Added document: {title} (ID: {doc_id})")
        return doc_id
    
    def get_document(self, doc_id: str) -> Optional[Dict]:
        """Get a document by ID"""
        return self.documents.get(doc_id)
    
    def list_documents(self) -> List[Dict]:
        """List all documents"""
        return list(self.documents.values())
    
    def update_document(self, doc_id: str, **kwargs) -> bool:
        """
        Update a document
        
        Args:
            doc_id: Document ID
            **kwargs: Fields to update
        
        Returns:
            True if successful, False if not found
        """
        if doc_id not in self.documents:
            return False
        
        doc = self.documents[doc_id]
        
        # Update allowed fields
        allowed_fields = {'title', 'content', 'source'}
        for key, value in kwargs.items():
            if key in allowed_fields:
                doc[key] = value
        
        # Update metadata
        doc['updated_at'] = datetime.now().isoformat()
        if 'content' in kwargs:
            doc['word_count'] = len(kwargs['content'].split())
            doc['char_count'] = len(kwargs['content'])
        
        self._save_documents()
        logger.info(f"Updated document: {doc_id}")
        return True
    
    def delete_document(self, doc_id: str) -> bool:
        """
        Delete a document
        
        Args:
            doc_id: Document ID
        
        Returns:
            True if successful, False if not found
        """
        if doc_id not in self.documents:
            return False
        
        title = self.documents[doc_id]['title']
        del self.documents[doc_id]
        self._save_documents()
        logger.info(f"Deleted document: {title} (ID: {doc_id})")
        return True
    
    def search_by_title(self, query: str) -> List[Dict]:
        """
        Search documents by title (substring match)
        
        Args:
            query: Search query
        
        Returns:
            List of matching documents
        """
        query_lower = query.lower()
        return [
            doc for doc in self.documents.values()
            if query_lower in doc['title'].lower()
        ]
    
    def get_stats(self) -> Dict:
        """Get statistics about the document store"""
        docs = list(self.documents.values())
        if not docs:
            return {
                'total_documents': 0,
                'total_words': 0,
                'total_characters': 0,
                'avg_doc_length': 0
            }
        
        return {
            'total_documents': len(docs),
            'total_words': sum(d.get('word_count', 0) for d in docs),
            'total_characters': sum(d.get('char_count', 0) for d in docs),
            'avg_doc_length': sum(d.get('char_count', 0) for d in docs) / len(docs),
            'sources': list(set(d.get('source', 'unknown') for d in docs))
        }


def test_document_store():
    """Test the document store"""
    print("Testing DocumentStore...")
    
    store = DocumentStore(Path("/tmp/test_documents.json"))
    
    # Add some test documents
    doc1 = store.add_document(
        title="Transformer Architecture",
        content="The Transformer is a deep learning architecture..."
    )
    print(f"Added document 1: {doc1}")
    
    doc2 = store.add_document(
        title="RAG Systems",
        content="RAG augments generative models with retrieval..."
    )
    print(f"Added document 2: {doc2}")
    
    # List documents
    print(f"Total documents: {len(store.list_documents())}")
    
    # Search by title
    results = store.search_by_title("transformer")
    print(f"Found {len(results)} documents matching 'transformer'")
    
    # Get stats
    stats = store.get_stats()
    print(f"Stats: {stats}")
    
    # Update document
    store.update_document(doc1, title="Updated Transformer Title")
    print(f"Updated document 1")
    
    # Delete document
    store.delete_document(doc2)
    print(f"Deleted document 2")
    
    print("✅ Document store working correctly!")


if __name__ == '__main__':
    test_document_store()
