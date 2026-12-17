"""Unit tests for landmark feature sequence preparation."""
import numpy as np
import pytest

from src.config import FEATURES_PER_FRAME, SEQUENCE_LENGTH
from src.features import fit_sequence


def test_fit_sequence_pads_short_sequences():
    frames = np.ones((5, FEATURES_PER_FRAME), dtype=np.float32)
    result = fit_sequence(frames, SEQUENCE_LENGTH)

    assert result.shape == (SEQUENCE_LENGTH, FEATURES_PER_FRAME)
    np.testing.assert_array_equal(result[:5], frames)
    np.testing.assert_array_equal(result[5:], 0.0)


def test_fit_sequence_samples_long_sequences_uniformly():
    frames = np.arange(60 * FEATURES_PER_FRAME, dtype=np.float32)
    frames = frames.reshape(60, FEATURES_PER_FRAME)

    result = fit_sequence(frames, SEQUENCE_LENGTH)

    assert result.shape == (SEQUENCE_LENGTH, FEATURES_PER_FRAME)
    np.testing.assert_array_equal(result[0], frames[0])
    np.testing.assert_array_equal(result[-1], frames[-1])


def test_fit_sequence_rejects_wrong_feature_dimension():
    frames = np.zeros((10, FEATURES_PER_FRAME - 1), dtype=np.float32)

    with pytest.raises(ValueError, match="Expected"):
        fit_sequence(frames, SEQUENCE_LENGTH)


def test_fit_sequence_handles_empty_input():
    frames = np.empty((0, FEATURES_PER_FRAME), dtype=np.float32)

    result = fit_sequence(frames, SEQUENCE_LENGTH)

    assert result.shape == (SEQUENCE_LENGTH, FEATURES_PER_FRAME)
    assert np.count_nonzero(result) == 0
