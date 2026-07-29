# Land Map Generator

Automated land and parcel map generation workflow for transforming validated parcel inputs into standardized map products with consistent layout rules, metadata, and quality checks.

## Portfolio Value

This repository presents a clear geospatial automation use case for land administration, cadastral mapping, planning support, and technical map production.

## Planned Capabilities

- Accept parcel boundaries from GeoPackage, Shapefile, GeoJSON, or ArcGIS feature layers.
- Validate geometry, required attributes, CRS, and feature count.
- Apply standardized symbology and map layout rules.
- Generate map sheets, overview maps, and supporting metadata.
- Export PDF, PNG, and GeoPackage deliverables.
- Produce a QA checklist for each generated map package.

## Suggested Repository Structure

```text
land-map-generator/
  src/              Map generation modules
  templates/        Layout templates and style references
  docs/             Workflow and data requirements
  examples/         Sample input and expected output notes
  tests/            Tests for validation and naming rules
```

## Input Requirements

- One project boundary or parcel dataset.
- Valid polygon geometry.
- Known coordinate reference system.
- Required attributes such as parcel ID, project name, area, owner or applicant reference, and administrative location.

## Output Package

```text
project-name/
  maps/
  data/
  metadata/
  qa-report/
```

## Quality Checklist

- Geometry is valid and non-empty.
- CRS is known and appropriate for area calculation.
- Required attributes are present.
- Map scale and extent are reproducible.
- Output filenames follow a consistent naming convention.

## Resume Keywords

`Land Mapping` `Parcel Mapping` `Cadastral Workflow` `Map Automation` `Spatial QA` `Python GIS` `Cartographic Production` `Geospatial Deliverables`

## License

MIT
