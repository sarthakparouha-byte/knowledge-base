import React, { useState } from 'react'

export default function DocumentList({ documents, onDelete }) {
  const [expandedId, setExpandedId] = useState(null)

  if (documents.length === 0) {
    return (
      <div className="bg-white rounded-lg shadow-sm p-8 text-center">
        <p className="text-gray-600 text-lg">📭 No documents yet</p>
        <p className="text-gray-400 text-sm mt-2">Add documents using the "Add Document" tab</p>
      </div>
    )
  }

  return (
    <div className="space-y-4">
      <h2 className="text-lg font-semibold text-gray-900">
        📚 Documents in Knowledge Base ({documents.length})
      </h2>

      <div className="grid gap-4">
        {documents.map((doc) => (
          <div
            key={doc.id}
            className="bg-white rounded-lg shadow-sm hover:shadow-md transition-all border border-gray-200"
          >
            <button
              onClick={() => setExpandedId(expandedId === doc.id ? null : doc.id)}
              className="w-full p-4 text-left hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <h3 className="text-base font-semibold text-gray-900">
                    {doc.title}
                  </h3>
                  <p className="text-sm text-gray-500 mt-1">
                    {doc.word_count} words • {doc.char_count} characters
                  </p>
                  <div className="mt-2 flex flex-wrap gap-2">
                    <span className="inline-block px-2 py-1 bg-gray-100 text-gray-700 text-xs rounded">
                      {doc.source}
                    </span>
                    <span className="inline-block px-2 py-1 bg-blue-50 text-blue-700 text-xs rounded">
                      {new Date(doc.created_at).toLocaleDateString()}
                    </span>
                  </div>
                </div>
                <button
                  onClick={(e) => {
                    e.stopPropagation()
                    onDelete(doc.id)
                  }}
                  className="ml-4 px-3 py-2 text-red-600 hover:bg-red-50 rounded text-sm font-medium transition-colors"
                >
                  🗑️ Delete
                </button>
              </div>
            </button>

            {expandedId === doc.id && (
              <div className="border-t border-gray-200 p-4 bg-gray-50">
                <div className="prose prose-sm max-w-none">
                  <p className="text-gray-700 whitespace-pre-wrap text-sm leading-relaxed">
                    {doc.content.slice(0, 500)}
                    {doc.content.length > 500 && '...'}
                  </p>
                </div>
                <div className="mt-4 pt-4 border-t border-gray-200 space-y-1 text-xs text-gray-500">
                  <p>📝 Created: {new Date(doc.created_at).toLocaleString()}</p>
                  <p>📝 Updated: {new Date(doc.updated_at).toLocaleString()}</p>
                  <p>🔑 ID: <code className="text-gray-600">{doc.id}</code></p>
                </div>
              </div>
            )}
          </div>
        ))}
      </div>
    </div>
  )
}
