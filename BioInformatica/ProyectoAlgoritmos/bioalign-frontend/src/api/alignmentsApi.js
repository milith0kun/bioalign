/**
 * API functions for sequence alignment endpoints
 */
import apiClient from './client'

/**
 * Perform Needleman-Wunsch global alignment
 * @param {Object} params - Alignment parameters
 * @param {string} params.sequence_a - First sequence
 * @param {string} params.sequence_b - Second sequence
 * @param {string} params.matrix - Substitution matrix (BLOSUM62, PAM250, IDENTITY)
 * @param {number} params.gap_open - Gap opening penalty
 * @param {number} params.gap_extend - Gap extension penalty
 * @returns {Promise<Object>} Alignment result
 */
export const alignNeedlemanWunsch = async (params) => {
  const response = await apiClient.post('/align/needleman-wunsch', params)
  return response.data
}

/**
 * Perform Smith-Waterman local alignment
 * @param {Object} params - Alignment parameters
 * @returns {Promise<Object>} Alignment result
 */
export const alignSmithWaterman = async (params) => {
  const response = await apiClient.post('/align/smith-waterman', params)
  return response.data
}

/**
 * Perform batch pairwise alignment
 * @param {Object} params - Batch alignment parameters
 * @param {Array} params.sequences - Array of [seq_a, seq_b] tuples
 * @param {string} params.algorithm - Algorithm to use
 * @param {string} params.matrix - Substitution matrix
 * @param {number} params.gap_open - Gap opening penalty
 * @param {number} params.gap_extend - Gap extension penalty
 * @returns {Promise<Object>} Batch alignment results
 */
export const alignBatchPairwise = async (params) => {
  const response = await apiClient.post('/align/batch-pairwise', params)
  return response.data
}

/**
 * Get available substitution matrices
 * @returns {Array<Object>} List of available matrices
 */
export const getAvailableMatrices = () => {
  return [
    {
      name: 'BLOSUM62',
      description: 'Standard matrix for protein alignment',
      use_case: 'General purpose, balanced for ~62% sequence identity',
      recommended: true,
    },
    {
      name: 'PAM250',
      description: 'Point Accepted Mutation matrix',
      use_case: 'Best for distantly related sequences',
      recommended: false,
    },
    {
      name: 'IDENTITY',
      description: 'Simple match/mismatch matrix',
      use_case: 'Educational purposes, nucleotide sequences',
      recommended: false,
    },
  ]
}

/**
 * Get demo sequences
 * @returns {Object} Demo sequences by ID
 */
export const getDemoSequences = () => {
  return {
    hemoglobin_human: {
      id: 'hemoglobin_human',
      name: 'Hemoglobin Human',
      organism: 'Homo sapiens',
      accession: 'NP_000509.1',
      sequence: 'MVHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYPWTQRFFESFGDLSTPDAVMGNPKVKAHGKKVLGAFSDGLAHLDNLKGTFATLSELHCDKLHVDPENFRLLGNVLVCVLAHHFGKEFTPPVQAAYQKVVAGVANALAHKYH',
    },
    hemoglobin_chimp: {
      id: 'hemoglobin_chimp',
      name: 'Hemoglobin Chimpanzee',
      organism: 'Pan troglodytes',
      accession: 'XP_001149234.1',
      sequence: 'MVHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYPWTQRFFESFGDLSTPDAVMGNPKVKAHGKKVLGAFSDGLAHLDNLKGTFATLSELHCDKLHVDPENFRLLGNVLVCVLAHHFGKEFTPPVQAAYQKVVAGVANALAHKYH',
    },
    cytochrome_c_human: {
      id: 'cytochrome_c_human',
      name: 'Cytochrome C Human',
      organism: 'Homo sapiens',
      accession: 'NP_061820.1',
      sequence: 'MGDVEKGKKIFIMKCSQCHTVEKGGKHKTGPNLHGLFGRKTGQAPGYSYTAANKNKGIIWGEDTLMEYLENPKKYIPGTKMIFVGIKKKEERADLIAYLKKATNE',
    },
    cytochrome_c_horse: {
      id: 'cytochrome_c_horse',
      name: 'Cytochrome C Horse',
      organism: 'Equus caballus',
      accession: 'NP_001075274.1',
      sequence: 'MGDVEKGKKIFVQKCAQCHTVEKGGKHKTGPNLHGLFGRKTGQAPGFSYTDANKNKGITWKEETLMEYLENPKKYIPGTKMIFAGIKKKGEREDLIAYLKKATNE',
    },
    insulin_human: {
      id: 'insulin_human',
      name: 'Insulin Human',
      organism: 'Homo sapiens',
      accession: 'NP_000198.1',
      sequence: 'MALWMRLLPLLALLALWGPDPAAAFVNQHLCGSHLVEALYLVCGERGFFYTPKTRREAEDLQVGQVELGGGPGAGSLQPLALEGSLQKRGIVEQCCTSICSLYQLENYCN',
    },
    insulin_dog: {
      id: 'insulin_dog',
      name: 'Insulin Dog',
      organism: 'Canis familiaris',
      accession: 'NP_001003169.1',
      sequence: 'MALWMRLLPLLALLALWGPDPAAVFVNQHLCGSHLVEALYLVCGERGFFYTPKARREAEDLQVGQVELGGGPGAGSLQPLALEGSLQKRGIVEQCCTSICSLYQLENYCN',
    },
  }
}

/**
 * Get predefined demo cases
 * @returns {Array<Object>} Demo cases
 */
export const getDemoCases = () => {
  return [
    {
      id: 'hemoglobin_primate',
      name: 'Hemoglobin: Human vs Chimp',
      description: 'Highly conserved protein between primates (~98-99% identity expected)',
      sequence_a_id: 'hemoglobin_human',
      sequence_b_id: 'hemoglobin_chimp',
      algorithm: 'needleman_wunsch',
      matrix: 'BLOSUM62',
      gap_open: -10,
      gap_extend: -1,
      expected_identity: 98,
      interpretation: 'Almost identical proteins, recent divergence (~6M years)',
    },
    {
      id: 'cytochrome_mammal',
      name: 'Cytochrome C: Human vs Horse',
      description: 'Conserved respiratory protein across mammals (~85% identity expected)',
      sequence_a_id: 'cytochrome_c_human',
      sequence_b_id: 'cytochrome_c_horse',
      algorithm: 'needleman_wunsch',
      matrix: 'BLOSUM62',
      gap_open: -10,
      gap_extend: -1,
      expected_identity: 85,
      interpretation: 'Highly conserved due to critical function in respiration',
    },
    {
      id: 'insulin_mammal',
      name: 'Insulin: Human vs Dog',
      description: 'Metabolic hormone comparison (~90% identity expected)',
      sequence_a_id: 'insulin_human',
      sequence_b_id: 'insulin_dog',
      algorithm: 'needleman_wunsch',
      matrix: 'BLOSUM62',
      gap_open: -10,
      gap_extend: -1,
      expected_identity: 90,
      interpretation: 'High conservation in glucose metabolism regulation',
    },
  ]
}
