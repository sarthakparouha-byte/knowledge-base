import React from 'react'

export default function Statistics({ stats, documents }) {
  if (!stats) {
    return (
      <div className="bg-white rounded-lg shadow-sm p-8 text-center">
        <p className="text-gray-500">Loading statistics...</p>
      </div>
    )
  }

  const avgDocLength = stats.avg_doc_length || 0

  return (
    <div className="space-y-6">
      <h2 className="text-lg font-semibold text-gray-900">📊 Knowledge Base Statistics</h2>

      {/* Main Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <StatCard
          icon="📚"
          label="Total Documents"
          value={stats.total_documents}
          subtext={`${documents.length} files`}
        />
        <StatCard
          icon="📝"
          label="Total Words"
          value={stats.total_words.toLocaleString()}
          subtext={`${(stats.total_words / 1000).toFixed(1)}K words`}
        />
        <StatCard
          icon="💾"
          label="Total Characters"
          value={stats.total_characters.toLocaleString()}
          subtext={`${(stats.total_characters / 1000).toFixed(1)}K chars`}
        />
        <StatCard
          icon="📏"
          label="Avg Document Size"
          value={Math.round(avgDocLength)}
          subtext="characters per doc"
        />
      </div>

      {/* Document Sources */}
      {documents.length > 0 && (
        <div className="bg-white rounded-lg shadow-sm p-6">
          <h3 className="text-base font-semibold text-gray-900 mb-4">Document Sources</h3>
          <div className="space-y-3">
            {groupBySource(documents).map(([source, docs]) => (
              <div
                key={source}
                className="flex items-center justify-between p-3 bg-gray-50 rounded-lg"
              >
                <span className="text-gray-700 font-medium capitalize">{source}</span>
                <span className="px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm font-semibold">
                  {docs.length}
                </span>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Recent Documents */}
      {documents.length > 0 && (
        <div className="bg-white rounded-lg shadow-sm p-6">
          <h3 className="text-base font-semibold text-gray-900 mb-4">Recently Added</h3>
          <div className="space-y-2">
            {documents
              .sort((a, b) => new Date(b.created_at) - new Date(a.created_at))
              .slice(0, 5)
              .map((doc) => (
                <div key={doc.id} className="flex items-center justify-between p-3 border border-gray-200 rounded-lg">
                  <div>
                    <p className="text-sm font-medium text-gray-900">{doc.title}</p>
                    <p className="text-xs text-gray-500">{doc.word_count} words</p>
                  </div>
                  <span className="text-xs text-gray-500">
                    {new Date(doc.created_at).toLocaleDateString()}
                  </span>
                </div>
              ))}
          </div>
        </div>
      )}

      {/* Storage Info */}
      <div className="bg-gradient-to-r from-blue-50 to-blue-100 rounded-lg shadow-sm p-6 border border-blue-200">
        <h3 className="text-base font-semibold text-blue-900 mb-4">💡 Knowledge Base Info</h3>
        <div className="space-y-2 text-sm text-blue-800">
          <p>✅ All documents are indexed for semantic search</p>
          <p>🔍 Search uses embeddings for intelligent matching</p>
          <p>📈 Larger knowledge bases provide better results</p>
          <p>⚡ All processing happens locally (no data sent to external servers)</p>
        </div>
      </div>
    </div>
  )
}

function StatCard({ icon, label, value, subtext }) {
  return (
    <div className="bg-white rounded-lg shadow-sm p-6 border border-gray-200 hover:shadow-md transition-shadow">
      <div className="text-3xl mb-2">{icon}</div>
      <p className="text-gray-600 text-sm font-medium">{label}</p>
      <p className="text-2xl font-bold text-gray-900 mt-1">{value}</p>
      {subtext && <p className="text-xs text-gray-500 mt-1">{subtext}</p>}
    </div>
  )
}

function groupBySource(documents) {
  const groups = {}
  documents.forEach((doc) => {
    const source = doc.source || 'unknown'
    if (!groups[source]) {
      groups[source] = []
    }
    groups[source].push(doc)
  })
  return Object.entries(groups)
}
