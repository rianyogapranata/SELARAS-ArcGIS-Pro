"""Reusable ArcGIS Pro automation functions for SELARAS tools.

The module is intentionally conservative: every public function can be called
from a Python Script Tool and reports progress through arcpy messaging.
"""

from __future__ import annotations

import os
from typing import Iterable, List, Optional, Sequence, Tuple

import arcpy


ALLOWED_SCALES = (250, 500, 750, 1000, 1500, 2000)
LAYOUT_NAMES = tuple(str(i) for i in range(1, 9))
SKIPPED_MAP_FRAME_NAME = "Petunjuk Lokasi"

BIDANG_LAYER_TARGETS = {
    "P1": "Lokasi yang dimohon",
    "P2": "Lokasi yang dimohon",
    "P3": "Lokasi yang dimohon",
    "P4": "Lokasi yang dimohon",
    "P567": "Lokasi yang dimohon",
    "PL": "Lokasi yg dimohon",
    "PTP": "Lokasi yang dimohon",
}

PTP_LAYER_TARGETS = {
    "PTP": "HASIL PTP",
}


# ==========================================
# ARCPY MESSAGE HELPERS
# ==========================================

def add_message(message: str) -> None:
    arcpy.AddMessage(message)


def add_warning(message: str) -> None:
    arcpy.AddWarning(message)


def add_error(message: str) -> None:
    arcpy.AddError(message)


# ==========================================
# VALIDATION
# ==========================================

def get_current_project() -> "arcpy.mp.ArcGISProject":
    """Return the currently open ArcGIS Pro project."""
    try:
        return arcpy.mp.ArcGISProject("CURRENT")
    except Exception as exc:
        raise RuntimeError("Tool must be run from inside an open ArcGIS Pro project.") from exc


def validate_dataset(dataset_path: str, label: str) -> str:
    """Validate that an input dataset exists and return its catalog path."""
    if not dataset_path:
        raise ValueError(f"{label} is required.")

    if not arcpy.Exists(dataset_path):
        raise ValueError(f"{label} does not exist: {dataset_path}")

    return arcpy.Describe(dataset_path).catalogPath


def validate_single_polygon(dataset_path: str) -> None:
    """Validate that the bidang input contains one polygon feature."""
    desc = arcpy.Describe(dataset_path)
    if getattr(desc, "shapeType", "").lower() != "polygon":
        raise ValueError("Input Bidang Tanah must be a polygon feature class or layer.")

    count = int(arcpy.management.GetCount(dataset_path)[0])
    if count != 1:
        raise ValueError(f"Input Bidang Tanah must contain exactly one polygon. Found: {count}")


# ==========================================
# PROJECT HELPERS
# ==========================================

def get_project_folder(aprx: "arcpy.mp.ArcGISProject") -> str:
    """Return the folder containing the APRX."""
    if not aprx.filePath:
        raise ValueError("Current ArcGIS Pro project has not been saved. Save the APRX first.")
    return os.path.dirname(aprx.filePath)


def get_project_name(aprx: "arcpy.mp.ArcGISProject") -> str:
    """Return APRX base name without extension."""
    if not aprx.filePath:
        raise ValueError("Current ArcGIS Pro project has not been saved. Save the APRX first.")
    return os.path.splitext(os.path.basename(aprx.filePath))[0]


def get_layouts_by_name(
    aprx: "arcpy.mp.ArcGISProject",
    layout_names: Sequence[str] = LAYOUT_NAMES,
) -> List["arcpy._mp.Layout"]:
    """Return layouts in the requested order."""
    layouts = []
    all_layouts = {layout.name: layout for layout in aprx.listLayouts()}

    for layout_name in layout_names:
        layout = all_layouts.get(layout_name)
        if layout is None:
            raise ValueError(f"Layout not found: {layout_name}")
        layouts.append(layout)

    return layouts


def find_map(aprx: "arcpy.mp.ArcGISProject", map_name: str) -> Optional["arcpy._mp.Map"]:
    matches = aprx.listMaps(map_name)
    return matches[0] if matches else None


def find_layer(map_obj: "arcpy._mp.Map", layer_name: str):
    for layer in map_obj.listLayers():
        if layer.name == layer_name:
            return layer
    return None


# ==========================================
# UPDATE DATASOURCE
# ==========================================

def _update_layer_datasource(layer, dataset_path: str) -> None:
    """Update one layer datasource using ArcGIS Pro supported APIs."""
    last_error = None

    update_attempts = (
        lambda: layer.updateConnectionProperties(layer.connectionProperties, dataset_path, validate=True),
        lambda: layer.updateConnectionProperties(None, dataset_path, validate=True),
    )

    for attempt in update_attempts:
        try:
            attempt()
            return
        except Exception as exc:
            last_error = exc

    raise RuntimeError(f"Failed to update layer '{layer.name}' datasource.") from last_error


def update_datasource(
    aprx: "arcpy.mp.ArcGISProject",
    input_bidang_tanah: Optional[str] = None,
    input_hasil_ptp: Optional[str] = None,
    save_project: bool = True,
) -> None:
    """Update configured SELARAS layer datasources."""
    add_message("Starting datasource update.")

    if not input_bidang_tanah and not input_hasil_ptp:
        raise ValueError("At least one input datasource is required.")

    if input_bidang_tanah:
        bidang_path = validate_dataset(input_bidang_tanah, "Input Bidang Tanah")
        validate_single_polygon(bidang_path)
        _update_datasource_targets(aprx, BIDANG_LAYER_TARGETS, bidang_path)

    if input_hasil_ptp:
        hasil_ptp_path = validate_dataset(input_hasil_ptp, "Input Hasil PTP")
        _update_datasource_targets(aprx, PTP_LAYER_TARGETS, hasil_ptp_path)

    if save_project:
        aprx.save()
        add_message("Project saved after datasource update.")


def _update_datasource_targets(
    aprx: "arcpy.mp.ArcGISProject",
    targets: dict,
    dataset_path: str,
) -> None:
    for map_name, layer_name in targets.items():
        map_obj = find_map(aprx=aprx, map_name=map_name)
        if map_obj is None:
            raise ValueError(f"Map not found: {map_name}")

        layer = find_layer(map_obj, layer_name)
        if layer is None:
            raise ValueError(f"Layer '{layer_name}' not found in map '{map_name}'.")

        if not getattr(layer, "supports", lambda _name: False)("DATASOURCE"):
            raise ValueError(f"Layer '{layer_name}' in map '{map_name}' does not support datasource updates.")

        _update_layer_datasource(layer, dataset_path)
        add_message(f"Updated datasource: {map_name} / {layer_name}")


# ==========================================
# EXTENT AND SCALE
# ==========================================

def get_feature_extent(dataset_path: str, target_spatial_reference=None) -> "arcpy.Extent":
    """Return the extent for all geometries in a feature class or layer."""
    validate_single_polygon(dataset_path)
    source_sr = arcpy.Describe(dataset_path).spatialReference

    extent = None
    fields = ["SHAPE@"]
    with arcpy.da.SearchCursor(dataset_path, fields) as cursor:
        for (geometry,) in cursor:
            if geometry is None:
                continue
            if target_spatial_reference and source_sr.name != target_spatial_reference.name:
                geometry = geometry.projectAs(target_spatial_reference)
            extent = geometry.extent if extent is None else extent.union(geometry.extent)

    if extent is None:
        raise ValueError("Input Bidang Tanah does not contain a valid geometry.")

    return extent


def _meters_per_unit(spatial_reference) -> float:
    meters_per_unit = getattr(spatial_reference, "metersPerUnit", None)
    if meters_per_unit:
        return float(meters_per_unit)
    return 1.0


def calculate_scale(
    extent: "arcpy.Extent",
    map_frame,
    allowed_scales: Sequence[int] = ALLOWED_SCALES,
    padding_factor: float = 1.10,
) -> int:
    """Calculate the smallest allowed scale that fits the extent in a map frame."""
    if not allowed_scales:
        raise ValueError("Allowed scales cannot be empty.")

    frame_width_m = float(map_frame.elementWidth) * 0.0254
    frame_height_m = float(map_frame.elementHeight) * 0.0254
    if frame_width_m <= 0 or frame_height_m <= 0:
        raise ValueError(f"Map frame '{map_frame.name}' has invalid dimensions.")

    map_sr = map_frame.map.spatialReference
    meters_per_unit = _meters_per_unit(map_sr)
    extent_width_m = max(float(extent.width), 1.0) * meters_per_unit * padding_factor
    extent_height_m = max(float(extent.height), 1.0) * meters_per_unit * padding_factor

    required_scale = max(extent_width_m / frame_width_m, extent_height_m / frame_height_m)
    ordered_scales = sorted(int(scale) for scale in allowed_scales)

    for scale in ordered_scales:
        if scale >= required_scale:
            return scale

    add_warning(
        "Calculated scale exceeds maximum allowed scale. "
        f"Using {ordered_scales[-1]} for frame '{map_frame.name}'."
    )
    return ordered_scales[-1]


# ==========================================
# AUTO ZOOM LAYOUT
# ==========================================

def zoom_layout(
    layout,
    input_bidang_tanah: str,
    allowed_scales: Sequence[int] = ALLOWED_SCALES,
    skipped_frame_name: str = SKIPPED_MAP_FRAME_NAME,
) -> None:
    """Zoom every map frame in one layout except the configured skipped frame."""
    map_frames = layout.listElements("MAPFRAME_ELEMENT")
    if not map_frames:
        add_warning(f"Layout '{layout.name}' has no map frames.")
        return

    for map_frame in map_frames:
        if map_frame.name == skipped_frame_name:
            add_message(f"Skipped map frame: {layout.name} / {map_frame.name}")
            continue

        extent = get_feature_extent(input_bidang_tanah, map_frame.map.spatialReference)
        map_frame.camera.setExtent(extent)
        map_frame.camera.scale = calculate_scale(extent, map_frame, allowed_scales)
        add_message(f"Zoomed layout '{layout.name}', frame '{map_frame.name}' to 1:{int(map_frame.camera.scale)}")


def zoom_layouts(
    aprx: "arcpy.mp.ArcGISProject",
    input_bidang_tanah: str,
    layout_names: Sequence[str] = LAYOUT_NAMES,
    save_project: bool = True,
) -> None:
    """Zoom configured layouts based on the bidang polygon extent."""
    bidang_path = validate_dataset(input_bidang_tanah, "Input Bidang Tanah")
    validate_single_polygon(bidang_path)

    for layout in get_layouts_by_name(aprx, layout_names):
        zoom_layout(layout, bidang_path)

    if save_project:
        aprx.save()
        add_message("Project saved after layout zoom.")


# ==========================================
# EXPORT PDF
# ==========================================

def _next_versioned_path(folder: str, base_name: str, extension: str = ".pdf") -> str:
    candidate = os.path.join(folder, base_name + extension)
    if not os.path.exists(candidate):
        return candidate

    version = 2
    while True:
        candidate = os.path.join(folder, f"{base_name}_v{version}{extension}")
        if not os.path.exists(candidate):
            return candidate
        version += 1


def export_layouts(
    aprx: "arcpy.mp.ArcGISProject",
    output_folder: Optional[str] = None,
    layout_names: Sequence[str] = LAYOUT_NAMES,
    resolution: int = 300,
) -> List[str]:
    """Export layouts to individual numbered PDF files."""
    output_folder = output_folder or get_project_folder(aprx)
    os.makedirs(output_folder, exist_ok=True)

    exported_paths = []
    for layout in get_layouts_by_name(aprx, layout_names):
        pdf_path = os.path.join(output_folder, f"{layout.name}.pdf")
        if os.path.exists(pdf_path):
            os.remove(pdf_path)

        layout.exportToPDF(pdf_path, resolution=resolution)
        exported_paths.append(pdf_path)
        add_message(f"Exported layout '{layout.name}' to {pdf_path}")

    return exported_paths


# ==========================================
# MERGE PDF
# ==========================================

def merge_pdf(
    aprx: "arcpy.mp.ArcGISProject",
    input_pdfs: Optional[Iterable[str]] = None,
    output_folder: Optional[str] = None,
    output_pdf: Optional[str] = None,
) -> str:
    """Merge PDF files into a project-named PDF with versioning."""
    output_folder = output_folder or get_project_folder(aprx)
    os.makedirs(output_folder, exist_ok=True)

    if input_pdfs is None:
        input_pdfs = [os.path.join(output_folder, f"{layout_name}.pdf") for layout_name in LAYOUT_NAMES]

    input_pdf_list = [str(path) for path in input_pdfs]
    missing = [path for path in input_pdf_list if not os.path.exists(path)]
    if missing:
        raise ValueError("Missing PDF file(s): " + ", ".join(missing))

    if output_pdf is None:
        output_pdf = _next_versioned_path(output_folder, get_project_name(aprx))
    elif os.path.exists(output_pdf):
        base_name, extension = os.path.splitext(os.path.basename(output_pdf))
        output_pdf = _next_versioned_path(os.path.dirname(output_pdf), base_name, extension)

    pdf_document = arcpy.mp.PDFDocumentCreate(output_pdf)
    try:
        for pdf_path in input_pdf_list:
            pdf_document.appendPages(pdf_path)
            add_message(f"Added PDF: {pdf_path}")
        pdf_document.saveAndClose()
    finally:
        del pdf_document

    add_message(f"Merged PDF created: {output_pdf}")
    return output_pdf


# ==========================================
# FULL AUTO
# ==========================================

def run_full_auto(
    aprx: "arcpy.mp.ArcGISProject",
    input_bidang_tanah: str,
    input_hasil_ptp: Optional[str] = None,
) -> str:
    """Run datasource update, layout zoom, export, and merge in sequence."""
    update_datasource(aprx, input_bidang_tanah, input_hasil_ptp, save_project=False)
    zoom_layouts(aprx, input_bidang_tanah, save_project=False)
    exported_paths = export_layouts(aprx)
    output_pdf = merge_pdf(aprx, exported_paths)
    aprx.save()
    return output_pdf
