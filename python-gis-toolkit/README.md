# Python GIS Toolkit

Reusable Python utilities for spatial data validation, coordinate reference system handling, vector processing, batch conversion, and repeatable geospatial data preparation.

## Portfolio Value

This repository shows practical Python GIS engineering skills beyond desktop GIS: clean modules, CLI-ready workflows, testable spatial utilities, and documentation suitable for production teams.

## Planned Capabilities

- Validate geometry type, empty geometries, invalid polygons, duplicate IDs, and missing attributes.
- Convert between Shapefile, GeoPackage, GeoJSON, CSV, and Parquet-friendly workflows.
- Reproject datasets safely with explicit CRS checks.
- Clip, dissolve, buffer, overlay, and spatial join vector layers.
- Generate lightweight QA reports for spatial datasets.
- Provide command-line utilities for batch GIS processing.

## Suggested Repository Structure

```text
python-gis-toolkit/
  src/gis_toolkit/  Python package source
  tests/            Unit tests and fixtures
  docs/             Usage guides and examples
  examples/         Sample scripts and small demo datasets
```

## Technology Stack

- Python
- GeoPandas
- Shapely
- Fiona
- PyProj
- Rasterio
- Pandas
- pytest

## Example CLI Ideas

```bash
gis-toolkit validate parcels.gpkg --layer parcels
gis-toolkit reproject input.geojson output.gpkg --epsg 4326
gis-toolkit report dataset.gpkg --output qa-report.html
```

## Quality Standards

- Small, composable functions.
- Type hints for public APIs.
- Unit tests for geometry and CRS edge cases.
- Clear error messages for invalid inputs.
- Example data kept small and license-safe.

## Resume Keywords

`Python GIS` `GeoPandas` `Shapely` `Spatial ETL` `CRS Transformation` `Vector Processing` `Geospatial Data QA` `Command Line Tools`

## License

MIT
