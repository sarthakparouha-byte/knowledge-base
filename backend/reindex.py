import os
import sys
from pathlib import Path

# Add backend to path
sys.path.append(str(Path(__file__).parent))

from embeddings import EmbeddingsManager
from documents import DocumentStore
from search import SemanticSearch

def reindex_all():
    print("Re-indexing all documents...")
    DATA_DIR = Path(__file__).parent.parent / "data"
    
    embeddings_mgr = EmbeddingsManager()
    doc_store = DocumentStore(DATA_DIR / "documents.json")
    search_engine = SemanticSearch(embeddings_mgr, DATA_DIR)
    
    # Clear existing index
    search_engine._create_new_index()
    
    docs = doc_store.list_documents()
    print(f"Found {len(docs)} documents to re-index.")
    
    for doc in docs:
        print(f"Indexing: {doc['title']} ({doc['id']})")
        embeddings = embeddings_mgr.embed_text(doc['content'])
        search_engine.add_document_embeddings(doc['id'], embeddings, doc['content'], title=doc['title'])
    
    print("✅ Re-indexing complete!")

if __name__ == "__main__":
    reindex_all()
