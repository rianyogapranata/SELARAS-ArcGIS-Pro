# ArcGIS Layout Automation

Professional ArcGIS Pro automation toolkit for updating map layers, controlling layout map frames, exporting standardized PDFs, and reducing repetitive production mapping work.

## Portfolio Value

This project demonstrates ArcPy automation, GIS production workflow design, reusable Python modules, and clear documentation for enterprise mapping teams.

## Use Cases

- Replace layout layer data sources from a selected parcel or project dataset.
- Zoom multiple layout map frames to an input polygon using approved cartographic scales.
- Export numbered ArcGIS Pro layouts to PDF.
- Merge individual PDF outputs into a final deliverable.
- Standardize repetitive land administration and technical map production workflows.

## Core Capabilities

- ArcGIS Pro project and layout discovery.
- Feature layer validation before processing.
- Data source update helpers for repeated map/layer pairs.
- Extent and scale calculation for consistent map frames.
- Batch PDF export and final PDF merge workflow.
- Script Tool friendly entry points for ArcGIS Toolboxes.

## Suggested Repository Structure

```text
arcgis-layout-automation/
  scripts/          ArcGIS Script Tool entry points
  src/              Reusable ArcPy automation modules
  tests/            Unit tests for pure Python helpers
  docs/             Setup notes, screenshots, and workflow diagrams
  examples/         Sample configuration files and expected outputs
```

## Technology Stack

- Python 3.x
- ArcGIS Pro
- ArcPy
- PyPDF or pypdf for PDF merge workflows
- pytest for testable non-ArcPy utilities

## Getting Started

1. Clone the repository.
2. Open the target ArcGIS Pro project.
3. Create an ArcGIS Toolbox and register the scripts in `scripts/`.
4. Configure expected map, layer, layout, and map frame names.
5. Run the workflow against a validated polygon feature layer.

## Example Workflow

```text
Input polygon feature layer
  -> validate geometry and feature count
  -> update target layer data sources
  -> zoom layout map frames
  -> export layout PDFs
  -> merge final deliverable
```

## Resume Keywords

`ArcGIS Pro` `ArcPy` `Python Automation` `GIS Production` `PDF Export` `Map Layout Automation` `Cadastral Mapping` `Spatial Workflow Automation`

## License

MIT
