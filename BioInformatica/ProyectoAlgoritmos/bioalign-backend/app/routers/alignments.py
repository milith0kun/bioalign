"""
API routes for sequence alignment endpoints
"""
from fastapi import APIRouter, HTTPException, status
from typing import List

from app.schemas.alignment import (
    AlignmentRequest,
    AlignmentResponse,
    BatchAlignmentRequest,
    BatchAlignmentResponse
)
from app.services.alignment_engine import (
    needleman_wunsch,
    smith_waterman,
    batch_pairwise_alignment
)

router = APIRouter(prefix="/align", tags=["Alignments"])


@router.post(
    "/needleman-wunsch",
    response_model=AlignmentResponse,
    summary="Global sequence alignment",
    description="Perform global sequence alignment using the Needleman-Wunsch algorithm"
)
async def align_needleman_wunsch(request: AlignmentRequest) -> AlignmentResponse:
    """
    Needleman-Wunsch global alignment endpoint

    This algorithm finds the optimal alignment spanning the entire length of both sequences.
    Best for sequences of similar length where you expect the relationship to span
    the entire sequence.

    **Use cases:**
    - Comparing homologous proteins
    - Identifying conserved regions across full sequences
    - Calculating evolutionary distance

    **Parameters:**
    - **sequence_a, sequence_b**: Protein or nucleotide sequences
    - **matrix**: Substitution matrix (BLOSUM62 for proteins, IDENTITY for nucleotides)
    - **gap_open**: Penalty for starting a gap (-10 typical for proteins)
    - **gap_extend**: Penalty for extending a gap (-1 typical)

    **Returns:**
    - Aligned sequences with gaps (-)
    - Alignment score
    - Identity percentage
    - Statistics (matches, mismatches, gaps)
    """
    try:
        result = needleman_wunsch(
            seq_a=request.sequence_a,
            seq_b=request.sequence_b,
            matrix_name=request.matrix,
            gap_open=request.gap_open,
            gap_extend=request.gap_extend
        )

        return AlignmentResponse(
            algorithm=result.algorithm,
            score=result.score,
            identity_percentage=result.identity_percentage,
            aligned_sequence_a=result.aligned_sequence_a,
            aligned_sequence_b=result.aligned_sequence_b,
            alignment_length=result.alignment_length,
            gaps=result.gaps,
            mismatches=result.mismatches,
            matches=result.matches,
            execution_time_ms=result.execution_time_ms
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Alignment failed: {str(e)}"
        )


@router.post(
    "/smith-waterman",
    response_model=AlignmentResponse,
    summary="Local sequence alignment",
    description="Perform local sequence alignment using the Smith-Waterman algorithm"
)
async def align_smith_waterman(request: AlignmentRequest) -> AlignmentResponse:
    """
    Smith-Waterman local alignment endpoint

    This algorithm finds the best local alignment between regions of the sequences.
    Best for finding conserved domains or motifs within longer sequences.

    **Use cases:**
    - Finding conserved functional domains
    - Identifying motifs or patterns
    - Comparing sequences of very different lengths
    - Database searching

    **Differences from Needleman-Wunsch:**
    - Returns only the best-matching region (not full sequences)
    - Provides start/end positions of the aligned region
    - More sensitive for detecting partial similarities

    **Returns:**
    - Locally aligned region
    - Start and end positions in both sequences
    - Alignment score and statistics
    """
    try:
        result = smith_waterman(
            seq_a=request.sequence_a,
            seq_b=request.sequence_b,
            matrix_name=request.matrix,
            gap_open=request.gap_open,
            gap_extend=request.gap_extend
        )

        return AlignmentResponse(
            algorithm=result.algorithm,
            score=result.score,
            identity_percentage=result.identity_percentage,
            aligned_sequence_a=result.aligned_sequence_a,
            aligned_sequence_b=result.aligned_sequence_b,
            alignment_length=result.alignment_length,
            gaps=result.gaps,
            mismatches=result.mismatches,
            matches=result.matches,
            execution_time_ms=result.execution_time_ms,
            start_a=result.start_a,
            start_b=result.start_b,
            end_a=result.end_a,
            end_b=result.end_b
        )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Alignment failed: {str(e)}"
        )


@router.post(
    "/batch-pairwise",
    response_model=BatchAlignmentResponse,
    summary="Batch pairwise alignment",
    description="Perform multiple pairwise alignments in batch (for phylogenetic analysis)"
)
async def batch_align(request: BatchAlignmentRequest) -> BatchAlignmentResponse:
    """
    Batch pairwise alignment endpoint

    Aligns multiple sequence pairs in one request. Useful for phylogenetic analysis
    where you need to compute distances between all pairs of sequences.

    **Use cases:**
    - Preparing data for phylogenetic tree construction
    - Computing distance matrices for multiple sequences
    - Batch processing of alignment tasks

    **Example:**
    For 4 sequences (A, B, C, D), you might align:
    - (A, B), (A, C), (A, D)
    - (B, C), (B, D)
    - (C, D)

    Total: 6 pairwise alignments (n choose 2)

    **Returns:**
    - List of all alignment results
    - Total execution time
    """
    try:
        results = batch_pairwise_alignment(
            sequences=request.sequences,
            algorithm=request.algorithm,
            matrix_name=request.matrix,
            gap_open=request.gap_open,
            gap_extend=request.gap_extend
        )

        total_time = sum(r.execution_time_ms for r in results)

        return BatchAlignmentResponse(
            results=[
                AlignmentResponse(
                    algorithm=r.algorithm,
                    score=r.score,
                    identity_percentage=r.identity_percentage,
                    aligned_sequence_a=r.aligned_sequence_a,
                    aligned_sequence_b=r.aligned_sequence_b,
                    alignment_length=r.alignment_length,
                    gaps=r.gaps,
                    mismatches=r.mismatches,
                    matches=r.matches,
                    execution_time_ms=r.execution_time_ms,
                    start_a=r.start_a,
                    start_b=r.start_b,
                    end_a=r.end_a,
                    end_b=r.end_b
                )
                for r in results
            ],
            total_alignments=len(results),
            total_execution_time_ms=round(total_time, 2)
        )

    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Batch alignment failed: {str(e)}"
        )
