"""
Main Flask API for the Knowledge Base Application
Provides endpoints for document management, semantic search, and AI features
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from pathlib import Path
import json
from datetime import datetime
import os
from dotenv import load_dotenv

from embeddings import EmbeddingsManager
from documents import DocumentStore
from search import SemanticSearch
from ai_client import AIClient
import docx
from werkzeug.utils import secure_filename

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Initialize services
DATA_DIR = Path(__file__).parent.parent / "data"
DATA_DIR.mkdir(exist_ok=True)

embeddings_mgr = EmbeddingsManager()
doc_store = DocumentStore(DATA_DIR / "documents.json")
search_engine = SemanticSearch(embeddings_mgr, DATA_DIR)
ai_client = AIClient()


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Knowledge Base API',
        'timestamp': datetime.now().isoformat()
    })


@app.route('/api/documents', methods=['GET'])
def list_documents():
    """List all documents in the knowledge base"""
    try:
        docs = doc_store.list_documents()
        return jsonify({
            'success': True,
            'documents': docs,
            'count': len(docs)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/documents', methods=['POST'])
def add_document():
    """Add a new document to the knowledge base"""
    try:
        data = request.get_json()
        
        if not data.get('title') or not data.get('content'):
            return jsonify({'success': False, 'error': 'Title and content required'}), 400
        
        # Create document
        doc_id = doc_store.add_document(
            title=data['title'],
            content=data['content'],
            source=data.get('source', 'manual')
        )
        
        # Generate embeddings
        embeddings = embeddings_mgr.embed_text(data['content'])
        
        # Save embeddings
        search_engine.add_document_embeddings(doc_id, embeddings, data['content'], title=data['title'])
        
        return jsonify({
            'success': True,
            'document_id': doc_id,
            'message': f'Document "{data["title"]}" added successfully'
        }), 201
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/documents/upload', methods=['POST'])
def upload_document():
    """Upload and parse a PDF or DOCX file"""
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file part'}), 400
            
        file = request.files['file']
        source = request.form.get('source', 'uploaded')
        title = request.form.get('title', file.filename)
        
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No selected file'}), 400
            
        content = ""
        filename = secure_filename(file.filename)
        
        if filename.lower().endswith('.pdf'):
            import pypdf
            pdf_reader = pypdf.PdfReader(file)
            for page in pdf_reader.pages:
                content += page.extract_text() + "\n"
        elif filename.lower().endswith('.docx'):
            doc = docx.Document(file)
            for para in doc.paragraphs:
                content += para.text + "\n"
        elif filename.lower().endswith('.txt'):
            content = file.read().decode('utf-8')
        else:
            return jsonify({'success': False, 'error': 'Unsupported file type. Please upload PDF, DOCX, or TXT.'}), 400
            
        if not content.strip():
            return jsonify({'success': False, 'error': 'Could not extract text from the file.'}), 400
            
        # Create document
        doc_id = doc_store.add_document(
            title=title,
            content=content,
            source=source
        )
        
        # Generate embeddings
        embeddings = embeddings_mgr.embed_text(content)
        
        # Save embeddings
        search_engine.add_document_embeddings(doc_id, embeddings, content, title=title)
        
        return jsonify({
            'success': True,
            'document_id': doc_id,
            'message': f'File "{title}" uploaded and processed successfully'
        }), 201
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/documents/<doc_id>', methods=['GET'])
def get_document(doc_id):
    """Get a specific document by ID"""
    try:
        doc = doc_store.get_document(doc_id)
        if not doc:
            return jsonify({'success': False, 'error': 'Document not found'}), 404
        return jsonify({'success': True, 'document': doc})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/documents/<doc_id>', methods=['DELETE'])
def delete_document(doc_id):
    """Delete a document"""
    try:
        success = doc_store.delete_document(doc_id)
        if not success:
            return jsonify({'success': False, 'error': 'Document not found'}), 404
        
        # Also remove embeddings
        search_engine.remove_document(doc_id)
        
        return jsonify({'success': True, 'message': 'Document deleted'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/search', methods=['POST'])
def search():
    """Semantic search across all documents"""
    try:
        data = request.get_json()
        query = data.get('query', '').strip()
        top_k = data.get('top_k', 5)
        
        if not query:
            return jsonify({'success': False, 'error': 'Query required'}), 400
        
        results = search_engine.search(query, top_k=top_k)
        
        return jsonify({
            'success': True,
            'query': query,
            'results': results,
            'count': len(results)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/search/advanced', methods=['POST'])
def advanced_search():
    """Advanced search with filters"""
    try:
        data = request.get_json()
        query = data.get('query', '').strip()
        filters = data.get('filters', {})
        top_k = data.get('top_k', 5)
        
        if not query:
            return jsonify({'success': False, 'error': 'Query required'}), 400
        
        # Get base results
        results = search_engine.search(query, top_k=top_k * 2)
        
        # Apply filters
        if filters.get('source'):
            results = [r for r in results if r.get('source') == filters['source']]
        
        if filters.get('min_score'):
            results = [r for r in results if r.get('score', 0) >= filters['min_score']]
        
        results = results[:top_k]
        
        return jsonify({
            'success': True,
            'query': query,
            'filters': filters,
            'results': results,
            'count': len(results)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/stats', methods=['GET'])
def stats():
    """Get knowledge base statistics"""
    try:
        docs = doc_store.list_documents()
        stats_data = {
            'total_documents': len(docs),
            'total_words': sum(len(d.get('content', '').split()) for d in docs),
            'total_characters': sum(len(d.get('content', '')) for d in docs),
            'avg_doc_length': sum(len(d.get('content', '')) for d in docs) / len(docs) if docs else 0
        }
        return jsonify({'success': True, 'statistics': stats_data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/ai/status', methods=['GET'])
def ai_status():
    """Get AI features status"""
    try:
        status = ai_client.get_status()
        return jsonify({
            'success': True,
            'ai_status': status
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/ai/synthesize', methods=['POST'])
def ai_synthesize():
    """AI-powered synthesis of search results"""
    try:
        data = request.get_json()
        query = data.get('query', '').strip()
        results = data.get('results', [])
        
        if not query:
            return jsonify({'success': False, 'error': 'Query required'}), 400
        
        if not ai_client.enabled:
            return jsonify({
                'success': False,
                'error': 'AI synthesis not available. Please configure GEMINI_API_KEY.'
            }), 503
        
        synthesis = ai_client.synthesize_query(query, results)
        
        return jsonify({
            'success': True,
            'query': query,
            'synthesis': synthesis,
            'source_count': len(results)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/ai/summarize/<doc_id>', methods=['GET'])
def ai_summarize(doc_id):
    """Generate AI summary of a document"""
    try:
        doc = doc_store.get_document(doc_id)
        if not doc:
            return jsonify({'success': False, 'error': 'Document not found'}), 404
        
        if not ai_client.enabled:
            return jsonify({
                'success': False,
                'error': 'AI summarization not available. Please configure GEMINI_API_KEY.'
            }), 503
        
        summary = ai_client.summarize_document(doc['title'], doc['content'])
        
        return jsonify({
            'success': True,
            'document_id': doc_id,
            'title': doc['title'],
            'summary': summary
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/ai/concepts/<doc_id>', methods=['GET'])
def ai_concepts(doc_id):
    """Extract key concepts from a document"""
    try:
        doc = doc_store.get_document(doc_id)
        if not doc:
            return jsonify({'success': False, 'error': 'Document not found'}), 404
        
        if not ai_client.enabled:
            return jsonify({
                'success': False,
                'error': 'AI concept extraction not available. Please configure GEMINI_API_KEY.'
            }), 503
        
        concepts = ai_client.extract_concepts(doc['content'])
        
        return jsonify({
            'success': True,
            'document_id': doc_id,
            'title': doc['title'],
            'concepts': concepts
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/ai/answer', methods=['POST'])
def ai_answer():
    """Answer a question using document context"""
    try:
        data = request.get_json()
        question = data.get('question', '').strip()
        doc_ids = data.get('doc_ids', [])
        
        if not question:
            return jsonify({'success': False, 'error': 'Question required'}), 400
        
        if not ai_client.enabled:
            return jsonify({
                'success': False,
                'error': 'AI answer generation not available. Please configure GEMINI_API_KEY.'
            }), 503
        
        # Get context from specified documents
        context_parts = []
        for doc_id in doc_ids[:3]:  # Limit to 3 documents for context
            doc = doc_store.get_document(doc_id)
            if doc:
                context_parts.append(f"{doc['title']}: {doc['content'][:1000]}")
        
        context = "\n\n".join(context_parts) if context_parts else "No documents provided"
        answer = ai_client.answer_question(question, context)
        
        return jsonify({
            'success': True,
            'question': question,
            'answer': answer,
            'documents_used': len(doc_ids)
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.errorhandler(404)
def not_found(e):
    return jsonify({'success': False, 'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def server_error(e):
    return jsonify({'success': False, 'error': 'Internal server error'}), 500


if __name__ == '__main__':
    print("Starting Knowledge Base API...")
    print("Backend: http://localhost:5000")
    print("Documents stored at:", DATA_DIR)
    
    # Show AI status
    ai_status = ai_client.get_status()
    if ai_status['enabled']:
        print(f"AI Features: Enabled via {ai_status.get('provider', 'AI')} ({ai_status['model']})")
    else:
        print("AI Features: Not configured")
        print("   Set OPENROUTER_API_KEY environment variable to enable AI features")
    
    app.run(debug=True, use_reloader=False, host='0.0.0.0', port=5000)
