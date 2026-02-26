/**
 * Alignment Configuration Panel
 * Controls for algorithm selection, matrix, and gap penalties
 */
import { getAvailableMatrices } from '../../api/alignmentsApi'

export default function AlignmentConfigPanel({ config, onChange, onAlign, isLoading }) {
  const matrices = getAvailableMatrices()

  const handleChange = (field, value) => {
    onChange({ ...config, [field]: value })
  }

  return (
    <div className="bg-slate-800 rounded-lg p-6 border border-slate-700">
      <h3 className="text-xl font-semibold text-white mb-4">Configuración</h3>

      <div className="space-y-4">
        {/* Algorithm Selection */}
        <div>
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Algoritmo
          </label>
          <select
            value={config.algorithm}
            onChange={(e) => handleChange('algorithm', e.target.value)}
            className="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            <option value="needleman_wunsch">Needleman-Wunsch (Global)</option>
            <option value="smith_waterman">Smith-Waterman (Local)</option>
          </select>
          <p className="mt-1 text-xs text-gray-400">
            {config.algorithm === 'needleman_wunsch'
              ? 'Alinea secuencias completas, ideal para proteínas homólogas'
              : 'Encuentra regiones conservadas, ideal para detectar dominios funcionales'}
          </p>
        </div>

        {/* Matrix Selection */}
        <div>
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Matriz de Sustitución
          </label>
          <select
            value={config.matrix}
            onChange={(e) => handleChange('matrix', e.target.value)}
            className="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            {matrices.map((matrix) => (
              <option key={matrix.name} value={matrix.name}>
                {matrix.name} {matrix.recommended ? '(Recomendada)' : ''}
              </option>
            ))}
          </select>
          <p className="mt-1 text-xs text-gray-400">
            {matrices.find((m) => m.name === config.matrix)?.use_case}
          </p>
        </div>

        {/* Gap Penalties */}
        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-300 mb-2">
              Gap Open
            </label>
            <input
              type="number"
              value={config.gap_open}
              onChange={(e) => handleChange('gap_open', parseInt(e.target.value))}
              className="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
            <p className="mt-1 text-xs text-gray-400">Penalización por abrir gap</p>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-300 mb-2">
              Gap Extend
            </label>
            <input
              type="number"
              value={config.gap_extend}
              onChange={(e) => handleChange('gap_extend', parseInt(e.target.value))}
              className="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-white focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
            <p className="mt-1 text-xs text-gray-400">Penalización por extender gap</p>
          </div>
        </div>

        {/* Sequence Inputs */}
        <div>
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Secuencia A
          </label>
          <textarea
            value={config.sequence_a}
            onChange={(e) => handleChange('sequence_a', e.target.value.toUpperCase())}
            className="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-white font-mono text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
            rows="3"
            placeholder="Ingresa la primera secuencia..."
          />
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-300 mb-2">
            Secuencia B
          </label>
          <textarea
            value={config.sequence_b}
            onChange={(e) => handleChange('sequence_b', e.target.value.toUpperCase())}
            className="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-white font-mono text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
            rows="3"
            placeholder="Ingresa la segunda secuencia..."
          />
        </div>

        {/* Align Button */}
        <button
          onClick={onAlign}
          disabled={isLoading || !config.sequence_a || !config.sequence_b}
          className={`w-full py-3 rounded-lg font-semibold transition-all ${
            isLoading || !config.sequence_a || !config.sequence_b
              ? 'bg-gray-700 text-gray-400 cursor-not-allowed'
              : 'bg-blue-600 hover:bg-blue-700 text-white shadow-lg hover:shadow-xl'
          }`}
        >
          {isLoading ? (
            <span className="flex items-center justify-center">
              <svg className="animate-spin h-5 w-5 mr-2" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
              </svg>
              Alineando...
            </span>
          ) : (
            '🧬 Ejecutar Alineamiento'
          )}
        </button>
      </div>
    </div>
  )
}
