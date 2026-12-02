
"""Unit tests for production batch configuration."""

import pytest

from sortex.batch import ProductionBatch

pytestmark = pytest.mark.unit


def test_valid_batch_configuration():
    """Verify valid production targets."""

    batch = ProductionBatch(60, 40)

    assert batch.red_target == 60
    assert batch.blue_target == 40
    assert batch.total_target == 100


def test_single_color_batch():
    """Verify that a single-color batch is allowed."""

    batch = ProductionBatch(10, 0)

    assert batch.total_target == 10


def test_negative_target():
    """Verify that negative targets are rejected."""

    with pytest.raises(ValueError):
        ProductionBatch(-10, 40)


def test_zero_total_target():
    """Verify that an empty batch is rejected."""

    with pytest.raises(ValueError):
        ProductionBatch(0, 0)


def test_invalid_target_type():
    """Verify that non-integer targets are rejected."""

    with pytest.raises(TypeError):
        ProductionBatch("60", 40)


def test_batch_completion():
    """Verify that a completed batch is recognized."""

    batch = ProductionBatch(60, 40)

    assert batch.is_complete(60, 40) is True


def test_incomplete_batch():
    """Verify that both production targets must be reached."""

    batch = ProductionBatch(60, 40)

    assert batch.is_complete(60, 30) is False


def test_batch_progress():
    """Verify production progress calculation."""

    batch = ProductionBatch(60, 40)

    assert batch.get_progress(30, 20) == 50.0


def test_progress_does_not_exceed_target():
    """Verify that excess cubes do not inflate progress."""

    batch = ProductionBatch(60, 40)

    assert batch.get_progress(70, 50) == 100.0
