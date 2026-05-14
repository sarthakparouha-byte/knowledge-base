import React, { useState } from 'react'

export default function DocumentForm({ onDocumentAdded }) {
  const [title, setTitle] = useState('')
  const [content, setContent] = useState('')
  const [source, setSource] = useState('manual')
  const [file, setFile] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  const [message, setMessage] = useState(null)

  const handleSubmit = async (e) => {
    e.preventDefault()

    if (source === 'uploaded') {
      if (!file) {
        setMessage({ type: 'error', text: 'Please select a file to upload' })
        return
      }
    } else {
      if (!title.trim() || !content.trim()) {
        setMessage({ type: 'error', text: 'Title and content are required' })
        return
      }
    }

    setIsLoading(true)
    setMessage(null)

    try {
      let response;
      if (source === 'uploaded') {
        const formData = new FormData()
        formData.append('file', file)
        if (title.trim()) formData.append('title', title)
        formData.append('source', source)

        response = await fetch('/api/documents/upload', {
          method: 'POST',
          body: formData
        })
      } else {
        response = await fetch('/api/documents', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ title, content, source })
        })
      }

      const data = await response.json()

      if (data.success) {
        setMessage({ type: 'success', text: data.message })
        setTitle('')
        setContent('')
        setFile(null)
        setSource('manual')

        // Call parent callback after brief delay
        setTimeout(() => {
          onDocumentAdded()
        }, 1000)
      } else {
        setMessage({ type: 'error', text: data.error || 'Failed to add document' })
      }
    } catch (error) {
      setMessage({ type: 'error', text: error.message })
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="max-w-2xl mx-auto">
      <div className="bg-white rounded-lg shadow-sm p-6">
        <h2 className="text-lg font-semibold text-gray-900 mb-6">➕ Add New Document</h2>

        {message && (
          <div
            className={`mb-4 p-4 rounded-lg ${
              message.type === 'success'
                ? 'bg-green-50 border border-green-200 text-green-800'
                : 'bg-red-50 border border-red-200 text-red-800'
            }`}
          >
            {message.type === 'success' ? '✅' : '❌'} {message.text}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-5">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Source
            </label>
            <select
              value={source}
              onChange={(e) => {
                setSource(e.target.value);
                setMessage(null);
              }}
              disabled={isLoading}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent disabled:bg-gray-100 disabled:cursor-not-allowed"
            >
              <option value="manual">Manual Entry</option>
              <option value="uploaded">File Upload (PDF, DOCX, TXT)</option>
              <option value="imported">Imported</option>
              <option value="api">API</option>
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Document Title {source !== 'uploaded' && '*'}
            </label>
            <input
              type="text"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              placeholder={source === 'uploaded' ? "Optional: Leave blank to use filename" : "e.g., Transformer Architecture Explained"}
              disabled={isLoading}
              maxLength={200}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent disabled:bg-gray-100 disabled:cursor-not-allowed"
            />
            <p className="mt-1 text-xs text-gray-500">{title.length}/200 characters</p>
          </div>

          {source === 'uploaded' ? (
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Select File *
              </label>
              <input
                type="file"
                accept=".pdf,.docx,.txt"
                onChange={(e) => setFile(e.target.files[0])}
                disabled={isLoading}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent disabled:bg-gray-100 disabled:cursor-not-allowed"
              />
              <p className="mt-1 text-xs text-gray-500">Supported formats: PDF, DOCX, TXT</p>
            </div>
          ) : (
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Document Content *
              </label>
              <textarea
                value={content}
                onChange={(e) => setContent(e.target.value)}
                placeholder="Paste or type your document content here. Supports plain text and markdown..."
                disabled={isLoading}
                rows={10}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent disabled:bg-gray-100 disabled:cursor-not-allowed font-mono text-sm"
              />
              <p className="mt-1 text-xs text-gray-500">{content.length} characters</p>
            </div>
          )}

          <div className="flex space-x-3">
            <button
              type="submit"
              disabled={isLoading || (source === 'uploaded' ? !file : (!title.trim() || !content.trim()))}
              className="flex-1 px-4 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed font-medium transition-colors"
            >
              {isLoading ? (
                <span className="flex items-center justify-center space-x-2">
                  <span className="inline-block w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></span>
                  <span>{source === 'uploaded' ? 'Uploading...' : 'Adding Document...'}</span>
                </span>
              ) : (
                source === 'uploaded' ? '📤 Upload File' : '✨ Add Document'
              )}
            </button>
            <button
              type="button"
              onClick={() => {
                setTitle('')
                setContent('')
                setFile(null)
                setMessage(null)
              }}
              disabled={isLoading}
              className="px-4 py-3 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300 disabled:bg-gray-100 disabled:cursor-not-allowed font-medium transition-colors"
            >
              Clear
            </button>
          </div>

          <div className="bg-blue-50 rounded-lg p-4 text-sm text-blue-800 border border-blue-200">
            <p className="font-medium">💡 Tips:</p>
            <ul className="mt-2 space-y-1 list-disc list-inside text-xs">
              <li>Use clear, descriptive titles for better search results</li>
              <li>Longer, well-structured documents work best</li>
              {source === 'uploaded' && <li>Ensure your PDF or Word document contains extractable text</li>}
              <li>Each document will be indexed for semantic search</li>
            </ul>
          </div>
        </form>
      </div>
    </div>
  )
}
