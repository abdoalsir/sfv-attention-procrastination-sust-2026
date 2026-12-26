"""
Project : Short-form video use, attention span and academic procrastination, SUST 2026
Script  : figures.py
Author  : Abdulrahman Sirelkhatim
Date    : December 2026
Input   : 1_data/cleaned/cleaned_data.xlsx
Output  : 5_figures/
    fig01_gender_distribution.png
    fig02_age_group_distribution.png
    fig03_academic_year_distribution.png
    fig04_gpa_distribution.png
    fig05_platforms_used.png
    fig06_primary_platform.png
    fig07_daily_viewing_duration.png
    fig08_use_behaviours.png
    fig09_feeling_after_scrolling.png
    fig10_attention_items.png
    fig11_procrastination_items.png
    fig12_score_distributions.png
    fig13_scores_by_viewing_duration.png
    fig14_attention_vs_procrastination.png
    fig15_correlation_matrix.png
    fig16_influence_by_viewing_duration.png
    fig17_limit_attempts_by_influence.png
    fig18_high_procrastination_forest_plot.png
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DATA_PATH = "1_data/cleaned/cleaned_data.xlsx"
FIGURES_DIR = Path("5_figures")

HOURS = ["< 30 min", "30 min–1 h", "1–2 h", "2–4 h", "> 4 h"]
FREQ = ["Never", "Rarely", "Sometimes", "Often", "Very often", "Always"]
LIKERT = ["Strongly disagree", "Disagree", "Neutral", "Agree", "Strongly agree"]
LIKERT_COLORS = ["#B2182B", "#EF8A62", "#D9D9D9", "#67A9CF", "#2166AC"]
NAVY = "#1B3A6B"

ATTENTION_LABELS = [
    "Difficulty focusing on a single task",
    "Attention wanders while studying",
    "Checks phone while studying",
    "Focus declines during lectures",
    "Difficulty with lengthy texts",
    "Difficulty resuming after social media",
    "Disrupted by notifications",
    "Prefers brief content",
]
PROCRASTINATION_LABELS = [
    "Starts assignments near deadline",
    "Puts off studying",
    "Social media over academic work",
    "Studies just before exams",
    "Difficulty organising study time",
    "Avoids demanding tasks",
    "Procrastination harms outcomes",
]

sns.set_theme(style="ticks")
plt.rcParams.update(
    {
        "font.family": "Times New Roman",
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


def save(fig, name):
    fig.savefig(FIGURES_DIR / name, dpi=300, bbox_inches="tight")
    plt.close(fig)


def bar(counts, title, name, total):
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.barh(counts.index.astype(str), counts.values, color=NAVY)
    ax.bar_label(bars, [f"{n} ({n / total:.1%})" for n in counts.values], padding=3)
    ax.invert_yaxis()
    ax.set_xlim(0, counts.max() * 1.25)
    ax.set(title=title, xlabel="Participants")
    save(fig, name)


def donut(counts, title, name):
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.pie(
        counts.values,
        labels=counts.index,
        autopct="%1.1f%%",
        pctdistance=0.8,
        startangle=90,
        wedgeprops={"width": 0.4, "edgecolor": "white"},
    )
    ax.set_title(title)
    save(fig, name)


def stacked(table, colors, title, name):
    fig, ax = plt.subplots(figsize=(11, 0.55 * len(table) + 2))
    table.plot.barh(stacked=True, color=colors, ax=ax, width=0.75)
    ax.invert_yaxis()
    ax.set(title=title, xlabel="Percentage of participants", ylabel="", xlim=(0, 100))
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.18), ncol=6, frameon=False)
    save(fig, name)


def diverging(data, columns, labels, title, name):
    table = pd.DataFrame(
        [data[col].value_counts(normalize=True) * 100 for col in columns],
        index=labels,
    )
    table = table.reindex(columns=range(1, 6)).fillna(0)
    left = -(table[1] + table[2] + table[3] / 2)
    fig, ax = plt.subplots(figsize=(11, 6))
    for code, label, color in zip(range(1, 6), LIKERT, LIKERT_COLORS):
        ax.barh(labels, table[code], left=left, color=color, label=label)
        left = left + table[code]
    ax.axvline(0, color="black", linewidth=0.8)
    ax.invert_yaxis()
    ax.set(title=title, xlabel="Percentage (neutral centred on zero)")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=5, frameon=False)
    save(fig, name)


def ordered(data, column, labels):
    counts = data[column].value_counts().reindex(range(1, len(labels) + 1))
    counts.index = labels
    return counts.fillna(0).astype(int)


def percent_crosstab(data, row, column, row_labels, column_labels):
    table = pd.crosstab(data[row], data[column], normalize="index") * 100
    table = table.reindex(index=row_labels, columns=column_labels)
    return table.fillna(0)


FIGURES_DIR.mkdir(exist_ok=True)
df = pd.read_excel(DATA_PATH)
n = len(df)
df["viewing"] = df["sfv_hours_n"].map(dict(enumerate(HOURS, 1)))

donut(
    df["gender"].value_counts(), "Gender distribution", "fig01_gender_distribution.png"
)
bar(
    ordered(df, "age_n", ["17–20", "21–23", "24–26", "Over 28"]),
    "Age group (band limits differed between form languages)",
    "fig02_age_group_distribution.png",
    n,
)
bar(
    ordered(df, "year_n", ["First", "Second", "Third", "Fourth", "Fifth"]),
    "Academic year",
    "fig03_academic_year_distribution.png",
    n,
)

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["gpa"].dropna(), bins=20, color=NAVY, edgecolor="white")
ax.set(
    title=f"GPA distribution (n = {df['gpa'].count()})",
    xlabel="GPA",
    ylabel="Participants",
)
save(fig, "fig04_gpa_distribution.png")

platforms = {
    "Instagram Reels": "plat_instagram",
    "YouTube Shorts": "plat_youtube",
    "Facebook Reels": "plat_facebook",
    "TikTok": "plat_tiktok",
    "Snapchat Spotlight": "plat_snapchat",
}
bar(
    pd.Series({label: df[col].sum() for label, col in platforms.items()}),
    "Platforms used (multiple response)",
    "fig05_platforms_used.png",
    n,
)
primary = df["primary_platform"].value_counts()
bar(
    primary,
    f"Primary platform (n = {primary.sum()})",
    "fig06_primary_platform.png",
    primary.sum(),
)
bar(
    ordered(df, "sfv_hours_n", HOURS),
    "Daily short-form video viewing",
    "fig07_daily_viewing_duration.png",
    n,
)

behaviours = {
    "Use while studying": "sfv_freq_n",
    "Unable to stop scrolling": "unable_stop_n",
    "Watches before sleeping": "sleep_n",
    "Delayed studying": "delay_n",
}
behaviour_table = pd.DataFrame(
    [df[col].value_counts(normalize=True) * 100 for col in behaviours.values()],
    index=behaviours.keys(),
)
behaviour_table = behaviour_table.reindex(columns=range(1, 7)).fillna(0)
behaviour_table.columns = FREQ
stacked(
    behaviour_table,
    sns.color_palette("Blues", 6),
    "Short-form video use behaviours",
    "fig08_use_behaviours.png",
)
bar(
    df["feeling_after_scrolling"].value_counts(),
    "Feeling after extended scrolling",
    "fig09_feeling_after_scrolling.png",
    n,
)

diverging(
    df,
    [f"att{i}_n" for i in range(1, 9)],
    ATTENTION_LABELS,
    "Attention impairment items",
    "fig10_attention_items.png",
)
diverging(
    df,
    [f"proc{i}_n" for i in range(1, 8)],
    PROCRASTINATION_LABELS,
    "Academic procrastination items",
    "fig11_procrastination_items.png",
)

scores = {
    "attention_score": "Attention impairment",
    "procrastination_score": "Academic procrastination",
    "sfv_addiction_score": "Problematic use",
}
fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
for ax, (col, label) in zip(axes, scores.items()):
    sns.histplot(df[col], discrete=True, color=NAVY, ax=ax)
    ax.set(title=label, xlabel="Score", ylabel="Participants")
save(fig, "fig12_score_distributions.png")

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
for ax, (col, label) in zip(axes, list(scores.items())[:2]):
    sns.boxplot(data=df, x="viewing", y=col, order=HOURS, color="#9ECAE1", ax=ax)
    ax.set(title=label, xlabel="Daily viewing", ylabel="Score")
save(fig, "fig13_scores_by_viewing_duration.png")

fig, ax = plt.subplots(figsize=(7, 6))
sns.scatterplot(
    data=df, x="attention_score", y="procrastination_score", color=NAVY, alpha=0.6
)
ax.set(
    title="Attention impairment and academic procrastination",
    xlabel="Attention impairment score",
    ylabel="Procrastination score",
)
save(fig, "fig14_attention_vs_procrastination.png")

matrix_columns = {
    "sfv_hours_n": "Hours per day",
    "sfv_freq_n": "Use while studying",
    "unable_stop_n": "Unable to stop",
    "sleep_n": "Before sleep",
    "delay_n": "Delayed studying",
    "sfv_addiction_score": "Problematic use",
    "attention_score": "Attention",
    "procrastination_score": "Procrastination",
    "gpa": "GPA",
}
matrix = df[list(matrix_columns)].rename(columns=matrix_columns).corr("spearman")
fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(matrix, annot=True, fmt=".2f", cmap="RdBu_r", vmin=-1, vmax=1, ax=ax)
ax.set_title("Spearman correlation matrix")
save(fig, "fig15_correlation_matrix.png")

influence = ["Yes negatively", "Unsure", "No effect", "Yes positively"]
stacked(
    percent_crosstab(df, "viewing", "sfv_influence_academic_perf", HOURS, influence),
    ["#B2182B", "#F4A582", "#BDBDBD", "#2166AC"],
    "Perceived academic influence by daily viewing",
    "fig16_influence_by_viewing_duration.png",
)
limits = ["Yes successfully", "Yes unsuccessfully", "No", "Never considered it"]
stacked(
    percent_crosstab(
        df, "sfv_influence_academic_perf", "tried_to_limit", influence, limits
    ),
    ["#2166AC", "#EF8A62", "#B2182B", "#BDBDBD"],
    "Attempts to limit use by perceived influence",
    "fig17_limit_attempts_by_influence.png",
)

# OR and 95% CI from SPSS logistic regression output (Table 4.11 in results)
odds = pd.DataFrame(
    [
        ("Daily viewing duration", 1.162, 0.807, 1.674),
        ("Attention impairment score", 1.287, 1.166, 1.420),
        ("Male gender", 2.110, 0.746, 5.968),
        ("Academic year", 0.904, 0.537, 1.524),
        ("GPA", 0.471, 0.116, 1.908),
    ],
    columns=["predictor", "or", "low", "high"],
)
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.errorbar(
    odds["or"],
    odds["predictor"],
    xerr=[odds["or"] - odds["low"], odds["high"] - odds["or"]],
    fmt="o",
    color=NAVY,
    capsize=4,
)
ax.axvline(1, color="grey", linestyle="--")
ax.set_xscale("log")
ax.set_xticks([0.1, 0.25, 0.5, 1, 2, 4, 8], ["0.1", "0.25", "0.5", "1", "2", "4", "8"])
ax.invert_yaxis()
ax.set(title="Odds of high procrastination", xlabel="Odds ratio (95% CI, log scale)")
save(fig, "fig18_high_procrastination_forest_plot.png")

print(f"Saved 18 figures to {FIGURES_DIR} (N = {n})")
