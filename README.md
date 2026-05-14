# Searchable AI Knowledge Base Prototype

A lightweight, self-contained application for building and querying a searchable AI knowledge base with semantic search, embeddings, and a modern web UI.

## Features

- 📚 **Document Management** - Add, store, and organize documents
- 🔍 **Semantic Search** - Find relevant content using embeddings
- � **AI-Powered Features** - Summarization, synthesis, concept extraction (with Gemini API)
- 🎨 **Modern Web UI** - Clean interface for searching and browsing
- 🔗 **Knowledge Graph** - Track relationships between concepts
- ⚡ **Lightweight** - No heavy dependencies, runs locally

## Architecture

```
├── backend/          # Python Flask API
│   ├── app.py
│   ├── embeddings.py
│   ├── search.py
│   └── documents.py
├── frontend/         # React/Vue UI
│   ├── src/
│   ├── package.json
│   └── vite.config.js
└── data/            # Knowledge base storage
    ├── documents/
    └── embeddings/
```

## Quick Start

### 1. Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### 2. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

### 3. Access the app
Open http://localhost:5173 in your browser

## How It Works

1. **Ingest Documents** - Upload markdown or text files
2. **Generate Embeddings** - Convert text to vector embeddings using a free model
3. **Store** - Save documents and embeddings in a vector database
4. **Search** - Query using natural language, get semantic matches
5. **Synthesize** - AI generates connections and summaries

## Technologies

- **Backend**: Python, Flask, sentence-transformers, FAISS, Google Gemini API
- **Frontend**: React/Vue, Tailwind CSS
- **Search**: Semantic search using embeddings
- **Storage**: JSON/SQLite for documents, FAISS for vectors
- **AI**: Google Gemini for synthesis, summarization, and intelligence

## References

Based on:
- OpenKB tutorial: https://www.marktechpost.com/2026/04/26/how-to-build-a-fully-searchable-ai-knowledge-base-with-openkb-openrouter-and-llama/
- Knowledge base architecture and best practices

## License

MIT
