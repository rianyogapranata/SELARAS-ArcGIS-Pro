"""ArcGIS Script Tool entrypoint: Merge PDF."""

import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from selaras.core import add_error, add_message, get_current_project, merge_pdf


def main() -> None:
    import arcpy

    output_folder = arcpy.GetParameterAsText(0) or None

    try:
        aprx = get_current_project()
        output_pdf = merge_pdf(aprx, output_folder=output_folder)
        add_message(f"Merge PDF completed: {output_pdf}")
    except Exception as exc:
        add_error(str(exc))
        raise


if __name__ == "__main__":
    main()
