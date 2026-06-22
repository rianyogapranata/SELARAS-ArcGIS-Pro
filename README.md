# SELARAS ArcGIS Pro Automation

Python automation scripts for ArcGIS Pro Pertek map production.

## Toolbox

Create an ArcGIS Toolbox named `SELARAS.atbx`, then add these Python Script Tools:

| Tool | Script | Parameters |
| --- | --- | --- |
| Load Berkas | `scripts/load_berkas.py` | `Input Bidang Tanah` Feature Layer, `Input Hasil PTP` Feature Layer |
| Auto Zoom Layout | `scripts/auto_zoom_layout.py` | `Input Bidang Tanah` Feature Layer |
| Export PDF Layout | `scripts/export_pdf_layout.py` | optional `Output Folder` Folder |
| Merge PDF | `scripts/merge_pdf.py` | optional `Output Folder` Folder |
| Full Auto | `scripts/full_auto.py` | `Input Bidang Tanah` Feature Layer, optional `Input Hasil PTP` Feature Layer |

## Expected Project Setup

- APRX must be saved before running export or merge.
- Layouts must be named `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`.
- The map frame named `Petunjuk Lokasi` is skipped during auto zoom.
- `Input Bidang Tanah` must contain exactly one polygon.
- Dynamic text and layout templates should already be configured in the APRX.

## Output Rules

- Individual layout PDFs are exported as `1.pdf` through `8.pdf`.
- Merged PDF is saved in the APRX folder using the APRX name.
- If the merged PDF exists, the script creates `_v2`, `_v3`, and so on.

## Notes

The implementation does not use `aprx.listViews()` and does not automate the active map view. All zoom operations target layout map frames only.
