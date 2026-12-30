"""Command line interface: `p2gx-schemas <group> validate|list|schema`."""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

import click
from linkml.generators.jsonschemagen import JsonSchemaGenerator

from p2gx_schemas import __version__
from p2gx_schemas.validate import FILE_TYPES, UnknownFileTypeError, columns, validate_file


@click.group()
@click.version_option(__version__, prog_name="p2gx-schemas")
def main() -> None:
    """Validate HPOA and MAxOA annotation files against their LinkML schemas."""


def _add_group(group: str, title: str) -> None:
    file_types = FILE_TYPES[group]
    type_choice = click.Choice(list(file_types))

    @main.group(group, help=f"Work with {title} files.")
    def commands() -> None:
        pass

    @commands.command("validate")
    @click.argument("files", nargs=-1, required=True, type=click.Path(exists=True, dir_okay=False, path_type=Path))
    @click.option("-t", "--type", "type_name", type=type_choice, help="File type. Default: detect from the columns.")
    @click.option("-n", "--max-problems", default=20, show_default=True, help="Problems to print per file, 0 for all.")
    @click.option(
        "-r", "--report", type=click.Path(dir_okay=False, path_type=Path), help="Write all problems to a TSV."
    )
    def validate(files: tuple[Path, ...], type_name: str | None, max_problems: int, report: Path | None) -> None:
        """Validate FILES. Exits with 1 if there are problems."""
        try:
            results = [validate_file(group, path, type_name) for path in files]
        except (UnknownFileTypeError, UnicodeDecodeError) as error:
            raise click.UsageError(str(error)) from error
        for result in results:
            shown = result.problems[: max_problems or None]
            for problem in shown:
                column = f"{problem.column}: " if problem.column else ""
                click.echo(f"{result.path}:{problem.line}: {column}{problem.message}")
            if len(shown) < len(result.problems):
                click.echo(f"... and {len(result.problems) - len(shown)} more")
                for column, count in Counter(p.column or "(row)" for p in result.problems).most_common():
                    click.echo(f"    {column}: {count}")
            click.echo(f"{result.path}: {result.type_name}, {result.rows} rows, {len(result.problems)} problems")
        if report:
            with report.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
                writer.writerow(["file", "line", "column", "message"])
                writer.writerows([r.path, p.line, p.column, p.message] for r in results for p in r.problems)
        if any(result.problems for result in results):
            raise SystemExit(1)

    @commands.command("list")
    def list_types() -> None:
        """List the file types and their columns."""
        for name, file_type in file_types.items():
            click.echo(f"{name}\t{', '.join(columns(file_type))}")

    @commands.command("schema")
    @click.argument("type_name", metavar="TYPE", type=type_choice)
    @click.option("-f", "--format", "output_format", type=click.Choice(["linkml", "json-schema"]), default="linkml")
    def schema(type_name: str, output_format: str) -> None:
        """Print the schema of a file type (for JSON Schema, of one row)."""
        file_type = file_types[type_name]
        if output_format == "linkml":
            click.echo(file_type.schema_path.read_text(encoding="utf-8"), nl=False)
        else:
            generator = JsonSchemaGenerator(str(file_type.schema_path), top_class=file_type.row_class, not_closed=False)
            click.echo(generator.serialize())


_add_group("hpoa", "HPO annotation")
_add_group("maxoa", "MAxO annotation")
