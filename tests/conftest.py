
"""Shared fixtures for the SORTEX test automation framework."""

import pytest

from sortex.machine import SortingMachine


@pytest.fixture
def machine():
    """Provide a fresh sorting machine for each test."""
    return SortingMachine()
