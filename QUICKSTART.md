# Quick Start Guide

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Step 1: Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start Flask server
python app.py
```

The backend will start at `http://localhost:5000`

### Step 2: Frontend Setup

In a new terminal:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will start at `http://localhost:5173`

### Step 3: Access the Application

Open your browser and navigate to:
```
http://localhost:5173
```

## Features

### 🔍 Semantic Search
- Natural language search across all documents
- AI-powered similarity matching using embeddings
- Results ranked by relevance score

### 📚 Document Management
- Add documents with title and content
- View all documents in your knowledge base
- Delete documents when no longer needed
- Track document metadata (creation date, word count, etc.)

### 📊 Statistics
- Total documents and content statistics
- Document sources breakdown
- Average document size
- Recently added documents

### 🧠 Smart Features
- Uses `all-MiniLM-L6-v2` embeddings model (fast and efficient)
- FAISS vector database for fast similarity search
- Automatic indexing on document addition
- Local processing - no data sent to external services

## Example Workflow

1. **Add Documents**
   - Click "Add Document" tab
   - Enter title and content
   - Click "Add Document"

2. **Search**
   - Click "Search" tab
   - Enter a natural language query
   - Adjust number of results if needed
   - View ranked results with similarity scores

3. **Manage**
   - View all documents in "Documents" tab
   - Click to expand and see full content
   - Delete documents as needed

4. **Analyze**
   - View statistics in "Statistics" tab
   - See breakdown by document source
   - Check overall knowledge base health

## Sample Documents

Add some sample documents to test the system:

### Document 1: Transformer Architecture
```
Transformers are deep learning models introduced in "Attention Is All You Need" (Vaswani et al., 2017). 
They use self-attention mechanisms instead of recurrence, enabling parallel processing and better 
long-range dependency modeling. Key components include multi-head self-attention, feed-forward networks, 
positional encodings, and layer normalization.
```

### Document 2: RAG Systems
```
Retrieval-Augmented Generation (RAG) combines retrieval and generation for more accurate responses. 
When a user asks a question, relevant documents are retrieved from a database and included in the 
prompt to the language model. This grounds the model's response in actual sources and reduces hallucination.
```

### Document 3: Knowledge Graphs
```
Knowledge graphs store information as entities (nodes) and relationships (edges). They enable 
structured reasoning and can answer complex queries. When integrated with LLMs, knowledge graphs 
provide grounded facts while LLMs provide natural language interface capabilities.
```

## API Endpoints

### Documents
- `GET /api/documents` - List all documents
- `POST /api/documents` - Add new document
- `GET /api/documents/<id>` - Get specific document
- `DELETE /api/documents/<id>` - Delete document

### Search
- `POST /api/search` - Semantic search
- `POST /api/search/advanced` - Advanced search with filters

### System
- `GET /api/health` - Health check
- `GET /api/stats` - Knowledge base statistics

## Performance Tips

1. **Document Quality**: Well-structured, clear documents provide better search results
2. **Query Phrasing**: Use natural language queries for best results
3. **Index Size**: Larger knowledge bases provide more context for better matches
4. **Embedding Model**: The default model is fast but accurate. For production, consider `all-mpnet-base-v2`

## Troubleshooting

### Backend won't start
- Check Python version (3.8+)
- Verify all dependencies: `pip install -r requirements.txt`
- Check port 5000 is available

### Frontend won't start
- Check Node.js version (16+)
- Delete `node_modules` and run `npm install` again
- Check port 5173 is available

### Search returns no results
- Ensure documents are added first
- Check document content is substantial (more than few words)
- Try different phrasing in your query
- Check backend is running (port 5000)

### CORS errors
- Backend should have CORS enabled
- Frontend proxy should be configured to `http://localhost:5000`

## Advanced Configuration

### Change Embedding Model

Edit `backend/embeddings.py`:
```python
embeddings_mgr = EmbeddingsManager(model_name='all-mpnet-base-v2')  # More accurate but slower
```

Models to try:
- `all-MiniLM-L6-v2` - Fast, efficient (default)
- `all-mpnet-base-v2` - More accurate
- `all-distilroberta-v1` - Smaller, faster
- `paraphrase-MiniLM-L6-v2` - Good for paraphrase search

### Adjust Search Parameters

In `backend/app.py`, modify search defaults:
```python
top_k = data.get('top_k', 5)  # Change default result count
```

## Architecture

```
┌─────────────┐
│   Browser   │
│  (React UI) │
└──────┬──────┘
       │
       │ HTTP/REST
       │
┌──────▼──────────────────┐
│   Flask API Server      │
│  (Port 5000)            │
│  - Document management  │
│  - Search endpoints     │
└──────┬─────────────────┘
       │
       ├──────────────────────┐
       │                      │
┌──────▼─────────┐  ┌────────▼──────┐
│  Document      │  │  FAISS Index  │
│  Store (JSON)  │  │  (Vectors)    │
└────────────────┘  └───────────────┘
       ▲                     ▲
       │                     │
       └──────────┬──────────┘
                  │
         ┌────────▼─────────┐
         │ SentenceTransform│
         │ (Embeddings)     │
         └──────────────────┘
```

## Next Steps

1. **Customize UI** - Modify components in `frontend/src/components/`
2. **Add Persistence** - Implement database instead of JSON
3. **Deploy** - Use Docker or cloud platforms
4. **Enhance Search** - Add filters, metadata search, exact match
5. **Integration** - Connect to external data sources

## Resources

- [SentenceTransformers Documentation](https://www.sbert.net/)
- [FAISS Wiki](https://github.com/facebookresearch/faiss/wiki)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)

## License

MIT
