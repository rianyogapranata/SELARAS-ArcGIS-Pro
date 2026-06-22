"""ArcGIS Script Tool entrypoint: Auto Zoom Layout."""

import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from selaras.core import add_error, add_message, get_current_project, zoom_layouts


def main() -> None:
    import arcpy

    input_bidang_tanah = arcpy.GetParameterAsText(0)

    try:
        aprx = get_current_project()
        zoom_layouts(aprx, input_bidang_tanah)
        add_message("Auto Zoom Layout completed.")
    except Exception as exc:
        add_error(str(exc))
        raise


if __name__ == "__main__":
    main()
