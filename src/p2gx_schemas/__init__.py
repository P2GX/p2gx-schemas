"""p2gx-schemas.

LinkML schemas and a validator for the HPOA and MAxOA annotation files
"""

try:
    from p2gx_schemas._version import __version__, __version_tuple__
except ImportError:  # pragma: no cover
    __version__ = "0.0.0"
    __version_tuple__ = (0, 0, 0)
