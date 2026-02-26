/**
 * Sequence Selector Component
 * Allows selection of predefined demo sequences or custom input
 */
import { getDemoCases, getDemoSequences } from '../../api/alignmentsApi'

export default function SequenceSelector({ onSelect, selectedCase }) {
  const demoCases = getDemoCases()
  const sequences = getDemoSequences()

  const handleSelectCase = (demoCase) => {
    const seq_a = sequences[demoCase.sequence_a_id]
    const seq_b = sequences[demoCase.sequence_b_id]

    onSelect({
      demoCase,
      sequence_a: seq_a.sequence,
      sequence_b: seq_b.sequence,
      matrix: demoCase.matrix,
      gap_open: demoCase.gap_open,
      gap_extend: demoCase.gap_extend,
      algorithm: demoCase.algorithm,
    })
  }

  return (
    <div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
      <h3 className="text-xl font-semibold text-white mb-4">Casos de Demostración</h3>

      <div className="space-y-3">
        {demoCases.map((demoCase) => (
          <button
            key={demoCase.id}
            onClick={() => handleSelectCase(demoCase)}
            className={`w-full text-left p-4 rounded-lg border transition-all ${
              selectedCase?.id === demoCase.id
                ? 'bg-blue-900/50 border-blue-500'
                : 'bg-slate-900 border-slate-700 hover:border-slate-600'
            }`}
          >
            <div className="flex items-start justify-between">
              <div className="flex-1">
                <h4 className="font-semibold text-white mb-1">{demoCase.name}</h4>
                <p className="text-sm text-gray-400 mb-2">{demoCase.description}</p>

                <div className="flex items-center space-x-4 text-xs text-gray-500">
                  <span>
                    {sequences[demoCase.sequence_a_id].organism} vs{' '}
                    {sequences[demoCase.sequence_b_id].organism}
                  </span>
                  <span className="px-2 py-1 bg-blue-900/30 rounded">
                    ~{demoCase.expected_identity}% identidad
                  </span>
                </div>
              </div>

              {selectedCase?.id === demoCase.id && (
                <svg
                  className="w-6 h-6 text-blue-400 flex-shrink-0"
                  fill="currentColor"
                  viewBox="0 0 20 20"
                >
                  <path
                    fillRule="evenodd"
                    d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                    clipRule="evenodd"
                  />
                </svg>
              )}
            </div>

            <div className="mt-3 pt-3 border-t border-slate-700">
              <p className="text-xs text-blue-300 italic">
                💡 {demoCase.interpretation}
              </p>
            </div>
          </button>
        ))}
      </div>

      <div className="mt-4 p-4 bg-blue-900/20 border border-blue-800 rounded-lg">
        <div className="flex items-start space-x-2">
          <svg className="w-5 h-5 text-blue-400 flex-shrink-0 mt-0.5" fill="currentColor" viewBox="0 0 20 20">
            <path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7-4a1 1 0 11-2 0 1 1 0 012 0zM9 9a1 1 0 000 2v3a1 1 0 001 1h1a1 1 0 100-2v-3a1 1 0 00-1-1H9z" clipRule="evenodd" />
          </svg>
          <div className="text-sm text-blue-200">
            <p className="font-semibold mb-1">Agrupaciones lógicas:</p>
            <ul className="list-disc list-inside space-y-1 text-xs">
              <li><strong>Por función:</strong> Transporte de oxígeno, cadena respiratoria, metabolismo</li>
              <li><strong>Por taxonomía:</strong> Primates, mamíferos, vertebrados</li>
            </ul>
          </div>
        </div>
      </div>
    </div>
  )
}
