"""Tests for GEOID standardization utilities."""

import pandas as pd
import pytest

from geo_data_hub.transform.standardize_geoid import (
    GEOID_LENGTHS,
    extract_parent_geoid,
    standardize_geoid,
    validate_geoid_series,
)

# ── standardize_geoid ─────────────────────────────────────────────────────────

class TestStandardizeGeoid:
    def test_county_zero_pad(self):
        assert standardize_geoid("6037", "county") == "06037"

    def test_county_already_padded(self):
        assert standardize_geoid("06037", "county") == "06037"

    def test_county_integer_input(self):
        assert standardize_geoid(6037, "county") == "06037"

    def test_tract_zero_pad(self):
        assert standardize_geoid("6037137000", "tract") == "06037137000"

    def test_tract_integer_input(self):
        assert standardize_geoid(6037137000, "tract") == "06037137000"

    def test_tract_correct_length(self):
        result = standardize_geoid("06037137000", "tract")
        assert len(result) == 11

    def test_block_group_correct_length(self):
        result = standardize_geoid("060371370001", "block_group")
        assert len(result) == 12

    def test_zcta_zero_pad(self):
        assert standardize_geoid("1001", "zcta") == "01001"

    def test_zcta_no_pad_needed(self):
        assert standardize_geoid("90210", "zcta") == "90210"

    def test_raises_for_unknown_geog_type(self):
        with pytest.raises(KeyError, match="Unknown geog_type"):
            standardize_geoid("123", "state")

    def test_raises_for_too_long_geoid(self):
        with pytest.raises(ValueError):
            standardize_geoid("123456", "county")  # 6 chars > 5 expected

    def test_all_geog_types_supported(self):
        """Verify all GEOID_LENGTHS types work without error."""
        examples = {
            "county": "6037",
            "tract": "6037137000",
            "block_group": "60371370001",
            "zcta": "1001",
        }
        for geog_type, raw in examples.items():
            result = standardize_geoid(raw, geog_type)
            assert len(result) == GEOID_LENGTHS[geog_type]


# ── validate_geoid_series ─────────────────────────────────────────────────────

class TestValidateGeoidSeries:
    def test_basic_county_series(self):
        s = pd.Series(["6037", "1001", "36061"])
        result = validate_geoid_series(s, "county")
        assert list(result) == ["06037", "01001", "36061"]
        assert result.str.len().eq(5).all()

    def test_mixed_int_string_series(self):
        s = pd.Series([6037, 1001, 36061])
        result = validate_geoid_series(s, "county")
        assert result.str.len().eq(5).all()

    def test_raises_on_too_long(self):
        s = pd.Series(["123456"])  # 6 chars, county expects 5
        with pytest.raises(ValueError, match="exceed the expected length"):
            validate_geoid_series(s, "county")

    def test_tract_series_length(self):
        s = pd.Series(["6037137000", "6037138000"])
        result = validate_geoid_series(s, "tract")
        assert result.str.len().eq(11).all()


# ── extract_parent_geoid ──────────────────────────────────────────────────────

class TestExtractParentGeoid:
    def test_tract_parent_is_county(self):
        assert extract_parent_geoid("06037137000", "tract") == "06037"

    def test_block_group_parent_is_tract(self):
        assert extract_parent_geoid("060371370001", "block_group") == "06037137000"

    def test_raises_for_county(self):
        with pytest.raises(KeyError):
            extract_parent_geoid("06037", "county")

    def test_raises_for_zcta(self):
        with pytest.raises(KeyError):
            extract_parent_geoid("90210", "zcta")


# ── GEOID_LENGTHS constant ────────────────────────────────────────────────────

class TestGeoidLengths:
    def test_county_length(self):
        assert GEOID_LENGTHS["county"] == 5

    def test_tract_length(self):
        assert GEOID_LENGTHS["tract"] == 11

    def test_block_group_length(self):
        assert GEOID_LENGTHS["block_group"] == 12

    def test_zcta_length(self):
        assert GEOID_LENGTHS["zcta"] == 5
