📋 SETUP CHECKLIST
═══════════════════════════════════════════════════════════════

Use this checklist to verify your Gemini AI integration is complete!

## Step 1: Create Environment File
─────────────────────────────────────────────────────────────

□ Navigate to: backend/ directory
□ Create file named: .env
□ Add this content:
  
  GEMINI_API_KEY=AIzaSyDaolno0ThZf8-g8JQ3MKK200EF4X5in7M
  FLASK_ENV=development
  FLASK_DEBUG=true

□ Save the file
□ Verify file is NOT added to git (should be in .gitignore)

## Step 2: Install Python Dependencies
─────────────────────────────────────────────────────────────

□ Open terminal
□ Navigate to: backend/ directory
□ Run: pip install -r requirements.txt
□ Wait for installation to complete
□ Verify google-generativeai is installed

Alternative - install just the new package:
□ Run: pip install google-generativeai

## Step 3: Verify Setup
─────────────────────────────────────────────────────────────

□ From backend/ directory, run:
  python -c "from gemini_client import GeminiClient; print(GeminiClient().get_status())"

□ You should see:
  {'enabled': True, 'model': 'gemini-1.5-flash', ...}

□ If you see enabled=False, check:
  - .env file exists in backend/
  - GEMINI_API_KEY is set correctly
  - No spaces in the key
  - Restart terminal (env variables might not be loaded)

## Step 4: Start Backend
─────────────────────────────────────────────────────────────

□ From backend/ directory, run: python app.py
□ Look for startup messages:
  ✅ 🚀 Starting Knowledge Base API...
  ✅ 📊 Backend: http://localhost:5000
  ✅ 🤖 Gemini AI: ✅ Enabled (gemini-1.5-flash)

□ If Gemini shows as disabled, check:
  - .env file in backend/ directory
  - API key is copied exactly
  - No trailing spaces

## Step 5: Test AI Endpoints
─────────────────────────────────────────────────────────────

Option A: Using curl (command line)
□ Open new terminal
□ Run: curl http://localhost:5000/api/ai/status
□ You should see JSON with enabled=true

Option B: Using Python
□ Open Python interpreter
□ Run:
  import requests
  resp = requests.get('http://localhost:5000/api/ai/status')
  print(resp.json())

Option C: Using browser
□ Open: http://localhost:5000/api/ai/status
□ You should see JSON response

## Step 6: Start Frontend
─────────────────────────────────────────────────────────────

□ Open new terminal
□ Navigate to: frontend/ directory
□ Run: npm install (if not already done)
□ Run: npm run dev
□ Open: http://localhost:5173

## Step 7: Test Full System
─────────────────────────────────────────────────────────────

□ Add sample documents:
  - Go to "Add Document" tab
  - Copy content from SAMPLE_DOCUMENTS.md
  - Add at least 3 documents

□ Test semantic search:
  - Go to "Search" tab
  - Search: "How do transformers work?"
  - Verify results appear

□ Test AI features (if interested):
  - From backend terminal, you'll see API calls happening
  - Check AI_FEATURES_SUMMARY.md for endpoint examples

## Step 8: Monitor & Verify
─────────────────────────────────────────────────────────────

Check backend terminal for:
□ No error messages about missing API key
□ Flask app is running on port 5000
□ Requests coming in are being processed

Check frontend:
□ App loads at http://localhost:5173
□ Can add documents
□ Can search documents
□ No console errors (press F12)

## Troubleshooting Checklist
─────────────────────────────────────────────────────────────

If something doesn't work:

API Key Issues:
  □ Verify .env file exists in backend/
  □ Check API key is exactly: AIzaSyDaolno0ThZf8-g8JQ3MKK200EF4X5in7M
  □ No leading/trailing spaces
  □ Restart Python/Flask after creating .env

Module Not Found (google.generativeai):
  □ Run: pip install google-generativeai
  □ Check pip points to correct Python: which python
  □ Try: python -m pip install google-generativeai

Ports Already In Use:
  □ Backend (port 5000): Kill process or change port in app.py
  □ Frontend (port 5173): Kill process or change port in vite.config.js

Environment Variables Not Loading:
  □ Close and reopen terminal
  □ Verify .env is in backend/ directory
  □ Check python-dotenv is installed: pip install python-dotenv

## Documentation Links
─────────────────────────────────────────────────────────────

Quick Reference:
  □ API_KEY_SETUP.md - 2-minute quick setup
  □ GEMINI_SETUP.md - Complete guide with examples
  □ AI_FEATURES_SUMMARY.md - Overview of features

Existing:
  □ GETTING_STARTED.md - Project setup
  □ ARCHITECTURE.md - System design
  □ SAMPLE_DOCUMENTS.md - Test documents

## Final Verification
─────────────────────────────────────────────────────────────

When everything is working, you should have:

✅ backend/.env file created with API key
✅ pip dependencies installed (google-generativeai)
✅ Flask backend running on http://localhost:5000
✅ React frontend running on http://localhost:5173
✅ AI status endpoint responding with enabled=true
✅ Sample documents added
✅ Semantic search working
✅ Browser tab open showing the UI

## You're Done! 🎉
─────────────────────────────────────────────────────────────

Your Knowledge Base now has:
  ✨ Semantic search with FAISS
  ✨ AI-powered synthesis with Gemini
  ✨ Document summarization
  ✨ Concept extraction
  ✨ Smart Q&A

Next: Try the AI features! See GEMINI_SETUP.md for examples.

═══════════════════════════════════════════════════════════════
