"""
AI Client - Integrates OpenRouter for AI-powered features
Replaces direct Gemini integration as per user request
"""

import requests
import json
import os
from typing import Optional, List
import logging

logger = logging.getLogger(__name__)


class AIClient:
    """AI Client using OpenRouter (OpenAI-compatible)"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('OPENROUTER_API_KEY')
        self.enabled = bool(self.api_key)
        
        # Use a highly compatible model ID
        self.model_name = "google/gemini-2.0-flash-001"
        
        if self.enabled:
            logger.info(f"✅ AI Client initialized via OpenRouter")
        else:
            logger.info("ℹ️ OPENROUTER_API_KEY not set. AI features disabled.")
    
    def _generate(self, prompt: str) -> str:
        """Internal helper to call OpenRouter"""
        if not self.enabled:
            return "AI service not available. Please set OPENROUTER_API_KEY."
            
        try:
            response = requests.post(
                url="https://openrouter.ai/api/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "http://localhost:5173",
                    "X-Title": "Knowledge Base App",
                },
                data=json.dumps({
                    "model": self.model_name,
                    "messages": [
                        {"role": "user", "content": prompt}
                    ]
                }),
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result['choices'][0]['message']['content']
            else:
                error_data = response.json() if response.text else {"error": {"message": "Unknown error"}}
                error_msg = error_data.get('error', {}).get('message', response.text)
                logger.error(f"OpenRouter Error ({response.status_code}): {error_msg}")
                
                if "quota" in error_msg.lower() or "limit" in error_msg.lower():
                    return "⚠️ OpenRouter quota limit reached. Please check your account."
                
                return f"AI Error: {error_msg}"
                
        except Exception as e:
            logger.error(f"Request Error: {e}")
            return f"Connection Error: {str(e)}"

    def synthesize_query(self, query: str, search_results: List[dict]) -> str:
        """Synthesize a comprehensive answer from search results"""
        if not self.enabled:
            return "AI synthesis not available."
        
        # Prepare context
        context_parts = []
        for i, result in enumerate(search_results[:3]):
            title = result.get('title', f"Doc {i+1}")
            content = result.get('full_content') or result.get('preview', '')
            # Cap content to prevent huge prompts
            content = content[:2000]
            context_parts.append(f"SOURCE {i+1} [{title}]:\n{content}")
        
        context = "\n\n".join(context_parts)
        
        prompt = f"""You are a helpful Knowledge Base Assistant.
Based ON ONLY the provided sources, answer the question.

QUESTION: {query}

SOURCES:
{context}

RULES:
- Be concise and professional.
- Use Markdown for formatting.
- If sources don't contain the answer, say so.
"""
        
        return self._generate(prompt)
    
    def summarize_document(self, document_title: str, document_content: str) -> str:
        """Generate a summary of a document"""
        prompt = f"Summarize the document '{document_title}' in 2 paragraphs:\n\n{document_content[:5000]}"
        return self._generate(prompt)
    
    def extract_concepts(self, document_content: str) -> List[str]:
        """Extract key concepts"""
        prompt = f"Extract 5 key concepts from this text as a comma-separated list. Return ONLY the list:\n\n{document_content[:3000]}"
        text = self._generate(prompt)
        if "," in text:
            return [c.strip() for c in text.split(',')]
        return [text.strip()]
    
    def get_status(self) -> dict:
        """Get AI status"""
        return {
            'enabled': self.enabled,
            'provider': 'OpenRouter',
            'model': self.model_name if self.enabled else None,
            'message': 'OpenRouter Ready' if self.enabled else 'Missing API Key'
        }
