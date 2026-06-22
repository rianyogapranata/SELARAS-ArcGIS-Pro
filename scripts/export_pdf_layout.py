"""ArcGIS Script Tool entrypoint: Export PDF Layout."""

import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from selaras.core import add_error, add_message, export_layouts, get_current_project


def main() -> None:
    import arcpy

    output_folder = arcpy.GetParameterAsText(0) or None

    try:
        aprx = get_current_project()
        export_layouts(aprx, output_folder=output_folder)
        add_message("Export PDF Layout completed.")
    except Exception as exc:
        add_error(str(exc))
        raise


if __name__ == "__main__":
    main()
