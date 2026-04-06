"""geo-data-hub CLI.

Usage
-----
python -m geo_data_hub.cli.main --help
python -m geo_data_hub.cli.main ingest tiger
python -m geo_data_hub.cli.main ingest acs --year 2023
python -m geo_data_hub.cli.main transform acs --year 2023
python -m geo_data_hub.cli.main build-crosswalk bg tract
python -m geo_data_hub.cli.main build-mart demographics --year 2023
"""

import sys

import click

from geo_data_hub.logging_utils import get_logger

logger = get_logger(__name__)


# ── Root group ─────────────────────────────────────────────────────────────────

@click.group()
@click.version_option(package_name="geo-data-hub")
def cli() -> None:
    """geo-data-hub: Personal US city research / public health spatial data warehouse."""


# ── ingest group ───────────────────────────────────────────────────────────────

@cli.group()
def ingest() -> None:
    """Download raw data from public sources."""


@ingest.command("tiger")
@click.option("--vintage", default=2020, show_default=True, help="Boundary vintage year.")
def ingest_tiger(vintage: int) -> None:
    """Download TIGER/Line boundary shapefiles."""
    from geo_data_hub.ingest.census import ingest_tiger_boundaries

    click.echo(f"Ingesting TIGER/Line boundaries (vintage={vintage})...")
    ingest_tiger_boundaries(vintage=vintage)


@ingest.command("acs")
@click.option("--year", default=2023, show_default=True, help="ACS 5-year end year.")
@click.option(
    "--geography",
    default="tract",
    show_default=True,
    type=click.Choice(["tract", "block_group", "county"]),
)
def ingest_acs(year: int, geography: str) -> None:
    """Download ACS 5-year estimates from the Census API."""
    from geo_data_hub.ingest.census import ingest_acs5

    click.echo(f"Ingesting ACS 5-year (year={year}, geography={geography})...")
    ingest_acs5(year=year, geography=geography)


@ingest.command("places")
@click.option("--release", default="2024", show_default=True, help="CDC PLACES release year.")
def ingest_places(release: str) -> None:
    """Download CDC PLACES health estimates."""
    from geo_data_hub.ingest.cdc import ingest_places as _ingest

    click.echo(f"Ingesting CDC PLACES (release={release})...")
    _ingest(release=release)


@ingest.command("svi")
@click.option("--year", default=2022, show_default=True, help="SVI release year.")
def ingest_svi(year: int) -> None:
    """Download CDC/ATSDR Social Vulnerability Index."""
    from geo_data_hub.ingest.cdc import ingest_svi as _ingest

    click.echo(f"Ingesting CDC SVI (year={year})...")
    _ingest(year=year)


@ingest.command("sld")
@click.option("--version", default="v3", show_default=True, help="SLD version.")
def ingest_sld(version: str) -> None:
    """Download EPA Smart Location Database."""
    from geo_data_hub.ingest.epa import ingest_sld as _ingest

    click.echo(f"Ingesting EPA Smart Location Database (version={version})...")
    _ingest(version=version)


@ingest.command("food-access")
@click.option("--year", default=2019, show_default=True, help="Atlas release year.")
def ingest_food_access(year: int) -> None:
    """Download USDA Food Access Research Atlas."""
    from geo_data_hub.ingest.usda import ingest_food_access as _ingest

    click.echo(f"Ingesting USDA Food Access Atlas (year={year})...")
    _ingest(year=year)


@ingest.command("lodes")
@click.option("--year", default=2021, show_default=True, help="LODES year.")
@click.option("--states", default=None, help="Comma-separated state abbreviations (default: all).")
def ingest_lodes(year: int, states: str | None) -> None:
    """Download LEHD LODES employment data."""
    from geo_data_hub.ingest.lehd import ingest_lodes as _ingest

    state_list = [s.strip() for s in states.split(",")] if states else None
    click.echo(f"Ingesting LEHD LODES (year={year}, states={state_list or 'all'})...")
    _ingest(year=year, states=state_list)


@ingest.command("nfhl")
@click.option("--release", default="2024", show_default=True, help="NFHL release label.")
def ingest_nfhl(release: str) -> None:
    """Download FEMA National Flood Hazard Layer."""
    from geo_data_hub.ingest.fema import ingest_nfhl as _ingest

    click.echo(f"Ingesting FEMA NFHL (release={release})...")
    _ingest(release=release)


# ── transform group ────────────────────────────────────────────────────────────

@cli.group()
def transform() -> None:
    """Transform raw data to Silver (standardized Parquet/GeoParquet)."""


@transform.command("acs")
@click.option("--year", default=2023, show_default=True)
def transform_acs(year: int) -> None:
    """Transform ACS 5-year raw JSON → silver Parquet."""
    click.echo(f"Transforming ACS (year={year})...")
    click.echo("Not yet implemented — coming in Phase 4.")
    sys.exit(1)


@transform.command("boundaries")
@click.option("--vintage", default=2020, show_default=True)
def transform_boundaries(vintage: int) -> None:
    """Convert TIGER/Line shapefiles → Silver GeoParquet."""
    from geo_data_hub.transform.build_boundaries import (
        build_bg_boundaries,
        build_county_boundaries,
        build_tract_boundaries,
        build_zcta_boundaries,
    )

    click.echo(f"Building Silver boundary files (vintage={vintage})...")
    for fn in [build_tract_boundaries, build_bg_boundaries, build_county_boundaries, build_zcta_boundaries]:
        fn(vintage=vintage)


# ── build-crosswalk command ────────────────────────────────────────────────────

@cli.command("build-crosswalk")
@click.argument("from_geog", metavar="FROM_GEOG")
@click.argument("to_geog", metavar="TO_GEOG")
@click.option("--vintage", default=2020, show_default=True)
def build_crosswalk(from_geog: str, to_geog: str, vintage: int) -> None:
    """Build a geography crosswalk file.

    \b
    Examples:
      build-crosswalk bg tract
      build-crosswalk tract county
      build-crosswalk zcta tract
    """
    key = f"{from_geog}_to_{to_geog}"
    dispatch = {
        "bg_to_tract": "geo_data_hub.transform.build_crosswalk.build_bg_to_tract",
        "tract_to_county": "geo_data_hub.transform.build_crosswalk.build_tract_to_county",
        "zcta_to_tract": "geo_data_hub.transform.build_crosswalk.build_zcta_to_tract",
    }
    if key not in dispatch:
        click.echo(
            f"Unsupported crosswalk: {from_geog!r} → {to_geog!r}. "
            f"Supported: {sorted(dispatch.keys())}",
            err=True,
        )
        sys.exit(1)

    module_path, func_name = dispatch[key].rsplit(".", 1)
    import importlib

    mod = importlib.import_module(module_path)
    fn = getattr(mod, func_name)
    click.echo(f"Building crosswalk: {from_geog} → {to_geog} (vintage={vintage})...")
    fn(vintage=vintage)


# ── build-mart command ─────────────────────────────────────────────────────────

@cli.command("build-mart")
@click.argument("mart_name", metavar="MART_NAME")
@click.option("--year", default=None, type=int, help="Target year.")
def build_mart(mart_name: str, year: int | None) -> None:
    """Build a Gold mart table.

    \b
    MART_NAME choices:
      demographics   → mart_tract_demographics_{year}.parquet
      built-env      → mart_bg_built_env_{year}.parquet
      health         → mart_tract_health_{year}.parquet
      food-access    → mart_tract_food_access_{year}.parquet
      flood          → mart_tract_flood_exposure_{year}.parquet
    """
    dispatch = {
        "demographics": ("geo_data_hub.marts.demographics", "build_demographics_mart"),
        "built-env": ("geo_data_hub.marts.built_env", "build_built_env_mart"),
        "health": ("geo_data_hub.marts.health", "build_health_mart"),
        "food-access": ("geo_data_hub.marts.food_access", "build_food_access_mart"),
        "flood": ("geo_data_hub.marts.flood", "build_flood_mart"),
    }
    if mart_name not in dispatch:
        click.echo(
            f"Unknown mart {mart_name!r}. Available: {sorted(dispatch.keys())}",
            err=True,
        )
        sys.exit(1)

    module_path, func_name = dispatch[mart_name]
    import importlib

    mod = importlib.import_module(module_path)
    fn = getattr(mod, func_name)
    click.echo(f"Building mart: {mart_name} (year={year})...")
    fn(year=year)


# ── catalog commands ───────────────────────────────────────────────────────────

@cli.command("list-datasets")
def list_datasets() -> None:
    """List all datasets registered in the catalog."""
    from geo_data_hub.loaders.catalog_loader import load_datasets

    datasets = load_datasets()
    click.echo(f"{'dataset_id':<25} {'theme':<22} {'primary_geography':<18} year")
    click.echo("-" * 75)
    for ds in datasets:
        click.echo(
            f"{ds['dataset_id']:<25} {ds.get('theme', ''):<22} "
            f"{ds['primary_geography']:<18} {ds.get('year', '')}"
        )


# ── __main__ support ───────────────────────────────────────────────────────────

if __name__ == "__main__":
    cli()
