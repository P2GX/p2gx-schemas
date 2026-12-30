"""Test the example rows and files against the schemas."""

from importlib import import_module
from pathlib import Path

import pytest
from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin
from linkml_runtime import SchemaView
from linkml_runtime.loaders import yaml_loader
from linkml_runtime.utils.formatutils import remove_empty_items

from p2gx_schemas.validate import FILE_TYPES, _problem, validate_file

DATA_DIR = Path(__file__).parent / "data"
SCHEMA_OF_CLASS = {
    name: file_type.schema_path
    for group in FILE_TYPES.values()
    for file_type in group.values()
    for name in (file_type.row_class, file_type.header_class)
    if name
}

VALID_FILES = {
    "phenotype.hpoa": ("hpoa", "phenotype"),
    "genes_to_phenotype.txt": ("hpoa", "genes-to-phenotype"),
    "phenotype_to_genes.txt": ("hpoa", "phenotype-to-genes"),
    "genes_to_disease.txt": ("hpoa", "genes-to-disease"),
    "maxo-annotations.tsv": ("maxoa", "treatment"),
    "maxo_diagnostic_annotations.tsv": ("maxoa", "diagnostic"),
}

# File name: group, type, column and start of the message of the only problem.
INVALID_FILES = {
    "phenotype.missing-version-line.hpoa": ("hpoa", "phenotype", "version", "missing value"),
    "phenotype.old-column-names.hpoa": ("hpoa", "phenotype", "", "expected columns database_id"),
    "genes_to_phenotype.missing-column.txt": ("hpoa", "genes-to-phenotype", "", "expected columns ncbi_gene_id"),
    "phenotype_to_genes.swapped-columns.txt": ("hpoa", "phenotype-to-genes", "", "expected columns hpo_id"),
    "genes_to_disease.truncated-row.txt": ("hpoa", "genes-to-disease", "", "expected 5 cells, found 3"),
    "maxo-annotations.extra-cell.tsv": ("maxoa", "treatment", "", "expected 15 cells, found 16"),
    "maxo_diagnostic_annotations.empty-label.tsv": ("maxoa", "diagnostic", "hpo_label", "missing value"),
}


def _problems(path: Path) -> list:
    class_name = path.stem.split("-")[0]
    validator = Validator(str(SCHEMA_OF_CLASS[class_name]), [JsonschemaValidationPlugin(closed=True)])
    instance = yaml_loader.load_as_dict(str(path))
    return [_problem(0, result) for result in validator.iter_results(instance, class_name)]


@pytest.mark.parametrize("path", sorted((DATA_DIR / "valid").glob("*.yaml")), ids=lambda p: p.stem)
def test_valid_row(path):
    """Valid example rows have no problems."""
    assert _problems(path) == []


@pytest.mark.parametrize("path", sorted((DATA_DIR / "invalid").glob("*.yaml")), ids=lambda p: p.stem)
def test_invalid_row(path):
    """Invalid example rows have one problem, in the column given in the file name."""
    assert [problem.column for problem in _problems(path)] == [path.stem.split("-")[1]]


@pytest.mark.parametrize("class_name", SCHEMA_OF_CLASS)
def test_class_has_examples(class_name):
    """Every class has valid and invalid examples."""
    assert list((DATA_DIR / "valid").glob(f"{class_name}-*.yaml"))
    assert list((DATA_DIR / "invalid").glob(f"{class_name}-*.yaml"))


@pytest.mark.parametrize("module", ["p2gx_schemas", "p2gx_schemas_pydantic"])
def test_generated_models(module):
    """The generated Python models can be imported and have all classes."""
    model = import_module(f"p2gx_schemas.datamodel.{module}")
    assert [name for name in SCHEMA_OF_CLASS if not hasattr(model, name)] == []


def test_file_lists_are_complete():
    """Every example file is tested."""
    assert {p.name for p in (DATA_DIR / "files" / "valid").iterdir()} == set(VALID_FILES)
    assert {p.name for p in (DATA_DIR / "files" / "invalid").iterdir()} == set(INVALID_FILES)


@pytest.mark.parametrize("name", VALID_FILES)
def test_valid_file(name):
    """Excerpts of the released files have no problems, and their type is detected."""
    group, type_name = VALID_FILES[name]
    result = validate_file(group, DATA_DIR / "files" / "valid" / name)
    assert (result.type_name, result.problems) == (type_name, [])
    assert result.rows > 1


@pytest.mark.parametrize("name", INVALID_FILES)
def test_invalid_file(name):
    """Broken files have the expected problem, and their type is still detected."""
    group, type_name, column, message = INVALID_FILES[name]
    result = validate_file(group, DATA_DIR / "files" / "invalid" / name)
    assert result.type_name == type_name
    assert [problem.column for problem in result.problems] == [column]
    assert result.problems[0].message.startswith(message)


ROW_CLASSES = {
    file_type.row_class: (group, name) for group, types in FILE_TYPES.items() for name, file_type in types.items()
}
KINDS = {"disease", "phenotype", "gene", "action", "detail", "provenance"}


def _class(name: str):
    return SchemaView(str(SCHEMA_OF_CLASS[name])).get_class(name)


@pytest.mark.parametrize("name", SCHEMA_OF_CLASS)
def test_columns_are_documented(name):
    """Every column has a description, a kind, and examples that follow the schema."""
    element = _class(name)
    validator = Validator(str(SCHEMA_OF_CLASS[name]), [JsonschemaValidationPlugin(closed=True)])
    for column, slot in element.attributes.items():
        assert slot.description, column
        assert slot.annotations["about"].value in KINDS, column
        # The column "other" is empty in all released rows.
        assert slot.examples or column == "other", column
        for example in slot.examples:
            value = example.value.split(";") if slot.multivalued else example.value
            results = validator.iter_results({column: value}, name)
            assert [p.message for p in (_problem(0, r) for r in results) if p.column == column] == []


@pytest.mark.parametrize("name", ROW_CLASSES)
def test_file_pages(name):
    """The documentation names the right file and command, and shows a row of a released file."""
    group, type_name = ROW_CLASSES[name]
    element = _class(name)
    notes = {key: annotation.value for key, annotation in element.annotations.items()}
    assert (notes["command"], notes["file_type"]) == (group, type_name)
    assert notes.get("header_class") == FILE_TYPES[group][type_name].header_class
    assert VALID_FILES[notes["file_name"]] == (group, type_name)

    row = remove_empty_items(element.examples[0].object)
    cells = [row.get(column, "") for column in element.attributes]
    line = "\t".join(";".join(cell) if isinstance(cell, list) else cell for cell in cells)
    assert line in (DATA_DIR / "files" / "valid" / notes["file_name"]).read_text(encoding="utf-8").split("\n")
