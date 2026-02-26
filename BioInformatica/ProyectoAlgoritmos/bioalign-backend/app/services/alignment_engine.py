"""
Core alignment algorithms: Needleman-Wunsch and Smith-Waterman
Implements global and local sequence alignment using dynamic programming
"""
import numpy as np
from typing import Tuple, Optional
from dataclasses import dataclass
import time

from app.utils.substitution_matrices import get_score


@dataclass
class AlignmentResult:
    """Result of a sequence alignment"""
    algorithm: str
    score: float
    aligned_sequence_a: str
    aligned_sequence_b: str
    alignment_length: int
    identity_percentage: float
    gaps: int
    mismatches: int
    matches: int
    execution_time_ms: float
    start_a: Optional[int] = None  # For local alignment
    start_b: Optional[int] = None  # For local alignment
    end_a: Optional[int] = None    # For local alignment
    end_b: Optional[int] = None    # For local alignment


def needleman_wunsch(
    seq_a: str,
    seq_b: str,
    matrix_name: str = "BLOSUM62",
    gap_open: int = -10,
    gap_extend: int = -1
) -> AlignmentResult:
    """
    Needleman-Wunsch algorithm for global sequence alignment

    Uses dynamic programming to find the optimal global alignment between two sequences.
    The algorithm guarantees to find an alignment that spans the entire length of both sequences.

    Algorithm steps:
    1. Initialize scoring matrix (n+1 x m+1) with gap penalties
    2. Fill matrix using recurrence relation with substitution scores
    3. Traceback from bottom-right corner to reconstruct alignment
    4. Calculate alignment statistics

    Args:
        seq_a: First sequence (protein or nucleotide)
        seq_b: Second sequence
        matrix_name: Substitution matrix to use (BLOSUM62, PAM250, IDENTITY)
        gap_open: Penalty for opening a gap (negative value)
        gap_extend: Penalty for extending a gap (negative value)

    Returns:
        AlignmentResult with aligned sequences and statistics

    Example:
        >>> result = needleman_wunsch("HEAGAWGHEE", "PAWHEAE", "BLOSUM62", -8, -1)
        >>> print(f"Score: {result.score}, Identity: {result.identity_percentage}%")
    """
    start_time = time.time()

    # Convert to uppercase
    seq_a = seq_a.upper().strip()
    seq_b = seq_b.upper().strip()

    n = len(seq_a)
    m = len(seq_b)

    # Initialize scoring matrix and traceback matrix
    # score_matrix[i][j] = optimal score for aligning seq_a[0:i] with seq_b[0:j]
    score_matrix = np.zeros((n + 1, m + 1), dtype=float)
    traceback = np.zeros((n + 1, m + 1), dtype=int)

    # Traceback directions:
    # 0 = stop, 1 = diagonal (match/mismatch), 2 = up (gap in seq_b), 3 = left (gap in seq_a)
    STOP = 0
    DIAGONAL = 1
    UP = 2
    LEFT = 3

    # Initialize first row and column with gap penalties
    # First row: aligning empty seq_a with seq_b[0:j]
    for j in range(1, m + 1):
        score_matrix[0][j] = gap_open + (j - 1) * gap_extend
        traceback[0][j] = LEFT

    # First column: aligning seq_a[0:i] with empty seq_b
    for i in range(1, n + 1):
        score_matrix[i][0] = gap_open + (i - 1) * gap_extend
        traceback[i][0] = UP

    # Fill the scoring matrix
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            # Get substitution score for current amino acid pair
            match_score = get_score(matrix_name, seq_a[i-1], seq_b[j-1])

            # Calculate scores for three possible moves
            diagonal_score = score_matrix[i-1][j-1] + match_score

            # Gap in seq_b (moving up)
            up_score = score_matrix[i-1][j] + (gap_open if traceback[i-1][j] != UP else gap_extend)

            # Gap in seq_a (moving left)
            left_score = score_matrix[i][j-1] + (gap_open if traceback[i][j-1] != LEFT else gap_extend)

            # Choose the maximum score and record the direction
            max_score = max(diagonal_score, up_score, left_score)
            score_matrix[i][j] = max_score

            if max_score == diagonal_score:
                traceback[i][j] = DIAGONAL
            elif max_score == up_score:
                traceback[i][j] = UP
            else:
                traceback[i][j] = LEFT

    # Traceback to reconstruct the alignment
    aligned_a = []
    aligned_b = []
    i, j = n, m

    while i > 0 or j > 0:
        direction = traceback[i][j]

        if direction == DIAGONAL:
            aligned_a.append(seq_a[i-1])
            aligned_b.append(seq_b[j-1])
            i -= 1
            j -= 1
        elif direction == UP:
            aligned_a.append(seq_a[i-1])
            aligned_b.append('-')
            i -= 1
        elif direction == LEFT:
            aligned_a.append('-')
            aligned_b.append(seq_b[j-1])
            j -= 1
        else:
            break

    # Reverse the sequences (we built them backwards)
    aligned_a = ''.join(reversed(aligned_a))
    aligned_b = ''.join(reversed(aligned_b))

    # Calculate statistics
    matches = sum(1 for a, b in zip(aligned_a, aligned_b) if a == b and a != '-')
    gaps = aligned_a.count('-') + aligned_b.count('-')
    alignment_length = len(aligned_a)
    mismatches = alignment_length - matches - gaps

    # Identity percentage (excluding gaps)
    non_gap_positions = alignment_length - gaps
    identity_percentage = (matches / non_gap_positions * 100) if non_gap_positions > 0 else 0.0

    execution_time = (time.time() - start_time) * 1000  # Convert to milliseconds

    return AlignmentResult(
        algorithm="needleman_wunsch",
        score=float(score_matrix[n][m]),
        aligned_sequence_a=aligned_a,
        aligned_sequence_b=aligned_b,
        alignment_length=alignment_length,
        identity_percentage=round(identity_percentage, 2),
        gaps=gaps,
        mismatches=mismatches,
        matches=matches,
        execution_time_ms=round(execution_time, 2)
    )


def smith_waterman(
    seq_a: str,
    seq_b: str,
    matrix_name: str = "BLOSUM62",
    gap_open: int = -10,
    gap_extend: int = -1
) -> AlignmentResult:
    """
    Smith-Waterman algorithm for local sequence alignment

    Finds the best local alignment between two sequences, identifying regions of similarity.
    Unlike global alignment, this is useful for finding conserved domains or motifs.

    Key differences from Needleman-Wunsch:
    - Negative scores are set to 0 (no penalty for mismatches before/after the local region)
    - Traceback starts from the maximum score (not bottom-right corner)
    - Traceback stops when reaching 0

    Args:
        seq_a: First sequence
        seq_b: Second sequence
        matrix_name: Substitution matrix to use
        gap_open: Penalty for opening a gap (negative value)
        gap_extend: Penalty for extending a gap (negative value)

    Returns:
        AlignmentResult with locally aligned sequences and their positions

    Example:
        >>> result = smith_waterman("XXXABCDEFXXX", "YYYABCDEFYYY", "IDENTITY", -5, -1)
        >>> assert "ABCDEF" in result.aligned_sequence_a
    """
    start_time = time.time()

    # Convert to uppercase
    seq_a = seq_a.upper().strip()
    seq_b = seq_b.upper().strip()

    n = len(seq_a)
    m = len(seq_b)

    # Initialize scoring matrix and traceback matrix
    score_matrix = np.zeros((n + 1, m + 1), dtype=float)
    traceback = np.zeros((n + 1, m + 1), dtype=int)

    # Traceback directions
    STOP = 0
    DIAGONAL = 1
    UP = 2
    LEFT = 3

    # Track maximum score and its position
    max_score = 0
    max_i, max_j = 0, 0

    # Fill the scoring matrix
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            # Get substitution score
            match_score = get_score(matrix_name, seq_a[i-1], seq_b[j-1])

            # Calculate scores for three possible moves
            diagonal_score = score_matrix[i-1][j-1] + match_score

            # Gap penalties with affine gap model
            up_score = score_matrix[i-1][j] + (gap_open if traceback[i-1][j] != UP else gap_extend)
            left_score = score_matrix[i][j-1] + (gap_open if traceback[i][j-1] != LEFT else gap_extend)

            # KEY DIFFERENCE: Don't allow negative scores (local alignment)
            max_cell_score = max(0, diagonal_score, up_score, left_score)
            score_matrix[i][j] = max_cell_score

            # Track global maximum
            if max_cell_score > max_score:
                max_score = max_cell_score
                max_i, max_j = i, j

            # Record traceback direction
            if max_cell_score == 0:
                traceback[i][j] = STOP
            elif max_cell_score == diagonal_score:
                traceback[i][j] = DIAGONAL
            elif max_cell_score == up_score:
                traceback[i][j] = UP
            else:
                traceback[i][j] = LEFT

    # Traceback from maximum score position (not from corner)
    aligned_a = []
    aligned_b = []
    i, j = max_i, max_j
    end_a, end_b = i, j

    # Traceback until we hit a zero
    while i > 0 and j > 0 and score_matrix[i][j] > 0:
        direction = traceback[i][j]

        if direction == DIAGONAL:
            aligned_a.append(seq_a[i-1])
            aligned_b.append(seq_b[j-1])
            i -= 1
            j -= 1
        elif direction == UP:
            aligned_a.append(seq_a[i-1])
            aligned_b.append('-')
            i -= 1
        elif direction == LEFT:
            aligned_a.append('-')
            aligned_b.append(seq_b[j-1])
            j -= 1
        else:
            break

    start_a, start_b = i + 1, j + 1  # +1 because we're using 1-indexed positions

    # Reverse the sequences
    aligned_a = ''.join(reversed(aligned_a))
    aligned_b = ''.join(reversed(aligned_b))

    # Calculate statistics
    matches = sum(1 for a, b in zip(aligned_a, aligned_b) if a == b and a != '-')
    gaps = aligned_a.count('-') + aligned_b.count('-')
    alignment_length = len(aligned_a)
    mismatches = alignment_length - matches - gaps

    # Identity percentage
    non_gap_positions = alignment_length - gaps
    identity_percentage = (matches / non_gap_positions * 100) if non_gap_positions > 0 else 0.0

    execution_time = (time.time() - start_time) * 1000

    return AlignmentResult(
        algorithm="smith_waterman",
        score=float(max_score),
        aligned_sequence_a=aligned_a,
        aligned_sequence_b=aligned_b,
        alignment_length=alignment_length,
        identity_percentage=round(identity_percentage, 2),
        gaps=gaps,
        mismatches=mismatches,
        matches=matches,
        execution_time_ms=round(execution_time, 2),
        start_a=start_a,
        start_b=start_b,
        end_a=end_a,
        end_b=end_b
    )


def batch_pairwise_alignment(
    sequences: list[Tuple[str, str]],
    algorithm: str = "needleman_wunsch",
    matrix_name: str = "BLOSUM62",
    gap_open: int = -10,
    gap_extend: int = -1
) -> list[AlignmentResult]:
    """
    Perform multiple pairwise alignments in batch

    Useful for phylogenetic analysis where we need to align all pairs of sequences.

    Args:
        sequences: List of (seq_a, seq_b) tuples
        algorithm: "needleman_wunsch" or "smith_waterman"
        matrix_name: Substitution matrix to use
        gap_open: Gap opening penalty
        gap_extend: Gap extension penalty

    Returns:
        List of AlignmentResult objects
    """
    results = []

    align_func = needleman_wunsch if algorithm == "needleman_wunsch" else smith_waterman

    for seq_a, seq_b in sequences:
        result = align_func(seq_a, seq_b, matrix_name, gap_open, gap_extend)
        results.append(result)

    return results
