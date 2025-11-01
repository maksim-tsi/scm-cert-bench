"""
Unit tests for utility functions

Tests:
- JSONL I/O
- UN/LOCODE validation
- Distance calculations
- Data validation
"""

import pytest
from generation.utils import (
    validate_unlocode,
    haversine_distance,
    load_jsonl,
    save_jsonl
)


def test_validate_unlocode():
    """Test UN/LOCODE validation."""
    assert validate_unlocode("PLGDN") == True
    assert validate_unlocode("ESBCN") == True
    assert validate_unlocode("US123") == True
    assert validate_unlocode("TOOLONG") == False
    assert validate_unlocode("ABC") == False


def test_haversine_distance():
    """Test distance calculation between known points."""
    # Distance between Barcelona and Gdansk (approx 1850 km)
    lat1, lon1 = 41.3851, 2.1734  # Barcelona
    lat2, lon2 = 54.3520, 18.6466  # Gdansk
    
    distance = haversine_distance(lat1, lon1, lat2, lon2)
    assert 1800 < distance < 1900  # Allow some margin


# TODO: Add more test cases
