"""Tests for crosswalk construction (Phase 6).

All tests are skipped until Phase 6 implementation is complete.
"""

import pytest


@pytest.mark.skip(reason="Crosswalk implementation pending — Phase 6")
def test_bg_to_tract_weights_sum_to_one():
    """Each block_group should map to exactly one tract with weight 1.0."""
    from geo_data_hub.loaders.parquet_loader import load_silver_table

    df = load_silver_table("crosswalk", "bg_to_tract.parquet")
    weight_sums = df.groupby("from_geoid")["weight_area"].sum()
    assert (weight_sums - 1.0).abs().max() < 1e-6


@pytest.mark.skip(reason="Crosswalk implementation pending — Phase 6")
def test_zcta_to_tract_weights_sum_to_one():
    """Each ZCTA's area weights across tracts should sum to ~1.0."""
    from geo_data_hub.loaders.parquet_loader import load_silver_table

    df = load_silver_table("crosswalk", "zcta_to_tract.parquet")
    weight_sums = df.groupby("from_geoid")["weight_area"].sum()
    # Allow small floating point error
    assert (weight_sums - 1.0).abs().max() < 0.01


@pytest.mark.skip(reason="Crosswalk implementation pending — Phase 6")
def test_crosswalk_required_columns():
    """Crosswalk files must have all required columns."""
    from geo_data_hub.loaders.parquet_loader import load_silver_table

    required = [
        "from_geog_type", "from_geoid",
        "to_geog_type", "to_geoid",
        "weight_area", "weight_population",
        "source_boundary_vintage", "target_boundary_vintage",
    ]
    df = load_silver_table("crosswalk", "bg_to_tract.parquet")
    for col in required:
        assert col in df.columns, f"Missing required crosswalk column: {col!r}"
