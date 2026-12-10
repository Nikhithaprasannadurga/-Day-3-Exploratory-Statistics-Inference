# Day 3 – Exploratory Statistics Inference

## What this project does
- Creates reproducible synthetic study-performance and group-score datasets.
- Plots a scatter trend for study hours vs exam score.
- Creates a boxplot to compare distributions and inspect skewness/outliers.
- Calculates count, mean, median, sample standard deviation, and skewness.
- Runs a one-way ANOVA across three groups and reports the F-statistic, p-value, and decision.

## Requirements
Python 3.9+ and these packages:
`numpy`, `pandas`, `matplotlib`, `scipy`

Install:
`python -m pip install numpy pandas matplotlib scipy`

## Run on Windows
1. Extract the ZIP.
2. Open the extracted folder in VS Code.
3. Choose Terminal > New Terminal.
4. Run: `python --version`
5. Install packages: `python -m pip install numpy pandas matplotlib scipy`
6. Run: `python main.py` (or `py main.py`)

The program creates an `output` folder with CSV files, PNG charts, and ANOVA results.

## Interpretation
ANOVA tests the null hypothesis that all three group population means are equal. If p-value < 0.05, reject H0. This indicates at least one mean differs; it does not identify which pair differs. A post-hoc test would be needed for pairwise comparisons.

The data is synthetic for learning and demonstration. Results can vary only if the random seed or code is changed.
