"""Validate released annotation files against the bundled LinkML schemas."""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass, field
from functools import lru_cache
from importlib.resources import files
from pathlib import Path

from linkml.validator import Validator
from linkml.validator.loaders import Loader
from linkml.validator.plugins import JsonschemaValidationPlugin
from linkml_runtime import SchemaView

SCHEMA_DIR = Path(str(files("p2gx_schemas"))) / "schema"


@dataclass(frozen=True)
class FileType:
    """A file type: its schema, and the classes for its rows and `#key: value` lines."""

    schema: str
    row_class: str
    header_class: str | None = None

    @property
    def schema_path(self) -> Path:
        """Path of the bundled LinkML schema."""
        return SCHEMA_DIR / f"{self.schema}.yaml"


#: File types per annotation group. To add one, add its schema file, list it here,
#: and import it in schema/p2gx_schemas.yaml.
FILE_TYPES: dict[str, dict[str, FileType]] = {
    "hpoa": {
        "phenotype": FileType("hpoa_phenotype", "PhenotypeAnnotation", "PhenotypeFileHeader"),
        "genes-to-phenotype": FileType("hpoa_genes_to_phenotype", "GeneToPhenotypeAssociation"),
        "phenotype-to-genes": FileType("hpoa_phenotype_to_genes", "PhenotypeToGeneAssociation"),
        "genes-to-disease": FileType("hpoa_genes_to_disease", "GeneToDiseaseAssociation"),
    },
    "maxoa": {
        "treatment": FileType("maxoa_treatment", "TreatmentAnnotation"),
        "diagnostic": FileType("maxoa_diagnostic", "DiagnosticAnnotation", "DiagnosticFileHeader"),
    },
}


@dataclass(frozen=True)
class Problem:
    """One violation. `column` is empty if the problem is not about a single column."""

    line: int
    column: str
    message: str


@dataclass
class Result:
    """Outcome for one file."""

    path: Path
    type_name: str
    rows: int = 0
    problems: list[Problem] = field(default_factory=list)


class UnknownFileTypeError(ValueError):
    """The column names match none of the file types."""


@lru_cache
def _view(file_type: FileType) -> SchemaView:
    return SchemaView(str(file_type.schema_path))


def columns(file_type: FileType) -> list[str]:
    """Return the column names in file order."""
    return list(_view(file_type).get_class(file_type.row_class).attributes)


def _multivalued(file_type: FileType) -> dict[str, str]:
    """Return the delimiter for each multivalued column."""
    view = _view(file_type)
    annotations = view.schema.annotations
    delimiter = annotations["list_delimiter"].value if "list_delimiter" in annotations else "|"
    attributes = view.get_class(file_type.row_class).attributes
    return {name: delimiter for name, slot in attributes.items() if slot.multivalued}


def _read_top(path: Path) -> tuple[dict[str, str], list[str], int]:
    """Return the `#key: value` lines, the column names, and the line number of the latter."""
    metadata: dict[str, str] = {}
    with path.open(encoding="utf-8", newline="\n") as handle:
        for number, line in enumerate(handle, start=1):
            line = line.rstrip("\n")
            if not line.startswith("#"):
                return metadata, line.split("\t"), number
            key, _, value = line[1:].partition(":")
            metadata[key.strip().replace("-", "_")] = value.strip()
    return metadata, [], 0


def detect_type(group: str, path: Path) -> str:
    """Return the file type in `group` whose columns are closest to those of the file."""
    _, found, _ = _read_top(path)
    shared, in_place = {}, {}
    for name, file_type in FILE_TYPES[group].items():
        expected = columns(file_type)
        shared[name] = len(set(found) & set(expected)) / len(expected)
        in_place[name] = sum(a == b for a, b in zip(found, expected))
    # Without its frequency column, genes_to_phenotype.txt has the same column names
    # as phenotype_to_genes.txt, so the position of the columns counts first.
    best = max(shared, key=lambda name: (in_place[name], shared[name]))
    if shared[best] < 0.5:
        best = max(shared, key=lambda name: shared[name])
    if shared[best] < 0.5:
        raise UnknownFileTypeError(f"{path}: the columns match no {group} file type")
    return best


class _RowLoader(Loader):
    """Yield one dict per row. Empty cells are left out, multivalued cells are split.

    LinkML's own TSV loader is not used because it treats double quotes as quoting,
    does not skip `#` lines, and does not report rows with a wrong number of cells.
    """

    def __init__(self, path: Path, names: list[str], start: int, delimiters: dict[str, str], result: Result) -> None:
        super().__init__(path)
        self.names, self.start, self.delimiters, self.result = names, start, delimiters, result
        self.line = start

    def iter_instances(self) -> Iterator[dict]:
        with Path(self.source).open(encoding="utf-8", newline="\n") as handle:
            for self.line, line in enumerate(handle, start=1):
                if self.line <= self.start:
                    continue
                self.result.rows += 1
                cells = line.rstrip("\n").split("\t")
                if len(cells) != len(self.names):
                    message = f"expected {len(self.names)} cells, found {len(cells)}"
                    self.result.problems.append(Problem(self.line, "", message))
                    continue
                yield {
                    name: cell.split(self.delimiters[name]) if name in self.delimiters else cell
                    for name, cell in zip(self.names, cells)
                    if cell
                }


def _problem(line: int, result) -> Problem:
    error = result.source
    column = str(error.absolute_path[0]) if error.absolute_path else ""
    if error.validator == "required":
        # The message is "'<name>' is a required property".
        column = error.message.split("'")[1]
        return Problem(line, column, "missing value")
    if error.validator == "pattern":
        return Problem(line, column, f"{error.instance!r} does not match {error.validator_value}")
    return Problem(line, column, error.message)


def validate_file(group: str, path: Path, type_name: str | None = None) -> Result:
    """Validate one file. The type is detected from the column names if not given."""
    type_name = type_name or detect_type(group, path)
    file_type = FILE_TYPES[group][type_name]
    result = Result(path, type_name)
    validator = Validator(str(file_type.schema_path), [JsonschemaValidationPlugin(closed=True)])

    metadata, found, start = _read_top(path)
    if file_type.header_class:
        for item in validator.iter_results(metadata, file_type.header_class):
            result.problems.append(_problem(1, item))

    expected = columns(file_type)
    if found != expected:
        message = f"expected columns {', '.join(expected)}; found {', '.join(found) or 'none'}"
        result.problems.append(Problem(start, "", message))
        return result

    loader = _RowLoader(path, found, start, _multivalued(file_type), result)
    # Results are produced lazily, so loader.line is the line the result is about.
    for item in validator.iter_results_from_source(loader, file_type.row_class):
        result.problems.append(_problem(loader.line, item))
    return result
