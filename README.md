# p2gx-schemas

[LinkML](https://linkml.io) schemas for the HPOA and MAxOA annotation files, and a command line validator that comes with the schemas.

| Command and type | Released file | Schema |
|---|---|---|
| `hpoa`, `phenotype` | `phenotype.hpoa` | [hpoa_phenotype.yaml](src/p2gx_schemas/schema/hpoa_phenotype.yaml) |
| `hpoa`, `genes-to-phenotype` | `genes_to_phenotype.txt` | [hpoa_genes_to_phenotype.yaml](src/p2gx_schemas/schema/hpoa_genes_to_phenotype.yaml) |
| `hpoa`, `phenotype-to-genes` | `phenotype_to_genes.txt` | [hpoa_phenotype_to_genes.yaml](src/p2gx_schemas/schema/hpoa_phenotype_to_genes.yaml) |
| `hpoa`, `genes-to-disease` | `genes_to_disease.txt` | [hpoa_genes_to_disease.yaml](src/p2gx_schemas/schema/hpoa_genes_to_disease.yaml) |
| `maxoa`, `treatment` | `maxo-annotations.tsv` | [maxoa_treatment.yaml](src/p2gx_schemas/schema/maxoa_treatment.yaml) |
| `maxoa`, `diagnostic` | `maxo_diagnostic_annotations.tsv` | [maxoa_diagnostic.yaml](src/p2gx_schemas/schema/maxoa_diagnostic.yaml) |

Identifier types used by several files are in [p2gx_core.yaml](src/p2gx_schemas/schema/p2gx_core.yaml).

## Usage

```bash
pip install p2gx-schemas

p2gx-schemas hpoa validate phenotype.hpoa genes_to_phenotype.txt
p2gx-schemas maxoa validate maxo-annotations.tsv --report problems.tsv
p2gx-schemas hpoa list
p2gx-schemas hpoa schema phenotype --format json-schema
```

`validate` detects the file type from the column names (`--type` overrides it), prints `file:line: column: problem`, and exits with 1 if there are problems.

It checks the column names and their order, the number of cells per row, required values, value formats and enums, and the `#key: value` lines at the top of a file. It does not check whether an identifier exists or is obsolete, whether a label matches its identifier, or whether rows are duplicated.

## Changing or adding a schema

1. Edit the schema of the file type, or add `src/p2gx_schemas/schema/<group>_<type>.yaml` with one class for the rows. Attributes are listed in column order.
2. For a new file type, import the schema in [p2gx_schemas.yaml](src/p2gx_schemas/schema/p2gx_schemas.yaml) and list it in `FILE_TYPES` in [validate.py](src/p2gx_schemas/validate.py) and in `nav` in [mkdocs.yml](mkdocs.yml).
3. Add valid and invalid examples, see [tests/data](tests/data/README.md).
4. Run `just gen-project`, `just test` and `just lint`.

## Documentation

The [documentation](https://p2gx.github.io/p2gx-schemas/) explains every column. It is made from the schemas with the templates in [docs/templates-linkml](docs/templates-linkml), so change a description in the schema and not on the page. `just testdoc` builds the pages and shows them on a local server.

## Releasing

Publish a GitHub release with a tag like `v0.1.0`. The [workflow](.github/workflows/pypi-publish.yaml) runs the tests, builds the package with the version from the tag, and publishes it to PyPI.

Before the first release, add a [pending trusted publisher](https://docs.pypi.org/trusted-publishers/creating-a-project-through-oidc/) on PyPI: project `p2gx-schemas`, owner `P2GX`, repository `p2gx-schemas`, workflow `pypi-publish.yaml`, environment `pypi-release`.

## Credits

This project uses the template [linkml-project-copier](https://github.com/linkml/linkml-project-copier).
