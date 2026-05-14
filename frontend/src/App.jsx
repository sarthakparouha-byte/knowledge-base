import React, { useState, useEffect } from 'react'
import SearchBar from './components/SearchBar'
import DocumentList from './components/DocumentList'
import SearchResults from './components/SearchResults'
import DocumentForm from './components/DocumentForm'
import Statistics from './components/Statistics'
import './App.css'

export default function App() {
  const [activeTab, setActiveTab] = useState('search')
  const [documents, setDocuments] = useState([])
  const [searchResults, setSearchResults] = useState([])
  const [lastQuery, setLastQuery] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [stats, setStats] = useState(null)
  const [aiSynthesis, setAiSynthesis] = useState(null)
  const [isAiLoading, setIsAiLoading] = useState(false)

  // Fetch documents on mount
  useEffect(() => {
    fetchDocuments()
    fetchStats()
  }, [])

  const fetchDocuments = async () => {
    try {
      const response = await fetch('/api/documents')
      const data = await response.json()
      if (data.success) {
        setDocuments(data.documents)
      }
    } catch (error) {
      console.error('Error fetching documents:', error)
    }
  }

  const fetchStats = async () => {
    try {
      const response = await fetch('/api/stats')
      const data = await response.json()
      if (data.success) {
        setStats(data.statistics)
      }
    } catch (error) {
      console.error('Error fetching stats:', error)
    }
  }

  const handleSearch = async (query, topK) => {
    if (!query.trim()) {
      setSearchResults([])
      setAiSynthesis(null)
      return
    }

    setIsLoading(true)
    setAiSynthesis(null)
    setLastQuery(query)

    try {
      const response = await fetch('/api/search', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query, top_k: topK })
      })
      const data = await response.json()
      if (data.success) {
        setSearchResults(data.results)
      }
    } catch (error) {
      console.error('Error searching:', error)
      setSearchResults([])
    } finally {
      setIsLoading(false)
    }
  }

  const handleSynthesize = async () => {
    if (!lastQuery || searchResults.length === 0) return

    setIsAiLoading(true)
    setAiSynthesis(null)

    try {
      const response = await fetch('/api/ai/synthesize', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: lastQuery, results: searchResults })
      })
      const data = await response.json()
      if (data.success) {
        setAiSynthesis(data.synthesis)
      } else {
        setAiSynthesis(data.error || "AI synthesis failed")
      }
    } catch (error) {
      console.error('Error fetching AI synthesis:', error)
      setAiSynthesis("Error connecting to AI service")
    } finally {
      setIsAiLoading(false)
    }
  }

  const handleDocumentAdded = () => {
    fetchDocuments()
    fetchStats()
    setActiveTab('search')
  }

  const handleDeleteDocument = async (docId) => {
    if (window.confirm('Delete this document?')) {
      try {
        const response = await fetch(`/api/documents/${docId}`, {
          method: 'DELETE'
        })
        const data = await response.json()
        if (data.success) {
          fetchDocuments()
          fetchStats()
        }
      } catch (error) {
        console.error('Error deleting document:', error)
      }
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">📚 Knowledge Base</h1>
              <p className="text-gray-600 mt-1">Semantic search and AI-powered discovery</p>
            </div>
            {stats && (
              <div className="text-right">
                <div className="text-3xl font-bold text-blue-600">{stats.total_documents}</div>
                <div className="text-sm text-gray-600">documents</div>
              </div>
            )}
          </div>
        </div>
      </header>

      {/* Navigation */}
      <div className="bg-white border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <nav className="flex space-x-8">
            <button
              onClick={() => setActiveTab('search')}
              className={`py-4 px-1 border-b-2 font-medium text-sm ${
                activeTab === 'search'
                  ? 'border-blue-500 text-blue-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              🔍 Search
            </button>
            <button
              onClick={() => setActiveTab('documents')}
              className={`py-4 px-1 border-b-2 font-medium text-sm ${
                activeTab === 'documents'
                  ? 'border-blue-500 text-blue-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              📄 Documents ({documents.length})
            </button>
            <button
              onClick={() => setActiveTab('add')}
              className={`py-4 px-1 border-b-2 font-medium text-sm ${
                activeTab === 'add'
                  ? 'border-blue-500 text-blue-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              ➕ Add Document
            </button>
            <button
              onClick={() => setActiveTab('stats')}
              className={`py-4 px-1 border-b-2 font-medium text-sm ${
                activeTab === 'stats'
                  ? 'border-blue-500 text-blue-600'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
              }`}
            >
              📊 Statistics
            </button>
          </nav>
        </div>
      </div>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {activeTab === 'search' && (
          <div className="space-y-6">
            <SearchBar onSearch={handleSearch} isLoading={isLoading} />
            <SearchResults 
              results={searchResults} 
              query={lastQuery} 
              isLoading={isLoading} 
              aiSynthesis={aiSynthesis}
              isAiLoading={isAiLoading}
              onSynthesize={handleSynthesize}
            />
          </div>
        )}

        {activeTab === 'documents' && (
          <DocumentList documents={documents} onDelete={handleDeleteDocument} />
        )}

        {activeTab === 'add' && (
          <DocumentForm onDocumentAdded={handleDocumentAdded} />
        )}

        {activeTab === 'stats' && (
          <Statistics stats={stats} documents={documents} />
        )}
      </main>
    </div>
  )
}
