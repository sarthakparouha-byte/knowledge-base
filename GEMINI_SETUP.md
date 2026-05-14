# 🤖 Gemini AI Integration Guide

Your Knowledge Base now includes **AI-powered features** using Google Gemini API!

## What's New

### AI-Powered Features

1. **Query Synthesis** 🧠
   - Get AI-generated comprehensive answers based on search results
   - Gemini synthesizes information from multiple documents
   - Provides citations and structured responses

2. **Document Summarization** 📝
   - Auto-generate summaries of long documents
   - Extract key points and main ideas
   - Useful for quick understanding

3. **Concept Extraction** 🏷️
   - Automatically identify key concepts in documents
   - Extract technical terms and important topics
   - Great for knowledge graph building

4. **Intelligent Q&A** ❓
   - Ask questions and get answers from your knowledge base
   - Uses document context for accurate responses
   - Grounded in actual stored documents

## Setup

### 1. Get Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click "Create API Key"
3. Copy your API key

### 2. Configure Environment

**Option A: Using .env file (Recommended)**

```bash
# In backend/ directory, create .env file:
GEMINI_API_KEY=AIzaSyDaolno0ThZf8-g8JQ3MKK200EF4X5in7M
FLASK_ENV=development
FLASK_DEBUG=true
```

**Option B: System Environment Variable**

Windows PowerShell:
```powershell
$env:GEMINI_API_KEY="AIzaSyDaolno0ThZf8-g8JQ3MKK200EF4X5in7M"
```

Windows CMD:
```cmd
set GEMINI_API_KEY=AIzaSyDaolno0ThZf8-g8JQ3MKK200EF4X5in7M
```

macOS/Linux:
```bash
export GEMINI_API_KEY="AIzaSyDaolno0ThZf8-g8JQ3MKK200EF4X5in7M"
```

### 3. Install Dependencies

```bash
cd backend
pip install google-generativeai
# Or reinstall everything:
pip install -r requirements.txt
```

### 4. Start Backend

```bash
python app.py
```

You should see:
```
🤖 Gemini AI: ✅ Enabled (gemini-1.5-flash)
```

## New API Endpoints

### Check AI Status
```
GET /api/ai/status
```

Response:
```json
{
  "success": true,
  "ai_status": {
    "enabled": true,
    "model": "gemini-1.5-flash",
    "api_key_configured": true,
    "message": "Gemini API ready"
  }
}
```

### Synthesize Query Results
```
POST /api/ai/synthesize
Content-Type: application/json

{
  "query": "How do transformers work?",
  "results": [
    {
      "document_id": "Transformer Architecture",
      "preview": "Transformers are deep learning models...",
      "score": 0.85
    }
  ]
}
```

Response:
```json
{
  "success": true,
  "query": "How do transformers work?",
  "synthesis": "Transformers are deep learning models...",
  "source_count": 1
}
```

### Summarize Document
```
GET /api/ai/summarize/{document_id}
```

Response:
```json
{
  "success": true,
  "document_id": "transformer-arch-123",
  "title": "Transformer Architecture",
  "summary": "Transformers are a revolutionary architecture..."
}
```

### Extract Concepts
```
GET /api/ai/concepts/{document_id}
```

Response:
```json
{
  "success": true,
  "document_id": "transformer-arch-123",
  "title": "Transformer Architecture",
  "concepts": [
    "Self-Attention",
    "Multi-Head Attention",
    "Transformer",
    "Neural Network",
    "Deep Learning"
  ]
}
```

### Answer Questions
```
POST /api/ai/answer
Content-Type: application/json

{
  "question": "What is the main advantage of transformers over RNNs?",
  "doc_ids": ["doc1", "doc2", "doc3"]
}
```

Response:
```json
{
  "success": true,
  "question": "What is the main advantage of transformers over RNNs?",
  "answer": "The main advantages of transformers over RNNs...",
  "documents_used": 3
}
```

## Using AI Features in Frontend

Add these to your frontend components to use AI features:

### Example 1: Synthesize Search Results

```javascript
async function synthesizeResults(query, searchResults) {
  const response = await fetch('/api/ai/synthesize', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      query: query,
      results: searchResults
    })
  });
  
  const data = await response.json();
  return data.synthesis;
}
```

### Example 2: Summarize Document

```javascript
async function summarizeDocument(docId) {
  const response = await fetch(`/api/ai/summarize/${docId}`);
  const data = await response.json();
  
  if (data.success) {
    return data.summary;
  } else {
    console.error('Summarization failed:', data.error);
  }
}
```

### Example 3: Get Key Concepts

```javascript
async function getDocumentConcepts(docId) {
  const response = await fetch(`/api/ai/concepts/${docId}`);
  const data = await response.json();
  
  if (data.success) {
    return data.concepts;  // Array of concept strings
  }
}
```

### Example 4: Ask a Question

```javascript
async function askQuestion(question, documentIds) {
  const response = await fetch('/api/ai/answer', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      question: question,
      doc_ids: documentIds
    })
  });
  
  const data = await response.json();
  return data.answer;
}
```

## Security Best Practices

### ✅ DO

- Keep API key in `.env` file (never commit)
- Add `.env` to `.gitignore`
- Use environment variables for production
- Set appropriate usage limits in Google Cloud

### ❌ DON'T

- Don't hardcode API keys in code
- Don't commit `.env` to git
- Don't share API keys publicly
- Don't use in untrusted environments

## Troubleshooting

### "API key not found"
```
Error: GEMINI_API_KEY environment variable not set
```

**Solution:**
1. Create `.env` file in `backend/` directory
2. Add: `GEMINI_API_KEY=your_api_key_here`
3. Restart Flask

### "Invalid API key"
```
Error: Invalid API key provided
```

**Solution:**
1. Verify API key from Google AI Studio
2. Check for extra spaces: `AIzaSyD...` (no leading/trailing spaces)
3. Key should be ~39 characters starting with `AIzaSy`

### "Quota exceeded"
```
Error: 429 Too Many Requests
```

**Solution:**
- Google Gemini free tier has rate limits
- Wait before making more requests
- For production, upgrade to paid plan

### AI features showing as disabled

When you see:
```
🤖 Gemini AI: ⚠️  Not configured
```

**Solution:**
1. Ensure `.env` file exists in `backend/`
2. Check GEMINI_API_KEY is set
3. Restart Flask
4. Verify with: `GET /api/ai/status`

## Pricing & Limits

### Free Tier (Google Gemini)
- Generous free quota
- Perfect for development
- Rate limits: ~500 requests/minute
- Fair use policy applies

### Production Deployment
1. Upgrade to paid Google Cloud plan
2. Set usage quotas and budgets
3. Monitor API usage
4. Consider caching responses

## Advanced Usage

### Custom Prompts

Edit `backend/gemini_client.py` to customize prompts:

```python
def custom_feature(self, text):
    prompt = f"""
    YOUR CUSTOM PROMPT HERE
    
    Text: {text}
    
    Instructions:
    - Be specific about what you want
    - Tell the model the output format
    - Include examples if helpful
    """
    
    response = self.model.generate_content(prompt)
    return response.text
```

### Response Caching

For frequently accessed data, consider caching:

```python
from functools import lru_cache

@lru_cache(maxsize=100)
def cached_summarize(doc_id):
    # Summary will be cached for repeated requests
    return gemini_client.summarize_document(...)
```

### Streaming Responses

For long responses, use streaming:

```python
def stream_synthesis(query, results):
    # Use response.text for streaming
    # Build UI to display incrementally
    response = self.model.generate_content(prompt, stream=True)
    for chunk in response:
        yield chunk.text
```

## Next Steps

1. **Integrate into Frontend** - Add AI buttons/components
2. **Add Caching** - Cache AI responses for performance
3. **UI Components** - Show summaries and concepts in UI
4. **Monitoring** - Track API usage
5. **Rate Limiting** - Prevent abuse

## Resources

- [Google AI Studio](https://aistudio.google.com/app/apikey)
- [Gemini API Docs](https://ai.google.dev/docs)
- [python-genai Library](https://github.com/google/generative-ai-python)
- [API Pricing](https://ai.google.dev/pricing)

---

**Your knowledge base now has AI superpowers! 🚀**

Enjoy intelligent search, synthesis, and analysis!
