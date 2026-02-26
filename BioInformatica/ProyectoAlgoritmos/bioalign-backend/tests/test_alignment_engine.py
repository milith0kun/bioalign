"""
Unit tests for alignment engine
Tests for Needleman-Wunsch and Smith-Waterman algorithms
"""
import pytest
from app.services.alignment_engine import needleman_wunsch, smith_waterman


class TestNeedlemanWunsch:
    """Tests for Needleman-Wunsch global alignment"""

    def test_identical_sequences(self):
        """Identical sequences should give 100% identity"""
        seq = "ACDEFGH"
        result = needleman_wunsch(seq, seq, "BLOSUM62", -10, -1)

        assert result.identity_percentage == 100.0
        assert result.aligned_sequence_a == seq
        assert result.aligned_sequence_b == seq
        assert result.gaps == 0
        assert result.mismatches == 0
        assert result.matches == len(seq)

    def test_simple_alignment(self):
        """Test simple alignment with known result"""
        seq_a = "HEAGAWGHEE"
        seq_b = "PAWHEAE"
        result = needleman_wunsch(seq_a, seq_b, "BLOSUM62", -8, -1)

        # Check that alignment was computed
        assert result.score is not None
        assert result.alignment_length > 0
        assert len(result.aligned_sequence_a) == len(result.aligned_sequence_b)

        # Should have some gaps (sequences are different lengths)
        assert result.gaps > 0

    def test_completely_different_sequences(self):
        """Completely different sequences should have low identity"""
        seq_a = "AAAA"
        seq_b = "GGGG"
        result = needleman_wunsch(seq_a, seq_b, "IDENTITY", -5, -1)

        # No matches expected with identity matrix
        assert result.identity_percentage < 50.0

    def test_with_gaps(self):
        """Test alignment requiring gaps"""
        seq_a = "ACGT"
        seq_b = "AGT"
        result = needleman_wunsch(seq_a, seq_b, "IDENTITY", -5, -1)

        # Should introduce gap to align properly
        assert result.gaps > 0
        assert len(result.aligned_sequence_a) == len(result.aligned_sequence_b)

    def test_case_insensitive(self):
        """Algorithm should handle lowercase input"""
        seq_a = "acgt"
        seq_b = "ACGT"
        result = needleman_wunsch(seq_a, seq_b, "IDENTITY", -5, -1)

        assert result.identity_percentage == 100.0

    def test_execution_time_recorded(self):
        """Should record execution time"""
        seq_a = "ACDEFGHIKLMNPQRSTVWY"
        seq_b = "ACDEFGHIKLMNPQRSTVWY"
        result = needleman_wunsch(seq_a, seq_b, "BLOSUM62", -10, -1)

        assert result.execution_time_ms > 0


class TestSmithWaterman:
    """Tests for Smith-Waterman local alignment"""

    def test_finds_local_match(self):
        """Should find local matching region"""
        seq_a = "XXXABCDEFXXX"
        seq_b = "YYYABCDEFYYY"
        result = smith_waterman(seq_a, seq_b, "IDENTITY", -5, -1)

        # Should find the ABCDEF region
        assert "ABCDEF" in result.aligned_sequence_a
        assert "ABCDEF" in result.aligned_sequence_b
        assert result.identity_percentage > 90.0

    def test_returns_positions(self):
        """Should return start and end positions of local alignment"""
        seq_a = "AAAABBBCCCC"
        seq_b = "XXXXBBBXXXX"
        result = smith_waterman(seq_a, seq_b, "IDENTITY", -5, -1)

        # Should have position information
        assert result.start_a is not None
        assert result.start_b is not None
        assert result.end_a is not None
        assert result.end_b is not None

        # Positions should be valid
        assert 0 <= result.start_a <= result.end_a
        assert 0 <= result.start_b <= result.end_b

    def test_no_similarity_gives_empty_alignment(self):
        """No similarity should give score 0"""
        seq_a = "AAAA"
        seq_b = "GGGG"
        result = smith_waterman(seq_a, seq_b, "IDENTITY", -5, -1)

        # Should have very low or zero score
        assert result.score <= 0 or result.alignment_length == 0

    def test_identical_sequences(self):
        """Identical sequences should align completely in local mode too"""
        seq = "ACDEFGH"
        result = smith_waterman(seq, seq, "BLOSUM62", -10, -1)

        assert result.identity_percentage == 100.0
        assert result.matches == len(seq)


class TestEdgeCases:
    """Test edge cases and error handling"""

    def test_empty_sequences_raise_error(self):
        """Empty sequences should be rejected by validation"""
        # This would be caught by Pydantic validation in the API
        # but we can test the algorithm behavior
        with pytest.raises((ValueError, IndexError)):
            needleman_wunsch("", "ACGT", "BLOSUM62", -10, -1)

    def test_very_long_sequences(self):
        """Should handle reasonably long sequences"""
        # 100 amino acids - reasonable protein length
        seq_a = "A" * 100
        seq_b = "A" * 100
        result = needleman_wunsch(seq_a, seq_b, "BLOSUM62", -10, -1)

        assert result.identity_percentage == 100.0
        assert result.execution_time_ms < 1000  # Should be fast

    def test_single_character_sequences(self):
        """Should handle single character sequences"""
        result = needleman_wunsch("A", "A", "BLOSUM62", -10, -1)

        assert result.identity_percentage == 100.0
        assert result.alignment_length == 1


class TestDifferentMatrices:
    """Test different substitution matrices"""

    def test_blosum62(self):
        """Test with BLOSUM62 matrix"""
        seq_a = "ARNDCQEGHILKMFPSTWYV"
        seq_b = "ARNDCQEGHILKMFPSTWYV"
        result = needleman_wunsch(seq_a, seq_b, "BLOSUM62", -10, -1)

        assert result.identity_percentage == 100.0

    def test_pam250(self):
        """Test with PAM250 matrix"""
        seq_a = "ACDEFGHIKLMNPQRSTVWY"
        seq_b = "ACDEFGHIKLMNPQRSTVWY"
        result = needleman_wunsch(seq_a, seq_b, "PAM250", -10, -1)

        assert result.identity_percentage == 100.0

    def test_identity(self):
        """Test with identity matrix"""
        seq_a = "ACGT"
        seq_b = "ACGT"
        result = needleman_wunsch(seq_a, seq_b, "IDENTITY", -5, -1)

        assert result.identity_percentage == 100.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
