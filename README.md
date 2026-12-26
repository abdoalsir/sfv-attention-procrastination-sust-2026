# Short-Form Video Use, Attention Span and Academic Procrastination

## Sudan University of Science and Technology, Sudan – 2026

**Study type:** Descriptive and analytical cross-sectional study

**Degree level:** MBBS

**Institution:** College of Medicine (Department of Community Medicine), Sudan University of Science and Technology

**Sample size:** N = 181 medical students

**Data analyst:** Abdulrahman Sirelkhatim

---

## Background

Short-form video platforms such as TikTok, Instagram Reels and YouTube Shorts deliver brief, rapidly changing
content and are widely used by university students for entertainment and information. Heavy use has raised
concern about its effect on concentration and on the tendency to delay academic work.

Studies from other countries have linked short-form video use with procrastination and reduced attention, but
evidence from Sudanese students is limited. This study examined these associations among medical students at
Sudan University of Science and Technology (SUST). Attention was measured by self-report, not by a cognitive test.

## Objectives

- Examine the association between short-form video use, attention impairment and academic procrastination
- Describe the time spent on short-form video and the patterns of use
- Describe students' perceived influence of short-form video on academic performance
- Identify predictors of attention impairment and academic procrastination

## Study Design & Methods

| Component | Detail |
|-----------|--------|
| Design | Descriptive and analytical cross-sectional |
| Setting | College of Medicine, SUST |
| Population | Medical students, first to fifth year |
| Sample size | N = 181 |
| Data collection | Bilingual (English and Arabic) Google Form, 10–25 June 2026 |

**Technical suite:**

| Tool | Purpose |
|------|---------|
| IBM SPSS Statistics | Reported statistical analysis |
| Python (pandas) | Reproducible cleaning from the raw bilingual export |
| Python (matplotlib, seaborn) | Figure generation |
| Jupyter Notebook | Data quality review and exploratory analysis |

**Statistical methods:**

- Frequencies, percentages, means, standard deviations and medians
- Cronbach's alpha for three scales
- Chi-square and Fisher's exact tests
- Spearman rank correlation
- One-way ANOVA with Tukey HSD, and independent-samples t-tests
- Multiple linear regression and binary logistic regression

## Dataset

| File | Description |
|------|-------------|
| `1_data/raw/raw_data.xlsx` | Google Form export with parallel English and Arabic columns (not published) |
| `1_data/cleaned/cleaned_data.xlsx` | One row per participant with English labels, numeric codes and scores |

> **Privacy note:** Raw data, timestamps and free-text comments are not published. Participants are identified
> by sequential ID only.

## Repository Structure

```text
sfv-attention-procrastination-sust-2026/
├── README.md
├── .gitignore
├── .ls-lint.yml
├── .markdownlint.yml
├── .markdownlintignore
├── .github/
│   └── workflows/
│       └── ci-checks.yml
├── 1_data/
│   ├── raw/                  (excluded from version control)
│   └── cleaned/
│       └── cleaned_data.xlsx
├── 2_cleaning/
│   └── cleaning.py
├── 3_notebooks/
│   └── exploratory_analysis.ipynb
├── 4_analysis/
│   ├── full_analysis.sps
│   └── figures.py
├── 5_figures/
└── 6_docs/
    └── results_chapter.docx
```

## Key Results

### Sample and use patterns

| Measure | Result |
|---------|--------|
| Female | 136 (75.1%) |
| Viewing 2 hours or more per day | 86 (47.5%) |
| Agreed they spend more time than intended | 141 (77.9%) |
| Perceived a negative academic influence | 117 (64.6%) |

### Scales

| Scale | Items | Cronbach's α | Mean (SD) |
|-------|-------|--------------|-----------|
| Attention impairment | 8 | 0.862 | 28.37 (5.88) |
| Academic procrastination | 7 | 0.905 | 25.88 (5.78) |
| Problematic short-form video use | 5 | 0.762 | 18.46 (4.29) |

### Spearman correlations (all p < 0.001)

| Variable | Attention impairment ρ | Procrastination ρ |
|----------|------------------------|-------------------|
| Daily viewing duration | 0.337 | 0.300 |
| Delayed studying | 0.581 | 0.532 |
| Problematic use score | 0.554 | 0.576 |
| Attention impairment score | – | 0.621 |

### Differences by daily viewing duration (one-way ANOVA)

| Outcome | F(4,176) | p-value |
|---------|----------|---------|
| Attention impairment | 6.717 | < 0.001 |
| Academic procrastination | 4.754 | 0.001 |

### Linear regression

| Model | Significant predictors | B | p-value |
|-------|------------------------|---|---------|
| Attention impairment (N = 181, R² = 0.239) | Unable to stop scrolling | 1.454 | < 0.001 |
| | Daily viewing duration | 1.068 | 0.004 |
| Procrastination (n = 160, R² = 0.419) | Attention impairment score | 0.605 | < 0.001 |
| | Male gender | 1.977 | 0.015 |

### Logistic regression: high procrastination (score 23 or above)

Model χ²(5) = 43.499, p < 0.001, Nagelkerke R² = 0.355, 78.8% correctly classified (n = 160).

| Predictor | OR | 95% CI | p-value |
|-----------|----|--------|---------|
| Attention impairment score | 1.287 | 1.166–1.420 | < 0.001 |
| Daily viewing duration | 1.162 | 0.807–1.674 | 0.420 |
| Male gender | 2.110 | 0.746–5.968 | 0.159 |

## Selected Figures

**Daily viewing duration**
![Daily viewing duration](5_figures/fig07_daily_viewing_duration.png)

**Scores by viewing duration**
![Scores by viewing duration](5_figures/fig13_scores_by_viewing_duration.png)

**Predictors of high procrastination**
![Forest plot](5_figures/fig18_high_procrastination_forest_plot.png)

## Limitations

- **Design and measurement:** A cross-sectional, self-reported survey cannot show that video use causes poorer
  attention or more procrastination.
- **Sample:** A single institution, 75.1% female, with only two second-year students.
- **Age bands:** The Arabic form used 21–24 and 25–28, stored with the English labels 21–23 and 24–26. Age
  group results are approximate.
- **Frequency coding:** "Always" was coded 6, including on items without a "Very often" option. The problematic
  use score therefore ranges from 5 to 27. A five-point recode changes its correlations only slightly.
- **Scrolling item:** "Unable to stop scrolling" was asked on an agreement scale and analysed with frequency
  labels.
- **Logistic cut-off:** High procrastination was defined as 23 or above. This is not the sample median (26),
  and places 74% of students in the high group.
- **GPA:** Two values exceed 4.0 and one Arabic-numeral entry of 2.69 was read as 2.00. In a sensitivity check
  that fixed the 2.00 and removed values above 4.0, GPA became significant in the linear model (p = 0.015,
  reported p = 0.074).
- **Small cells:** Several chi-square tests had many expected counts below 5.

## Files

| Script | Purpose |
|--------|---------|
| `2_cleaning/cleaning.py` | Merges the two language versions, recodes items and computes scores |
| `3_notebooks/exploratory_analysis.ipynb` | Data quality checks and exploratory analysis |
| `4_analysis/figures.py` | Generates the 18 figures |
| `4_analysis/full_analysis.sps` | SPSS syntax for the reported analyses |

---

**Data analyst:** *Abdulrahman Sirelkhatim | Analysis conducted June 2026*
