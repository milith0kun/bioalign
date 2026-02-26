"""
Sequence parser utilities
Parse FASTA files and provide demo sequences
"""
from typing import Dict, Tuple
from pathlib import Path


def parse_fasta(fasta_content: str) -> Tuple[str, str]:
    """
    Parse FASTA format string

    Args:
        fasta_content: FASTA formatted string

    Returns:
        Tuple of (header, sequence)
    """
    lines = fasta_content.strip().split('\n')
    header = lines[0].lstrip('>')
    sequence = ''.join(lines[1:]).replace(' ', '').replace('\n', '')
    return header, sequence


def load_sequence_file(file_path: str) -> Tuple[str, str]:
    """
    Load sequence from FASTA file

    Args:
        file_path: Path to FASTA file

    Returns:
        Tuple of (header, sequence)
    """
    with open(file_path, 'r') as f:
        content = f.read()
    return parse_fasta(content)


# Demo sequences metadata
DEMO_SEQUENCES = {
    "hemoglobin_human": {
        "accession": "NP_000509.1",
        "organism": "Homo sapiens",
        "length": 147,
        "description": "Hemoglobin subunit beta",
        "file": "hemoglobin_human.fasta",
        "group": "Oxygen Transport"
    },
    "hemoglobin_chimp": {
        "accession": "XP_001149234.1",
        "organism": "Pan troglodytes",
        "length": 147,
        "description": "Hemoglobin subunit beta",
        "file": "hemoglobin_chimp.fasta",
        "group": "Oxygen Transport"
    },
    "cytochrome_c_human": {
        "accession": "NP_061820.1",
        "organism": "Homo sapiens",
        "length": 105,
        "description": "Cytochrome c",
        "file": "cytochrome_c_human.fasta",
        "group": "Respiratory Chain"
    },
    "cytochrome_c_horse": {
        "accession": "NP_001075274.1",
        "organism": "Equus caballus",
        "length": 104,
        "description": "Cytochrome c",
        "file": "cytochrome_c_horse.fasta",
        "group": "Respiratory Chain"
    },
    "cytochrome_c_chicken": {
        "accession": "NP_001026406.1",
        "organism": "Gallus gallus",
        "length": 105,
        "description": "Cytochrome c",
        "file": "cytochrome_c_chicken.fasta",
        "group": "Respiratory Chain"
    },
    "insulin_human": {
        "accession": "NP_000198.1",
        "organism": "Homo sapiens",
        "length": 110,
        "description": "Insulin",
        "file": "insulin_human.fasta",
        "group": "Glucose Metabolism"
    },
    "insulin_dog": {
        "accession": "NP_001003169.1",
        "organism": "Canis familiaris",
        "length": 110,
        "description": "Insulin",
        "file": "insulin_dog.fasta",
        "group": "Glucose Metabolism"
    }
}


def get_demo_sequence(sequence_id: str, data_dir: str = "data/test_sequences") -> str:
    """
    Get a demo sequence by ID

    Args:
        sequence_id: ID from DEMO_SEQUENCES
        data_dir: Directory containing FASTA files

    Returns:
        Sequence string

    Raises:
        ValueError: If sequence_id is not found
    """
    if sequence_id not in DEMO_SEQUENCES:
        raise ValueError(f"Unknown sequence ID: {sequence_id}")

    metadata = DEMO_SEQUENCES[sequence_id]
    file_path = Path(data_dir) / metadata["file"]

    if not file_path.exists():
        raise FileNotFoundError(f"Sequence file not found: {file_path}")

    _, sequence = load_sequence_file(str(file_path))
    return sequence


def get_demo_cases() -> Dict[str, Dict]:
    """
    Get predefined demo cases for the UI

    Returns:
        Dictionary of demo cases with sequences and expected results
    """
    return {
        "hemoglobin_primate": {
            "name": "Hemoglobin: Human vs Chimp",
            "description": "Highly conserved protein between primates (~98-99% identity expected)",
            "sequence_a_id": "hemoglobin_human",
            "sequence_b_id": "hemoglobin_chimp",
            "algorithm": "needleman_wunsch",
            "expected_identity": 98,
            "interpretation": "Almost identical proteins, recent divergence (~6M years)"
        },
        "cytochrome_mammal": {
            "name": "Cytochrome C: Human vs Horse",
            "description": "Conserved respiratory protein across mammals (~85% identity expected)",
            "sequence_a_id": "cytochrome_c_human",
            "sequence_b_id": "cytochrome_c_horse",
            "algorithm": "needleman_wunsch",
            "expected_identity": 85,
            "interpretation": "Highly conserved due to critical function in respiration"
        },
        "insulin_mammal": {
            "name": "Insulin: Human vs Dog",
            "description": "Metabolic hormone comparison (~90% identity expected)",
            "sequence_a_id": "insulin_human",
            "sequence_b_id": "insulin_dog",
            "algorithm": "needleman_wunsch",
            "expected_identity": 90,
            "interpretation": "High conservation in glucose metabolism regulation"
        }
    }
