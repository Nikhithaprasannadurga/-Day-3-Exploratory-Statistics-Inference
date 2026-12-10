"""
Day 3: Exploratory Statistics Inference
Run: python main.py

Creates a synthetic dataset, scatter plot, boxplot, skewness summary,
and one-way ANOVA verification.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

OUTPUT = Path("output")
OUTPUT.mkdir(exist_ok=True)
rng = np.random.default_rng(42)

# Create sample data for three groups
n = 60
study_hours = np.linspace(1, 10, n) + rng.normal(0, 0.5, n)
exam_score = 45 + 5.2 * study_hours + rng.normal(0, 7, n)
exam_score = np.clip(exam_score, 0, 100)

group_a = rng.normal(65, 8, n)
group_b = rng.normal(70, 9, n)
group_c = rng.normal(78, 10, n)

# Add a small positive tail to demonstrate skewness in one group
group_c = np.concatenate([group_c, [112, 118]])
group_c = np.clip(group_c, 0, None)

df = pd.DataFrame({
    "study_hours": study_hours,
    "exam_score": exam_score
})
df.to_csv(OUTPUT / "study_performance.csv", index=False)

groups = pd.DataFrame({
    "Group_A": pd.Series(group_a),
    "Group_B": pd.Series(group_b),
    "Group_C": pd.Series(group_c)
})
groups.to_csv(OUTPUT / "group_scores.csv", index=False)

# 1. Scatter plot: study hours vs exam score
plt.figure(figsize=(8, 5))
plt.scatter(df["study_hours"], df["exam_score"], alpha=0.75)
m, b = np.polyfit(df["study_hours"], df["exam_score"], 1)
x_line = np.linspace(df["study_hours"].min(), df["study_hours"].max(), 100)
plt.plot(x_line, m * x_line + b)
plt.title("Study Hours vs Exam Score")
plt.xlabel("Study Hours")
plt.ylabel("Exam Score")
plt.grid(True, alpha=0.25)
plt.tight_layout()
plt.savefig(OUTPUT / "scatter_trend.png", dpi=150)
plt.close()

# 2. Boxplot: compare distributions and identify possible skew/outliers
plt.figure(figsize=(8, 5))
plt.boxplot([group_a, group_b, group_c],
            labels=["Group A", "Group B", "Group C"],
            showmeans=True)
plt.title("Boxplot of Scores by Group")
plt.ylabel("Score")
plt.grid(axis="y", alpha=0.25)
plt.tight_layout()
plt.savefig(OUTPUT / "group_boxplot.png", dpi=150)
plt.close()

# 3. Descriptive statistics and skewness
summary_rows = []
for name, values in [("Group A", group_a), ("Group B", group_b), ("Group C", group_c)]:
    summary_rows.append({
        "Group": name,
        "Count": len(values),
        "Mean": np.mean(values),
        "Median": np.median(values),
        "Std_Dev": np.std(values, ddof=1),
        "Skewness": stats.skew(values, bias=False)
    })
summary = pd.DataFrame(summary_rows)
summary.to_csv(OUTPUT / "descriptive_statistics.csv", index=False)

# 4. One-way ANOVA: H0: all three group means are equal
f_stat, p_value = stats.f_oneway(group_a, group_b, group_c)
alpha = 0.05
decision = "Reject H0: evidence of a difference between at least two group means." if p_value < alpha else "Fail to reject H0: insufficient evidence of a difference between group means."

with open(OUTPUT / "anova_results.txt", "w", encoding="utf-8") as f:
    f.write("ONE-WAY ANOVA RESULTS\n")
    f.write("=====================\n")
    f.write(f"F-statistic: {f_stat:.4f}\n")
    f.write(f"p-value: {p_value:.6g}\n")
    f.write(f"Significance level (alpha): {alpha}\n")
    f.write(f"Decision: {decision}\n")
    f.write("\nH0: The population means of Group A, Group B, and Group C are equal.\n")
    f.write("H1: At least one group population mean is different.\n")

print("\\nDESCRIPTIVE STATISTICS")
print(summary.round(3).to_string(index=False))
print("\\nONE-WAY ANOVA")
print(f"F-statistic: {f_stat:.4f}")
print(f"p-value: {p_value:.6g}")
print(f"Decision: {decision}")
print("\\nCharts and result files saved in the 'output' folder.")
