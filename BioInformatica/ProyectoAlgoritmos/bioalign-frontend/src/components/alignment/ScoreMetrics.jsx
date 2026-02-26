/**
 * Score Metrics Component
 * Displays alignment statistics and scores
 */
export default function ScoreMetrics({ result }) {
  const {
    score,
    identity_percentage,
    matches,
    mismatches,
    gaps,
    alignment_length,
    execution_time_ms,
    algorithm,
  } = result

  const metrics = [
    {
      label: 'Score de Alineamiento',
      value: score.toFixed(2),
      color: 'text-blue-400',
      icon: '📊',
    },
    {
      label: 'Identidad',
      value: `${identity_percentage}%`,
      color: 'text-green-400',
      icon: '✓',
    },
    {
      label: 'Matches',
      value: matches,
      color: 'text-green-300',
      icon: '⚡',
    },
    {
      label: 'Mismatches',
      value: mismatches,
      color: 'text-red-400',
      icon: '✗',
    },
    {
      label: 'Gaps',
      value: gaps,
      color: 'text-gray-400',
      icon: '−',
    },
    {
      label: 'Longitud',
      value: alignment_length,
      color: 'text-purple-400',
      icon: '📏',
    },
  ]

  return (
    <div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-xl font-semibold text-white">Métricas</h3>
        <span className="text-xs text-gray-400">
          Algoritmo: {algorithm === 'needleman_wunsch' ? 'Needleman-Wunsch' : 'Smith-Waterman'}
        </span>
      </div>

      <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
        {metrics.map((metric) => (
          <div
            key={metric.label}
            className="bg-slate-900 rounded-lg p-4 border border-slate-700 hover:border-slate-600 transition-colors"
          >
            <div className="flex items-center space-x-2 mb-2">
              <span className="text-xl">{metric.icon}</span>
              <span className="text-xs text-gray-400">{metric.label}</span>
            </div>
            <div className={`text-2xl font-bold ${metric.color}`}>
              {metric.value}
            </div>
          </div>
        ))}
      </div>

      {/* Additional info */}
      <div className="mt-4 pt-4 border-t border-slate-700 flex items-center justify-between text-sm text-gray-400">
        <span>Tiempo de ejecución: {execution_time_ms.toFixed(2)} ms</span>
        <span>
          Conservación: {identity_percentage >= 90 ? '🟢 Alta' : identity_percentage >= 70 ? '🟡 Media' : '🔴 Baja'}
        </span>
      </div>
    </div>
  )
}
