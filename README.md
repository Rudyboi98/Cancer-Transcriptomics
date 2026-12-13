# Matched expression changes

Does a change repeat across matched samples? Subtract each reference value from its paired tumor value on the same normalized log2 scale. Gene_A rises in all six pairs, with a median change of 1.5. Gene_C has balanced directions.

The two-sided sign test assumes independent pairs and equally likely directions under the null. Ties contribute to the median and are excluded from the test. All ties return p = 1 by convention. These are unadjusted exploratory p-values. Use an appropriate count model and multiplicity correction for genome-wide inference. Raw counts are unsuitable here.

![Median paired difference in log2 expression on synthetic data](sample/preview.svg)

## Run locally

Use Python 3.10 or newer. No packages or network access required. From this directory run

```sh
python analyze.py
python -m unittest -v
```

Compare the output in `results/` with [the example summary](sample/summary.csv). For a separate local CSV run `python analyze.py my_data.csv --out results`. Use the exact header below and one unique row per combination of the first two columns.

```csv
gene,pair,reference_log2,tumor_log2
```

The summary covers every group. The chart shows the first 20 in alphabetical order. Use short identifiers for the chart. Keep private data and derived outputs outside version control.

All bundled measurements are invented for teaching. They have no connection to a research cohort or experiment.
