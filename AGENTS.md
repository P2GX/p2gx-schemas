# AGENTS.md

LinkML schemas for the released HPO and MAxO annotation files, a command line validator that bundles them, and documentation pages made from them. The annotations themselves are made and corrected in other repositories, see below.

## Related repositories

| Repository | Role | Look here for |
|---|---|---|
| [obophenotype/human-phenotype-ontology](https://github.com/obophenotype/human-phenotype-ontology) | HPO, the ontology | The [releases](https://github.com/obophenotype/human-phenotype-ontology/releases) with the four HPOA files, and the format documentation in `docs/annotations/` |
| [monarch-initiative/hpo-annotation-data](https://github.com/monarch-initiative/hpo-annotation-data) (private) | HPOA, the source | The curated file per disease, and the scheduled QC and release workflow |
| [monarch-initiative/hpoannotqc](https://github.com/monarch-initiative/hpoannotqc) | HPOA, the build | The code that writes phenotype.hpoa (`big-file`) and the three gene files (`SupplementalFilesCommand.java`) |
| [monarch-initiative/phenol](https://github.com/monarch-initiative/phenol) | HPOA, the library | The parsers for gene and disease associations that hpoannotqc uses |
| [monarch-initiative/MAxO](https://github.com/monarch-initiative/MAxO) | MAxO, the ontology | The [releases](https://github.com/monarch-initiative/MAxO/releases) with maxo-annotations.tsv |
| [monarch-initiative/maxo-annotations](https://github.com/monarch-initiative/maxo-annotations) | MAxOA, the source | The treatment and diagnostic annotations, the merge code, and the format documentation in `docs/` |
| [P2GX/maxodx-curator](https://github.com/P2GX/maxodx-curator) | MAxOA, curation | The app that writes the diagnostic annotations |
| [P2GX/maxtreat](https://github.com/P2GX/maxtreat) | MAxOA, curation | The app that writes the treatment annotations |
| [P2GX/hpo-uberon-cl-mappings](https://github.com/P2GX/hpo-uberon-cl-mappings) | HPO to Uberon and CL | Tables that have no schema here yet |

A wrong value in a file is fixed where the file is made, not by loosening a schema here.

## Layout

| Path | Content |
|---|---|
| `src/p2gx_schemas/schema/` | One schema per file type, shared types in `p2gx_core.yaml`, all of them imported by `p2gx_schemas.yaml` |
| `src/p2gx_schemas/validate.py` | The list of file types and the validation |
| `src/p2gx_schemas/cli.py` | The command `p2gx-schemas` |
| `src/p2gx_schemas/datamodel/` | Generated Python models, do not edit |
| `tests/data/` | Valid and invalid rows and files, see its README |
| `docs/templates-linkml/` | Templates of the documentation pages, see its README |
| `docs/elements/`, `docs/schema/`, `project/` | Generated and not in git |

## Commands

```bash
just install       # set up the environment
just test          # schemas, Python tests and examples
just lint          # LinkML linter
just gen-project   # regenerate the Python models after a schema change
just testdoc       # build the documentation and serve it
```

## Rules for the schemas

- Attributes are in the order of the columns in the file.
- A schema describes what a file should contain. Before you make one stricter or looser, run the validator on the released files and say in the pull request which rows change.
- Write down what a column means in its `description`, pitfalls in `comments`, and real values from a release in `examples`. The documentation shows all three. The tests check that the examples are valid.
- State facts about a file only if the format documentation, the code that writes it or a count over a release shows them. If the documentation and the released file disagree, say so.
- Add an invalid example to `tests/data/invalid/` for each new pattern, required column or value list.

## Add a file type

The steps are in the [README](README.md).
