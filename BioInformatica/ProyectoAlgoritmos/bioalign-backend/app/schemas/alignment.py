"""
Pydantic schemas for alignment API endpoints
"""
from pydantic import BaseModel, Field, validator
from typing import Optional, List


class AlignmentRequest(BaseModel):
    """Request schema for sequence alignment"""
    sequence_a: str = Field(..., min_length=1, description="First sequence to align")
    sequence_b: str = Field(..., min_length=1, description="Second sequence to align")
    matrix: str = Field(default="BLOSUM62", description="Substitution matrix (BLOSUM62, PAM250, IDENTITY)")
    gap_open: int = Field(default=-10, description="Gap opening penalty (negative value)")
    gap_extend: int = Field(default=-1, description="Gap extension penalty (negative value)")

    @validator('sequence_a', 'sequence_b')
    def validate_sequence(cls, v):
        """Validate that sequences are not empty and contain valid characters"""
        v = v.upper().strip()
        if not v:
            raise ValueError("Sequence cannot be empty")
        # Allow standard amino acids and gap character
        valid_chars = set('ARNDCQEGHILKMFPSTWYV-BZX*')
        if not all(c in valid_chars for c in v):
            invalid = set(v) - valid_chars
            raise ValueError(f"Sequence contains invalid characters: {invalid}")
        return v

    @validator('matrix')
    def validate_matrix(cls, v):
        """Validate matrix name"""
        valid_matrices = ['BLOSUM62', 'PAM250', 'IDENTITY']
        if v.upper() not in valid_matrices:
            raise ValueError(f"Invalid matrix. Must be one of: {valid_matrices}")
        return v.upper()

    @validator('gap_open', 'gap_extend')
    def validate_gap_penalty(cls, v):
        """Validate that gap penalties are negative"""
        if v > 0:
            raise ValueError("Gap penalties must be negative or zero")
        return v


class AlignmentResponse(BaseModel):
    """Response schema for sequence alignment"""
    algorithm: str
    score: float
    identity_percentage: float
    aligned_sequence_a: str
    aligned_sequence_b: str
    alignment_length: int
    gaps: int
    mismatches: int
    matches: int
    execution_time_ms: float
    start_a: Optional[int] = None
    start_b: Optional[int] = None
    end_a: Optional[int] = None
    end_b: Optional[int] = None

    class Config:
        schema_extra = {
            "example": {
                "algorithm": "needleman_wunsch",
                "score": 645.0,
                "identity_percentage": 94.5,
                "aligned_sequence_a": "MVHLTPEEKSAVTALWGKVNVDEV",
                "aligned_sequence_b": "MVHLTPEEKALVTALWGKVNVDEA",
                "alignment_length": 147,
                "gaps": 2,
                "mismatches": 6,
                "matches": 139,
                "execution_time_ms": 45.2
            }
        }


class BatchAlignmentRequest(BaseModel):
    """Request schema for batch alignment"""
    sequences: List[tuple[str, str]] = Field(..., description="List of (seq_a, seq_b) tuples")
    algorithm: str = Field(default="needleman_wunsch", description="Algorithm to use")
    matrix: str = Field(default="BLOSUM62", description="Substitution matrix")
    gap_open: int = Field(default=-10, description="Gap opening penalty")
    gap_extend: int = Field(default=-1, description="Gap extension penalty")

    @validator('algorithm')
    def validate_algorithm(cls, v):
        """Validate algorithm name"""
        valid = ['needleman_wunsch', 'smith_waterman']
        if v not in valid:
            raise ValueError(f"Invalid algorithm. Must be one of: {valid}")
        return v


class BatchAlignmentResponse(BaseModel):
    """Response schema for batch alignment"""
    results: List[AlignmentResponse]
    total_alignments: int
    total_execution_time_ms: float
