"""Tests for YAML catalog loading and validation."""

import pytest

from geo_data_hub.loaders.catalog_loader import (
    REQUIRED_DATASET_FIELDS,
    REQUIRED_GEOGRAPHY_FIELDS,
    REQUIRED_VARIABLE_FIELDS,
    get_dataset,
    get_geography,
    get_variables_for_dataset,
    load_datasets,
    load_geography,
    load_variables,
)

# ── datasets.yml ──────────────────────────────────────────────────────────────

class TestLoadDatasets:
    def test_returns_list(self):
        datasets = load_datasets()
        assert isinstance(datasets, list)

    def test_non_empty(self):
        datasets = load_datasets()
        assert len(datasets) > 0, "datasets.yml must contain at least one entry"

    def test_required_fields_present(self):
        datasets = load_datasets()
        for ds in datasets:
            for field in REQUIRED_DATASET_FIELDS:
                assert field in ds, (
                    f"Dataset {ds.get('dataset_id')!r} is missing required field {field!r}"
                )

    def test_dataset_ids_unique(self):
        datasets = load_datasets()
        ids = [ds["dataset_id"] for ds in datasets]
        assert len(ids) == len(set(ids)), f"Duplicate dataset_ids found: {ids}"

    def test_known_dataset_present(self):
        datasets = load_datasets()
        ids = {ds["dataset_id"] for ds in datasets}
        assert "acs5_2023" in ids

    def test_get_dataset_returns_dict(self):
        ds = get_dataset("acs5_2023")
        assert isinstance(ds, dict)
        assert ds["dataset_id"] == "acs5_2023"

    def test_get_dataset_raises_for_unknown(self):
        with pytest.raises(KeyError):
            get_dataset("does_not_exist_xyz")


# ── variables.yml ─────────────────────────────────────────────────────────────

class TestLoadVariables:
    def test_returns_list(self):
        variables = load_variables()
        assert isinstance(variables, list)

    def test_non_empty(self):
        variables = load_variables()
        assert len(variables) > 0

    def test_required_fields_present(self):
        variables = load_variables()
        for var in variables:
            for field in REQUIRED_VARIABLE_FIELDS:
                assert field in var, (
                    f"Variable {var.get('standard_variable_name')!r} "
                    f"is missing required field {field!r}"
                )

    def test_is_additive_is_bool(self):
        variables = load_variables()
        for var in variables:
            assert isinstance(var["is_additive"], bool), (
                f"Variable {var.get('standard_variable_name')!r}: "
                f"is_additive must be bool, got {type(var['is_additive'])}"
            )

    def test_recommended_weight_type_valid(self):
        valid_weights = {"area", "population", "none"}
        variables = load_variables()
        for var in variables:
            wt = var["recommended_weight_type"]
            assert wt in valid_weights, (
                f"Variable {var.get('standard_variable_name')!r}: "
                f"recommended_weight_type={wt!r} not in {valid_weights}"
            )

    def test_get_variables_for_dataset(self):
        vars_acs = get_variables_for_dataset("acs5_2023")
        assert len(vars_acs) > 0
        assert all(v["dataset_id"] == "acs5_2023" for v in vars_acs)


# ── geography.yml ─────────────────────────────────────────────────────────────

class TestLoadGeography:
    def test_returns_list(self):
        geographies = load_geography()
        assert isinstance(geographies, list)

    def test_four_standard_types_present(self):
        geographies = load_geography()
        types = {g["geog_type"] for g in geographies}
        expected = {"county", "tract", "block_group", "zcta"}
        assert expected.issubset(types), (
            f"Missing standard geog_types: {expected - types}"
        )

    def test_required_fields_present(self):
        geographies = load_geography()
        for geo in geographies:
            for field in REQUIRED_GEOGRAPHY_FIELDS:
                assert field in geo, (
                    f"Geography {geo.get('geog_type')!r} is missing "
                    f"required field {field!r}"
                )

    def test_geoid_lengths_correct(self):
        from geo_data_hub.transform.standardize_geoid import GEOID_LENGTHS

        geographies = load_geography()
        for geo in geographies:
            gt = geo["geog_type"]
            if gt in GEOID_LENGTHS:
                assert geo["geoid_len"] == GEOID_LENGTHS[gt], (
                    f"Geography {gt!r}: catalog geoid_len={geo['geoid_len']}, "
                    f"but standardize_geoid expects {GEOID_LENGTHS[gt]}"
                )

    def test_get_geography_returns_dict(self):
        geo = get_geography("tract")
        assert geo["geog_type"] == "tract"
        assert geo["geoid_len"] == 11

    def test_get_geography_raises_for_unknown(self):
        with pytest.raises(KeyError):
            get_geography("municipality")
