/**
 * Alignment Viewer Component
 * Displays aligned sequences with color-coded matches/mismatches
 */
import { useMemo } from 'react'

export default function AlignmentViewer({ result }) {
  const { aligned_sequence_a, aligned_sequence_b } = result

  // Calculate color for each position
  const getColorClass = (aa1, aa2) => {
    if (aa1 === '-' || aa2 === '-') {
      return 'bg-gray-600 text-gray-300' // Gap
    }
    if (aa1 === aa2) {
      return 'bg-green-500 text-white' // Exact match
    }
    // For mismatch, we'd ideally check substitution score
    // For now, simple mismatch
    return 'bg-red-500 text-white' // Mismatch
  }

  // Split sequences into chunks for better visualization
  const chunkSize = 60
  const chunks = useMemo(() => {
    const numChunks = Math.ceil(aligned_sequence_a.length / chunkSize)
    const result = []

    for (let i = 0; i < numChunks; i++) {
      const start = i * chunkSize
      const end = Math.min(start + chunkSize, aligned_sequence_a.length)
      result.push({
        start: start + 1,
        end,
        seq_a: aligned_sequence_a.slice(start, end),
        seq_b: aligned_sequence_b.slice(start, end),
      })
    }

    return result
  }, [aligned_sequence_a, aligned_sequence_b])

  return (
    <div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
      <h3 className="text-xl font-semibold text-white mb-4">Alineamiento</h3>

      <div className="space-y-6 overflow-x-auto">
        {chunks.map((chunk, chunkIdx) => (
          <div key={chunkIdx} className="space-y-2">
            {/* Position numbers */}
            <div className="text-xs text-gray-400 font-mono mb-1">
              Posiciones {chunk.start} - {chunk.end}
            </div>

            {/* Sequence A */}
            <div className="flex items-center space-x-2">
              <span className="text-sm text-blue-400 font-semibold w-16">Seq A:</span>
              <div className="flex flex-wrap gap-0.5">
                {chunk.seq_a.split('').map((aa, idx) => (
                  <span
                    key={`a-${chunkIdx}-${idx}`}
                    className={`sequence-text w-6 h-8 flex items-center justify-center rounded ${getColorClass(
                      aa,
                      chunk.seq_b[idx]
                    )}`}
                  >
                    {aa}
                  </span>
                ))}
              </div>
            </div>

            {/* Match indicators */}
            <div className="flex items-center space-x-2">
              <span className="w-16"></span>
              <div className="flex flex-wrap gap-0.5">
                {chunk.seq_a.split('').map((aa, idx) => (
                  <span
                    key={`match-${chunkIdx}-${idx}`}
                    className="w-6 h-4 flex items-center justify-center text-xs text-gray-400"
                  >
                    {aa === chunk.seq_b[idx] && aa !== '-' ? '|' : aa === '-' || chunk.seq_b[idx] === '-' ? ' ' : '·'}
                  </span>
                ))}
              </div>
            </div>

            {/* Sequence B */}
            <div className="flex items-center space-x-2">
              <span className="text-sm text-purple-400 font-semibold w-16">Seq B:</span>
              <div className="flex flex-wrap gap-0.5">
                {chunk.seq_b.split('').map((aa, idx) => (
                  <span
                    key={`b-${chunkIdx}-${idx}`}
                    className={`sequence-text w-6 h-8 flex items-center justify-center rounded ${getColorClass(
                      chunk.seq_a[idx],
                      aa
                    )}`}
                  >
                    {aa}
                  </span>
                ))}
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Legend */}
      <div className="mt-6 pt-4 border-t border-slate-700">
        <h4 className="text-sm font-semibold text-gray-300 mb-2">Leyenda:</h4>
        <div className="flex flex-wrap gap-4 text-sm">
          <div className="flex items-center space-x-2">
            <span className="w-6 h-6 bg-green-500 rounded"></span>
            <span className="text-gray-300">Match exacto</span>
          </div>
          <div className="flex items-center space-x-2">
            <span className="w-6 h-6 bg-red-500 rounded"></span>
            <span className="text-gray-300">Mismatch</span>
          </div>
          <div className="flex items-center space-x-2">
            <span className="w-6 h-6 bg-gray-600 rounded"></span>
            <span className="text-gray-300">Gap (-)</span>
          </div>
        </div>
      </div>
    </div>
  )
}
