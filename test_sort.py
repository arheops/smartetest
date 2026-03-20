import pytest

from sort import sort


# --- STANDARD: neither bulky nor heavy ---

def test_standard_small_light():
    assert sort(10, 10, 10, 5) == "STANDARD"


def test_standard_just_under_volume_threshold():
    # 99 * 100 * 100 = 990_000 < 1_000_000
    assert sort(99, 100, 100, 19) == "STANDARD"


def test_standard_just_under_dimension_threshold():
    # 149 * 149 * 44 = 977_396 < 1_000_000, all dims < 150
    assert sort(149, 149, 44, 19) == "STANDARD"


def test_standard_zero_mass():
    assert sort(10, 10, 10, 0) == "STANDARD"


def test_standard_minimal_package():
    assert sort(1, 1, 1, 1) == "STANDARD"


# --- SPECIAL: bulky only ---

def test_special_bulky_by_volume():
    # 100 * 100 * 100 = 1_000_000 (exactly threshold)
    assert sort(100, 100, 100, 10) == "SPECIAL"


def test_special_bulky_volume_exceeds():
    assert sort(200, 200, 200, 5) == "SPECIAL"


def test_special_bulky_by_width():
    assert sort(150, 1, 1, 1) == "SPECIAL"


def test_special_bulky_by_height():
    assert sort(1, 150, 1, 1) == "SPECIAL"


def test_special_bulky_by_length():
    assert sort(1, 1, 150, 1) == "SPECIAL"


def test_special_bulky_dimension_exceeds():
    assert sort(200, 1, 1, 1) == "SPECIAL"


# --- SPECIAL: heavy only ---

def test_special_heavy_at_threshold():
    assert sort(10, 10, 10, 20) == "SPECIAL"


def test_special_heavy_above_threshold():
    assert sort(10, 10, 10, 50) == "SPECIAL"


# --- REJECTED: both bulky and heavy ---

def test_rejected_bulky_volume_and_heavy():
    assert sort(100, 100, 100, 20) == "REJECTED"


def test_rejected_bulky_dimension_and_heavy():
    assert sort(150, 1, 1, 20) == "REJECTED"


def test_rejected_very_bulky_and_very_heavy():
    assert sort(200, 200, 200, 100) == "REJECTED"


# --- Edge cases ---

def test_edge_volume_exactly_at_threshold():
    # 1000 * 1000 * 1 = 1_000_000
    assert sort(1000, 1000, 1, 0) == "SPECIAL"


def test_edge_mass_exactly_at_threshold():
    assert sort(1, 1, 1, 20) == "SPECIAL"


def test_edge_both_exactly_at_thresholds():
    assert sort(100, 100, 100, 20) == "REJECTED"


def test_edge_float_dimensions():
    # 99.5 * 100.5 * 100 = 999_975 < 1_000_000
    assert sort(99.5, 100.5, 100, 19.9) == "STANDARD"


def test_edge_float_just_over_mass():
    assert sort(10, 10, 10, 20.0) == "SPECIAL"


def test_edge_large_flat_package():
    # 149 * 149 * 50 = 1_110_050 >= 1_000_000 → bulky
    assert sort(149, 149, 50, 5) == "SPECIAL"


# --- Invalid input ---

def test_invalid_negative_dimension():
    assert sort(-1, 10, 10, 5) == "REJECTED"


def test_invalid_negative_mass():
    assert sort(10, 10, 10, -5) == "REJECTED"


def test_invalid_string_input():
    assert sort("ten", 10, 10, 5) == "REJECTED"


def test_invalid_none_input():
    assert sort(None, 10, 10, 5) == "REJECTED"