/**
 * Algorithm Demo Page
 * Main page for demonstrating alignment algorithms
 */
import { useState } from 'react'
import SequenceSelector from '../components/alignment/SequenceSelector'
import AlignmentConfigPanel from '../components/alignment/AlignmentConfigPanel'
import AlignmentViewer from '../components/alignment/AlignmentViewer'
import ScoreMetrics from '../components/alignment/ScoreMetrics'
import LoadingSpinner from '../components/common/LoadingSpinner'
import ErrorAlert from '../components/common/ErrorAlert'
import { alignNeedlemanWunsch, alignSmithWaterman } from '../api/alignmentsApi'

export default function AlgorithmDemoPage() {
  const [selectedCase, setSelectedCase] = useState(null)
  const [config, setConfig] = useState({
    sequence_a: '',
    sequence_b: '',
    algorithm: 'needleman_wunsch',
    matrix: 'BLOSUM62',
    gap_open: -10,
    gap_extend: -1,
  })
  const [result, setResult] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState(null)

  const handleSelectCase = (data) => {
    setSelectedCase(data.demoCase)
    setConfig({
      sequence_a: data.sequence_a,
      sequence_b: data.sequence_b,
      algorithm: data.algorithm,
      matrix: data.matrix,
      gap_open: data.gap_open,
      gap_extend: data.gap_extend,
    })
    setResult(null)
    setError(null)
  }

  const handleAlign = async () => {
    setIsLoading(true)
    setError(null)
    setResult(null)

    try {
      const params = {
        sequence_a: config.sequence_a,
        sequence_b: config.sequence_b,
        matrix: config.matrix,
        gap_open: config.gap_open,
        gap_extend: config.gap_extend,
      }

      let alignmentResult
      if (config.algorithm === 'needleman_wunsch') {
        alignmentResult = await alignNeedlemanWunsch(params)
      } else {
        alignmentResult = await alignSmithWaterman(params)
      }

      setResult(alignmentResult)
    } catch (err) {
      setError(err.message || 'Error al ejecutar el alineamiento')
      console.error('Alignment error:', err)
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="min-h-screen py-8 px-4">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <header className="text-center mb-8">
          <h1 className="text-4xl md:text-5xl font-bold text-white mb-3">
            🧬 BioAlign-Sys
          </h1>
          <p className="text-xl text-gray-300 mb-2">
            Sistema Integral de Análisis Evolutivo y Genómica Comparativa
          </p>
          <p className="text-sm text-gray-400">
            Demostración de algoritmos de alineamiento de secuencias
          </p>
        </header>

        {/* Error Alert */}
        {error && (
          <ErrorAlert message={error} onClose={() => setError(null)} />
        )}

        {/* Main Content */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left Column: Sequence Selection */}
          <div className="lg:col-span-1 space-y-6">
            <SequenceSelector
              onSelect={handleSelectCase}
              selectedCase={selectedCase}
            />
          </div>

          {/* Right Column: Configuration and Results */}
          <div className="lg:col-span-2 space-y-6">
            <AlignmentConfigPanel
              config={config}
              onChange={setConfig}
              onAlign={handleAlign}
              isLoading={isLoading}
            />

            {/* Loading State */}
            {isLoading && (
              <LoadingSpinner message="Ejecutando algoritmo de alineamiento..." />
            )}

            {/* Results */}
            {result && !isLoading && (
              <>
                <ScoreMetrics result={result} />
                <AlignmentViewer result={result} />

                {/* Interpretation */}
                {selectedCase && (
                  <div className="bg-blue-900/20 border border-blue-700 rounded-lg p-6">
                    <h3 className="text-lg font-semibold text-white mb-2 flex items-center">
                      <span className="mr-2">💡</span>
                      Interpretación del Resultado
                    </h3>
                    <p className="text-blue-200 mb-3">{selectedCase.interpretation}</p>

                    <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mt-4">
                      <div className="bg-slate-800 rounded p-3">
                        <p className="text-xs text-gray-400 mb-1">Identidad esperada</p>
                        <p className="text-lg font-semibold text-green-400">
                          ~{selectedCase.expected_identity}%
                        </p>
                      </div>
                      <div className="bg-slate-800 rounded p-3">
                        <p className="text-xs text-gray-400 mb-1">Identidad obtenida</p>
                        <p className="text-lg font-semibold text-blue-400">
                          {result.identity_percentage}%
                        </p>
                      </div>
                    </div>

                    {Math.abs(result.identity_percentage - selectedCase.expected_identity) <= 5 ? (
                      <div className="mt-4 p-3 bg-green-900/30 border border-green-700 rounded">
                        <p className="text-sm text-green-300">
                          ✅ El resultado coincide con lo esperado. Los algoritmos funcionan correctamente.
                        </p>
                      </div>
                    ) : (
                      <div className="mt-4 p-3 bg-yellow-900/30 border border-yellow-700 rounded">
                        <p className="text-sm text-yellow-300">
                          ⚠️ La identidad difiere de lo esperado. Esto puede deberse a parámetros de gap o matriz de sustitución diferentes.
                        </p>
                      </div>
                    )}
                  </div>
                )}
              </>
            )}

            {/* Initial Instructions */}
            {!result && !isLoading && (
              <div className="bg-slate-800 border border-slate-700 rounded-lg p-8 text-center">
                <div className="text-6xl mb-4">🔬</div>
                <h3 className="text-xl font-semibold text-white mb-2">
                  Selecciona un caso de demostración
                </h3>
                <p className="text-gray-400 mb-4">
                  Elige uno de los casos predefinidos a la izquierda o ingresa tus propias secuencias
                </p>
                <div className="flex items-center justify-center space-x-8 text-sm text-gray-500 mt-6">
                  <div className="flex items-center">
                    <span className="mr-2">⚡</span>
                    <span>Needleman-Wunsch</span>
                  </div>
                  <div className="flex items-center">
                    <span className="mr-2">🎯</span>
                    <span>Smith-Waterman</span>
                  </div>
                  <div className="flex items-center">
                    <span className="mr-2">📊</span>
                    <span>BLOSUM62</span>
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>

        {/* Footer */}
        <footer className="mt-12 pt-6 border-t border-slate-700 text-center text-sm text-gray-400">
          <p>
            BioAlign-Sys v1.0.0 | Algoritmos: Needleman-Wunsch (1970), Smith-Waterman (1981)
          </p>
          <p className="mt-2">
            Secuencias de prueba obtenidas de NCBI | Matrices: BLOSUM62, PAM250
          </p>
        </footer>
      </div>
    </div>
  )
}
