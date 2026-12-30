# Documentation templates

`just gen-doc` turns the schemas into pages with these Jinja2 templates. They take the place of the [LinkML defaults](https://github.com/linkml/linkml/tree/main/packages/linkml/src/linkml/generators/docgen).

| File | Page |
|---|---|
| `index.md.jinja2` | The start page. `docs/index.md` includes it. |
| `class.md.jinja2` | One page per file type. |
| `type.md.jinja2`, `enum.md.jinja2` | Value formats and value lists. |
| `macros.jinja2` | Shared parts, mainly the block for one column. |
| `release_profile.jinja2` | Counts over a release, written by `scripts/profile_release.py`. |

The styles are in `docs/css/files.css`.

## What the pages take from the schemas

| In the schema | On the page |
|---|---|
| `title`, `description` of a class | Subtitle and introduction |
| `comments` of a class | "Before you use this file" |
| `examples` of a class, with an `object` | The released row |
| `description`, `examples`, `comments`, `see_also` of a column | The block of the column |
| `description` of a type or permissible value | The format and the table of values |

Annotations of a class: `file_name`, `command` and `file_type` (as in the command line), `download`, and `header_class` for the `#key: value` lines.

The annotation `about` of a column sets its colour and its place in the table on the start page: `disease`, `phenotype`, `gene`, `action`, `detail` or `provenance`.

## Update the counts

Download the released files and run, with the name of the release first:

```bash
uv run python scripts/profile_release.py "HPO v2026-12-09" phenotype.hpoa genes_to_phenotype.txt phenotype_to_genes.txt genes_to_disease.txt
```
