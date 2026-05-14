# 📋 Project Files Summary

This document provides a quick reference for all files in the Knowledge Base prototype project.

## Documentation Files

### README.md
- Main project documentation
- Overview of features
- Technology stack
- Architecture diagram
- Quick links to other docs

### GETTING_STARTED.md
- **START HERE** for quickest setup
- 5-minute quick start instructions
- How each piece works
- Troubleshooting tips
- Next steps and ideas

### QUICKSTART.md
- Detailed setup instructions for both backend and frontend
- Sample documents to test with
- API endpoint reference
- Performance tips
- Advanced configuration options
- Deployment guidance

### ARCHITECTURE.md
- Deep dive into system design
- Data flow diagrams
- How semantic search works
- File structure and organization
- Configuration options
- Performance characteristics
- Deployment considerations

### SAMPLE_DOCUMENTS.md
- 4 ready-to-use sample documents
- "Transformer Architecture"
- "Retrieval-Augmented Generation"
- "Knowledge Graphs"
- "Sparse Attention Mechanisms"
- Example queries to try

### This File
- Quick reference for project structure
- Brief description of each file

---

## Backend Files

### backend/requirements.txt
Lists Python dependencies:
- flask (3.0.0) - Web framework
- flask-cors (4.0.0) - Cross-origin support
- python-dotenv (1.0.0) - Environment variables
- sentence-transformers (2.2.2) - Embeddings
- faiss-cpu (1.7.4) - Vector search
- numpy (1.24.0) - Numerical computing
- pydantic (2.0.0) - Data validation

### backend/app.py (Flask API)
Main Flask application with endpoints:

**Routes:**
- `GET /api/health` - Health check
- `GET /api/documents` - List all documents
- `POST /api/documents` - Add new document
- `GET /api/documents/<id>` - Get specific document
- `DELETE /api/documents/<id>` - Delete document
- `POST /api/search` - Semantic search
- `POST /api/search/advanced` - Advanced search with filters
- `GET /api/stats` - Knowledge base statistics

**Key Features:**
- CORS enabled for frontend communication
- JSON request/response format
- Error handling and validation
- Integrates all other modules

### backend/embeddings.py
Handles semantic embeddings:

**Class: EmbeddingsManager**
- Methods:
  - `embed_text()` - Generate embedding for text
  - `embed_documents()` - Batch embeddings
  - `similarity()` - Calculate similarity between vectors
  - `get_embedding_dim()` - Get embedding dimension

**Features:**
- Uses SentenceTransformer model
- Default: all-MiniLM-L6-v2 (384 dims, fast)
- Can swap models by changing model_name
- Handles single text or batches

**Test function:**
- Included test_embeddings() for verification

### backend/documents.py
Document storage and management:

**Class: DocumentStore**
- Methods:
  - `add_document()` - Create new document
  - `get_document()` - Retrieve by ID
  - `list_documents()` - List all
  - `update_document()` - Update fields
  - `delete_document()` - Remove document
  - `search_by_title()` - Search by title
  - `get_stats()` - Knowledge base statistics

**Features:**
- JSON-based persistence
- Stores metadata: title, content, source, timestamps, word count
- Generates short unique IDs
- Tracks creation and update times

**Test function:**
- Included test_document_store() for verification

### backend/search.py
Vector similarity search using FAISS:

**Class: SemanticSearch**
- Methods:
  - `add_document_embeddings()` - Index document
  - `search()` - Find similar documents
  - `remove_document()` - Delete from index
  - `reindex_documents()` - Rebuild entire index
  - `get_index_stats()` - Index information

**Features:**
- FAISS IndexFlatL2 for exact similarity search
- Converts L2 distances to similarity scores (0-1)
- Maintains metadata mapping
- Supports incremental updates

**Test function:**
- Included test_semantic_search() for verification

---

## Frontend Files

### frontend/package.json
Node.js dependencies and scripts:

**Dependencies:**
- react (18.2.0) - UI library
- react-dom (18.2.0) - DOM rendering
- axios (1.6.0) - HTTP client

**Dev Dependencies:**
- vite (5.0.0) - Build tool
- @vitejs/plugin-react (4.1.0) - React support
- tailwindcss (3.3.0) - CSS framework
- postcss & autoprefixer - CSS processing

**Scripts:**
- `npm run dev` - Start dev server
- `npm run build` - Build for production
- `npm run preview` - Preview build

### frontend/vite.config.js
Vite configuration:
- React plugin enabled
- Dev server on port 5173
- API proxy to Flask backend (port 5000)
- Source map disabled for production
- Output directory: dist/

### frontend/tailwind.config.js
Tailwind CSS configuration:
- Custom colors (primary, secondary, accent)
- Content sources for template scanning
- Custom font (Inter)
- Responsive utilities enabled

### frontend/postcss.config.js
PostCSS plugins:
- Tailwind CSS processor
- Autoprefixer for vendor prefixes

### frontend/index.html
HTML entry point:
- DOCTYPE and meta tags
- Document title and favicon
- Font imports (Inter from Google Fonts)
- Root div for React mounting
- Script tag loading main.jsx

### frontend/src/main.jsx
React application entry point:
- Imports React and ReactDOM
- Renders App component to #root
- Imports global styles

### frontend/src/App.jsx
Main React component:

**Features:**
- Tab-based navigation
- State management with useState
- API integration with fetch
- Five main sections:
  1. Search - Query documents
  2. Documents - Browse all documents
  3. Add Document - Create new documents
  4. Statistics - View KB metrics

**Key Functions:**
- `handleSearch()` - Search documents
- `handleDocumentAdded()` - Refresh after add
- `handleDeleteDocument()` - Delete with confirmation
- `fetchDocuments()` - Load all documents
- `fetchStats()` - Get knowledge base statistics

### frontend/src/App.css
Global styles:
- Import Tailwind CSS
- Custom scrollbar styling
- Fade-in animation
- Loading spinner animation
- Smooth scrolling

### frontend/src/components/SearchBar.jsx
Search input component:
- Query text input
- Result count selector
- Submit button with loading state
- Enter key support
- Input validation

**Props:**
- `onSearch(query, topK)` - Called when searching
- `isLoading` - Loading state

### frontend/src/components/SearchResults.jsx
Display search results:
- Shows loading state
- Empty state messages
- Result cards with:
  - Rank number
  - Document ID/title
  - Content preview
  - Similarity score (0-100%)
  - Content length indicator
  - Score visualization

**Props:**
- `results` - Array of result objects
- `query` - Search query string
- `isLoading` - Loading indicator

### frontend/src/components/DocumentList.jsx
Browse all documents:
- Expandable document cards
- Click to show full content
- Delete buttons
- Metadata display
- Empty state message

**Props:**
- `documents` - Array of documents
- `onDelete(docId)` - Delete handler

### frontend/src/components/DocumentForm.jsx
Add new documents:
- Title input with char count
- Content textarea with char count
- Source dropdown
- Submit button
- Clear button
- Success/error messages
- Loading state

**Props:**
- `onDocumentAdded()` - Called after successful add

### frontend/src/components/Statistics.jsx
Knowledge base statistics:
- Stat cards (documents, words, characters, avg size)
- Document sources breakdown
- Recently added documents list
- Information about the system

**Props:**
- `stats` - Statistics object
- `documents` - All documents

---

## Configuration Files

### .gitignore
Specifies files to ignore:
- Python cache and eggs
- Virtual environments
- Node modules
- IDE settings
- Build artifacts
- Environment files
- Logs

---

## File Organization Summary

```
Knowledge base/                    # Root directory
│
├── Documentation
│   ├── README.md                 # Main overview
│   ├── GETTING_STARTED.md        # Quick start (START HERE)
│   ├── QUICKSTART.md             # Detailed setup
│   ├── ARCHITECTURE.md           # Design deep dive
│   ├── SAMPLE_DOCUMENTS.md       # Test documents
│   └── FILES.md                  # This file
│
├── Backend (Flask + Python)
│   └── backend/
│       ├── app.py                # Main Flask app
│       ├── embeddings.py         # Semantic embeddings
│       ├── documents.py          # Document storage
│       ├── search.py             # Vector search
│       └── requirements.txt      # Python dependencies
│
├── Frontend (React + Vite)
│   └── frontend/
│       ├── index.html            # HTML entry point
│       ├── package.json          # Node dependencies
│       ├── vite.config.js        # Vite config
│       ├── tailwind.config.js    # Tailwind config
│       ├── postcss.config.js     # PostCSS config
│       │
│       └── src/
│           ├── main.jsx          # React entry point
│           ├── App.jsx           # Main component
│           ├── App.css           # Global styles
│           │
│           └── components/
│               ├── SearchBar.jsx      # Search input
│               ├── SearchResults.jsx  # Results display
│               ├── DocumentList.jsx   # Document browser
│               ├── DocumentForm.jsx   # Add document
│               └── Statistics.jsx     # Statistics
│
└── Configuration
    └── .gitignore               # Git ignore rules
```

---

## Quick File Reference

Need to...

**Add API endpoint?**
→ Edit `backend/app.py`

**Change embedding model?**
→ Edit `backend/embeddings.py`

**Modify search algorithm?**
→ Edit `backend/search.py`

**Change UI colors?**
→ Edit `frontend/tailwind.config.js`

**Add new UI component?**
→ Create in `frontend/src/components/`

**Update navigation?**
→ Edit `frontend/src/App.jsx`

**Add sample documents?**
→ Update `SAMPLE_DOCUMENTS.md`

**Change dependencies?**
→ Edit `requirements.txt` or `package.json`

---

## File Sizes (Approximate)

| File | Size | Purpose |
|------|------|---------|
| README.md | 2 KB | Overview |
| QUICKSTART.md | 8 KB | Setup guide |
| ARCHITECTURE.md | 12 KB | Design docs |
| app.py | 5 KB | Flask API |
| embeddings.py | 4 KB | Embeddings |
| documents.py | 5 KB | Document storage |
| search.py | 6 KB | Vector search |
| App.jsx | 4 KB | Main component |
| Individual components | 2-3 KB each | UI |

---

## Next: Getting Started

To start the project, follow **GETTING_STARTED.md**:
1. Open both backend and frontend terminals
2. Start backend: `python app.py`
3. Start frontend: `npm run dev`
4. Open http://localhost:5173

Good luck! 🚀
