"""Tests for Gold mart construction (Phase 7).

All tests are skipped until Phase 7 implementation is complete.
"""

import pytest


@pytest.mark.skip(reason="Mart implementation pending — Phase 7")
def test_demographics_mart_required_columns():
    """Demographics mart must contain all required columns."""
    from geo_data_hub.loaders.parquet_loader import load_gold_mart

    df = load_gold_mart("mart_tract_demographics", 2023)
    required = ["geoid", "geog_type", "year", "total_pop", "median_hhi"]
    for col in required:
        assert col in df.columns, f"Missing column: {col!r}"


@pytest.mark.skip(reason="Mart implementation pending — Phase 7")
def test_demographics_mart_geoid_length():
    """All tract GEOIDs in demographics mart must be 11 characters."""
    from geo_data_hub.loaders.parquet_loader import load_gold_mart

    df = load_gold_mart("mart_tract_demographics", 2023)
    assert df["geoid"].str.len().eq(11).all()


@pytest.mark.skip(reason="Mart implementation pending — Phase 7")
def test_health_mart_no_null_geoids():
    """Health mart must not contain null GEOIDs."""
    from geo_data_hub.loaders.parquet_loader import load_gold_mart

    df = load_gold_mart("mart_tract_health", 2024)
    assert df["geoid"].notna().all()
