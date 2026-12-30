"""Test the command line interface."""

import json
from pathlib import Path

import pytest
from click.testing import CliRunner
from linkml_runtime import SchemaView

from p2gx_schemas.cli import main
from p2gx_schemas.validate import FILE_TYPES, SCHEMA_DIR

FILES = Path(__file__).parent / "data" / "files"
ALL_TYPES = [(group, name) for group, types in FILE_TYPES.items() for name in types]


def run(*args):
    """Run the CLI."""
    return CliRunner().invoke(main, [str(arg) for arg in args])


def test_validate_valid():
    """Valid files exit with 0."""
    result = run("hpoa", "validate", FILES / "valid/phenotype.hpoa", FILES / "valid/genes_to_disease.txt")
    assert result.exit_code == 0, result.output
    assert result.output.count(" 0 problems") == 2


def test_validate_invalid(tmp_path):
    """Problems are printed and reported with their line, and exit with 1."""
    path, report = FILES / "invalid/genes_to_disease.truncated-row.txt", tmp_path / "report.tsv"
    result = run("hpoa", "validate", path, "--report", report)
    last_line = len(path.read_text().splitlines())
    assert result.exit_code == 1
    assert f"{path}:{last_line}: expected 5 cells, found 3" in result.output
    assert report.read_text().splitlines() == [
        "file\tline\tcolumn\tmessage",
        f"{path}\t{last_line}\t\texpected 5 cells, found 3",
    ]


def test_value_problem_has_line_and_column(tmp_path):
    """The line of a bad value counts the `#` lines and the column names."""
    lines = (FILES / "valid/phenotype.hpoa").read_text().splitlines()
    lines[6] = lines[6].replace("HP:", "HPO:", 1)
    path = tmp_path / "phenotype.hpoa"
    path.write_text("\n".join(lines) + "\n")
    result = run("hpoa", "validate", path)
    assert result.exit_code == 1
    assert f"{path}:7: hpo_id: 'HPO:" in result.output


def test_max_problems(tmp_path):
    """Problems over the limit are counted per column."""
    lines = (FILES / "valid/genes_to_disease.txt").read_text().splitlines()
    path = tmp_path / "genes_to_disease.txt"
    path.write_text("\n".join([lines[0]] + [line.replace("NCBIGene:", "") for line in lines[1:]]) + "\n")
    result = run("hpoa", "validate", "-n", 1, path)
    assert f"... and {len(lines) - 2} more" in result.output
    assert f"ncbi_gene_id: {len(lines) - 1}" in result.output


def test_unknown_columns_and_wrong_group(tmp_path):
    """Files that match no type of the group are a usage error."""
    path = tmp_path / "other.tsv"
    path.write_text("a\tb\n1\t2\n")
    assert run("hpoa", "validate", path).exit_code == 2
    assert run("hpoa", "validate", FILES / "valid/maxo-annotations.tsv").exit_code == 2


def test_type_overrides_detection():
    """A given type is used even if the columns fit another one."""
    result = run("hpoa", "validate", "-t", "phenotype-to-genes", FILES / "valid/genes_to_phenotype.txt")
    assert result.exit_code == 1
    assert "expected columns hpo_id, hpo_name" in result.output


@pytest.mark.parametrize(("group", "name"), ALL_TYPES)
def test_schema(group, name):
    """Schemas are printed as LinkML and JSON Schema."""
    file_type = FILE_TYPES[group][name]
    assert run(group, "schema", name).output == file_type.schema_path.read_text()
    json_schema = json.loads(run(group, "schema", name, "-f", "json-schema").output)
    assert json_schema["title"] == file_type.schema
    assert json_schema["additionalProperties"] is False
    assert json_schema["required"]


def test_all_schemas_are_registered():
    """Every schema file has a file type and is imported by the umbrella schema."""
    registered = {file_type.schema for types in FILE_TYPES.values() for file_type in types.values()}
    assert {path.stem for path in SCHEMA_DIR.glob("*.yaml")} == registered | {"p2gx_core", "p2gx_schemas"}
    assert set(SchemaView(str(SCHEMA_DIR / "p2gx_schemas.yaml")).schema.imports) == registered
