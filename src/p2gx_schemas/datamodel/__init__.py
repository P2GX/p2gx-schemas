"""Data model package for p2gx-schemas."""

from pathlib import Path
from .p2gx_schemas import *  # noqa: F403

THIS_PATH = Path(__file__).parent

SCHEMA_DIRECTORY = THIS_PATH.parent / "schema"
MAIN_SCHEMA_PATH = SCHEMA_DIRECTORY / "p2gx_schemas.yaml"
