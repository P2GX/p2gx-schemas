# Check your files

`p2gx-schemas` compares a file with the schema of its type. It needs Python 3.10 or later.

```bash
pip install p2gx-schemas
p2gx-schemas hpoa validate phenotype.hpoa genes_to_phenotype.txt
p2gx-schemas maxoa validate maxo-annotations.tsv
```

The file type is detected from the column names. `--type` sets it by hand, `p2gx-schemas hpoa list` and `p2gx-schemas maxoa list` show the types.

## Read the output

Each problem is one line with the file, the line number, the column and what is wrong. The last line for a file is a summary.

```text
phenotype.hpoa:1: version: missing value
phenotype.hpoa: phenotype, 15 rows, 1 problems
```

The command exits with 0 if there are no problems, 1 if there are some, and 2 if it cannot run, for example because no file type fits. This makes it usable as a step in a GitHub Action.

It prints the first 20 problems of a file. `--max-problems 0` prints all of them, and `--report problems.tsv` writes all of them to a table.

## What is checked

- the names and the order of the columns
- the number of cells in each row
- required values
- the format of each value, and the values of columns with a fixed list
- the `#key: value` lines at the top of a file

## What is not checked

- whether an identifier exists or is obsolete
- whether a label belongs to its identifier
- whether a term is in the right branch of HPO, for example an onset term in `onset`
- whether rows are duplicated
