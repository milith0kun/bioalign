"""
Common schemas used across the application
"""
from pydantic import BaseModel
from typing import Optional


class HealthCheckResponse(BaseModel):
    """Health check response"""
    status: str
    version: str
    message: str


class ErrorResponse(BaseModel):
    """Standard error response"""
    detail: str
    error_type: Optional[str] = None


class SequenceInfo(BaseModel):
    """Information about a biological sequence"""
    accession: str
    organism: str
    length: int
    description: str
    sequence: Optional[str] = None

    class Config:
        schema_extra = {
            "example": {
                "accession": "NP_000509.1",
                "organism": "Homo sapiens",
                "length": 147,
                "description": "Hemoglobin subunit beta",
                "sequence": "MVHLTPEEKSAVTALWGKVNVDEVGGEALGRLLVVYPWTQRFFESFGDLSTPDAVMGNPKVKAHGKKVLGAFSDGLAHLDNLKGTFATLSELHCDKLHVDPENFRLLGNVLVCVLAHHFGKEFTPPVQAAYQKVVAGVANALAHKYH"
            }
        }
