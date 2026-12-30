# Example data

| Folder | Content |
|---|---|
| `valid/` | One row (or file header) per file, as YAML. |
| `invalid/` | The same with one problem each. |
| `files/valid/` | Excerpts of the released files, in the released format. |
| `files/invalid/` | The excerpts with one problem in the structure of the file. |

YAML files are named `<class>-<name>.yaml` in `valid/` and `<class>-<column>-<problem>.yaml` in `invalid/`. The tests check that the only problem is in that column.

## Sources

| Files | Release |
|---|---|
| HPOA | [HPO v2026-12-09](https://github.com/obophenotype/human-phenotype-ontology/releases/tag/v2026-12-09) |
| MAxOA treatment | [MAxO v2026-12-30](https://github.com/monarch-initiative/MAxO/releases/tag/v2026-12-30), the same file as in maxo-annotations v1.0.0 |
| MAxOA diagnostic | `data/poet/maxo_diagnostic_annotations.tsv` in [maxo-annotations at 42edd96](https://github.com/monarch-initiative/maxo-annotations/tree/42edd966faac5229ce7c35fc3848f2e6b3d45bda); it is not in a release |

The valid examples are released rows. The one exception is `TreatmentAnnotation-no-response-edited`: every released row with this relation has a date like `7/16/24`, so its date was rewritten.

These invalid examples are also released rows, the others are released rows edited to have the problem:

- `PhenotypeAnnotation-reference-pmid-with-letter`
- `PhenotypeAnnotation-reference-omim-five-digits`
- `PhenotypeAnnotation-reference-omim-eight-digits`
- `TreatmentAnnotation-source_id-omim`
- `TreatmentAnnotation-hpo_id-mondo`
- `TreatmentAnnotation-relation-unknown`
- `TreatmentAnnotation-author-email`
- `TreatmentAnnotation-created-us-date`
- `TreatmentAnnotation-disease_id-omim`
- `DiagnosticAnnotation-creator_id-no-orcid-prefix`
