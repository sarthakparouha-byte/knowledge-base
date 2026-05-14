import React from 'react'

export default function SearchResults({ results, query, isLoading, aiSynthesis, isAiLoading, onSynthesize }) {
  if (isLoading) {
    return (
      <div className="bg-white rounded-lg shadow-sm p-8 text-center">
        <div className="inline-block">
          <div className="w-8 h-8 border-4 border-blue-200 border-t-blue-600 rounded-full animate-spin"></div>
        </div>
        <p className="mt-4 text-gray-600">Searching your knowledge base...</p>
      </div>
    )
  }

  if (!query) {
    return (
      <div className="bg-white rounded-lg shadow-sm p-8 text-center">
        <p className="text-gray-500 text-lg">Start by entering a search query above</p>
        <p className="text-gray-400 text-sm mt-2">Your semantic search will find relevant documents and AI will answer your question</p>
      </div>
    )
  }

  if (results.length === 0) {
    return (
      <div className="bg-white rounded-lg shadow-sm p-8 text-center">
        <p className="text-gray-600 text-lg">📭 No results found</p>
        <p className="text-gray-400 text-sm mt-2">Try adjusting your search query or add more documents</p>
      </div>
    )
  }

  return (
    <div className="space-y-4">

      {/* AI Answer Panel */}
      <div className="bg-gradient-to-br from-indigo-50 to-purple-50 border border-indigo-200 rounded-xl shadow-sm p-6">
        <div className="flex items-center justify-between mb-4">
          <div className="flex items-center gap-2">
            <span className="text-2xl">✨</span>
            <h2 className="text-lg font-semibold text-indigo-800 uppercase tracking-wider">AI Discovery</h2>
          </div>
          
          {!aiSynthesis && !isAiLoading && (
            <button 
              onClick={onSynthesize}
              className="px-4 py-2 bg-indigo-600 hover:bg-indigo-700 text-white text-sm font-medium rounded-lg shadow-sm transition-colors flex items-center gap-2"
            >
              <span>🪄</span> Generate AI Summary
            </button>
          )}
        </div>

        {isAiLoading ? (
          <div className="flex items-center gap-3 text-indigo-600 py-4">
            <div className="w-5 h-5 border-2 border-indigo-300 border-t-indigo-600 rounded-full animate-spin flex-shrink-0"></div>
            <span className="text-sm font-medium">Synthesizing information from {results.length} documents...</span>
          </div>
        ) : aiSynthesis ? (
          <div className="prose prose-indigo max-w-none">
            <p className="text-gray-800 leading-relaxed whitespace-pre-wrap text-sm">{aiSynthesis}</p>
          </div>
        ) : (
          <div className="bg-white/50 rounded-lg p-4 border border-indigo-100">
            <p className="text-indigo-600 text-sm">
              Click the button above to have AI analyze these {results.length} results and synthesize a comprehensive answer for you.
            </p>
          </div>
        )}
      </div>

      {/* Search Results Header */}
      <div className="flex items-center justify-between">
        <h2 className="text-lg font-semibold text-gray-900">
          🎯 Source Documents
          <span className="ml-2 text-blue-600">({results.length})</span>
        </h2>
        <p className="text-xs text-gray-500">
          Query: <span className="font-mono text-gray-700">"{query}"</span>
        </p>
      </div>

      <div className="space-y-3">
        {results.map((result) => (
          <div
            key={`${result.document_id}-${result.rank}`}
            className="bg-white rounded-lg shadow-sm hover:shadow-md transition-shadow border-l-4 border-blue-500 p-4"
          >
            <div className="flex items-start justify-between">
              <div className="flex-1">
                <div className="flex items-center space-x-3">
                  <span className="flex items-center justify-center w-6 h-6 bg-blue-100 text-blue-700 rounded-full text-sm font-bold">
                    {result.rank}
                  </span>
                  <h3 className="text-base font-semibold text-gray-900 break-words">
                    📄 {result.title || "Untitled Document"} 
                    <span className="ml-2 text-xs font-normal text-gray-400">({result.document_id})</span>
                  </h3>
                </div>

                <p className="mt-2 text-gray-600 text-sm leading-relaxed">
                  {result.preview}
                  {result.content_length > 200 && '...'}
                </p>

                <div className="mt-3 flex flex-wrap items-center gap-2">
                  <span className="inline-block px-3 py-1 bg-gray-100 text-gray-700 text-xs font-medium rounded-full">
                    📏 {result.content_length} chars
                  </span>
                  <span className="inline-block px-3 py-1 bg-green-50 text-green-700 text-xs font-medium rounded-full">
                    ⭐ {(result.score * 100).toFixed(1)}% match
                  </span>
                </div>
              </div>

              {/* Score Visualization */}
              <div className="ml-4 flex-shrink-0">
                <div className="w-20 h-20 rounded-lg bg-gradient-to-br from-blue-50 to-blue-100 p-3 flex flex-col items-center justify-center">
                  <div className="text-2xl font-bold text-blue-600">
                    {(result.score * 100).toFixed(0)}
                  </div>
                  <div className="text-xs text-blue-600 font-medium">score</div>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>

      <div className="bg-blue-50 rounded-lg p-4 text-sm text-blue-800 border border-blue-200">
        <p>
          ℹ️ Results are ranked by semantic similarity. AI synthesizes an answer based on the top matching documents.
        </p>
      </div>
    </div>
  )
}
