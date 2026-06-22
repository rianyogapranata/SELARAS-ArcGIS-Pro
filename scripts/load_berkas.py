"""ArcGIS Script Tool entrypoint: Load Berkas."""

import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from selaras.core import add_error, add_message, get_current_project, update_datasource


def main() -> None:
    import arcpy

    input_bidang_tanah = arcpy.GetParameterAsText(0)
    input_hasil_ptp = arcpy.GetParameterAsText(1)

    try:
        aprx = get_current_project()
        update_datasource(aprx, input_bidang_tanah, input_hasil_ptp)
        add_message("Load Berkas completed.")
    except Exception as exc:
        add_error(str(exc))
        raise


if __name__ == "__main__":
    main()
