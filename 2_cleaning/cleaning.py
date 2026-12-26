"""
Project : Short-form video use, attention span and academic procrastination, SUST 2026
Script  : cleaning.py
Author  : Abdulrahman Sirelkhatim
Date    : December 2026
Input   : 1_data/raw/raw_data.xlsx
Output  : 1_data/cleaned/cleaned_data.xlsx

The Google Form has parallel English and Arabic columns, one set filled per
respondent. Each pair is merged into one English-labelled variable.

Coding rules reproduced from the original analysis (see README limitations):
- Arabic age bands 21-24 and 25-28 are stored as 21-23 and 24-26.
- "Unable to stop scrolling" was asked on an agreement scale and is relabelled
  to frequency wording.
- Frequency items are coded Never=1 to Very often=5, Always=6.
"""

import re
from pathlib import Path

import numpy as np
import pandas as pd

RAW_PATH = "1_data/raw/raw_data.xlsx"
OUTPUT_PATH = "1_data/cleaned/cleaned_data.xlsx"

HOURS = [
    "Less than 30 minutes",
    "30 minutes-1 hour",
    "1-2 hours",
    "2-4 hours",
    "More than 4 hours",
]
STUDY_HOURS = ["Less than 1 hour", "1-3 hours", "4-6 hours", "More than 6 hours"]
YEARS = ["First year", "Second year", "Third year", "Fourth year", "Fifth year"]
AGES = ["17-20 years", "21-23 years", "24-26 years", "Over 28 years"]
FREQ = ["Never", "Rarely", "Sometimes", "Often", "Very often", "Always"]
LIKERT = ["Strongly disagree", "Disagree", "Neutral", "Agree", "Strongly agree"]
PLATFORMS = {
    "plat_tiktok": "TikTok",
    "plat_instagram": "Instagram Reels",
    "plat_youtube": "YouTube Shorts",
    "plat_facebook": "Facebook Reels",
    "plat_snapchat": "Snapchat Spotlight",
}

AR_LIKERT = dict(zip(["أعارض بشدة", "أعارض", "محايد", "أوافق", "أوافق بشدة"], LIKERT))
AR_FREQ = {
    "أبدًا": "Never",
    "نادرًا": "Rarely",
    "أحيانًا": "Sometimes",
    "غالبًا": "Often",
    "دائمًا تقريبًا": "Very often",
    "كثيرًا جدًا": "Very often",
    "دائمًا": "Always",
}
STOP_SCALE = dict(zip(LIKERT, ["Never", "Rarely", "Sometimes", "Often", "Always"]))

# name: (English header prefix, Arabic header prefix, value map for both forms)
FIELDS = {
    "age": (
        "Age",
        "العمر",
        {
            "18–20 years": "17-20 years",
            "21–23 years": "21-23 years",
            "24–26 years": "24-26 years",
            "17–20 سنة": "17-20 years",
            "21–24 سنة": "21-23 years",
            "25–28 سنة": "24-26 years",
            "أكثر من 28 سنة": "Over 28 years",
        },
    ),
    "gender": (
        "Gender",
        "الجنس",
        {"Male": "Male", "Female": "Female", "ذكر": "Male", "أنثى": "Female"},
    ),
    "academic_year": (
        "Academic year",
        "السنة الدراسية",
        {year: year for year in YEARS}
        | {
            "السنة الأولى": "First year",
            "السنة الثانية": "Second year",
            "السنة الثالثة": "Third year",
            "السنة الرابعة": "Fourth year",
            "السنة الخامسة": "Fifth year",
        },
    ),
    "avg_study_hours": (
        "Average daily study hours",
        "متوسط ساعات الدراسة",
        {
            "Less than 1 hour": "Less than 1 hour",
            "1–3 hours": "1-3 hours",
            "4–6 hours": "4-6 hours",
            "More than 6 hours": "More than 6 hours",
            "أقل من ساعة": "Less than 1 hour",
            "1_3ساعات": "1-3 hours",
            "4_6ساعات": "4-6 hours",
            "أكثر من6ساعات": "More than 6 hours",
        },
    ),
    # "Chrome" and "None of them" are not listed, so they become missing
    "primary_platform": (
        "Which platform consumes most",
        "أي منصة تستهلك",
        {name: name for name in PLATFORMS.values()}
        | {
            "تيك توك": "TikTok",
            "إنستغرام ريلز": "Instagram Reels",
            "يوتيوب شورتس": "YouTube Shorts",
            "فيسبوك ريلز": "Facebook Reels",
        },
    ),
    "sfv_hours_per_day": (
        "How many hours per day",
        "كم ساعة تقضي",
        {
            "Less than 30 minutes": HOURS[0],
            "30 minutes–1 hour": HOURS[1],
            "1–2 hours": HOURS[2],
            "2–4 hours": HOURS[3],
            "More than 4 hours": HOURS[4],
            "أقل من 30 دقيقة": HOURS[0],
            "30 دقيقة إلى ساعة": HOURS[1],
            "1–2 ساعة": HOURS[2],
            "2–4 ساعات": HOURS[3],
            "أكثر من 4 ساعات": HOURS[4],
        },
    ),
    "sfv_freq_during_study": (
        "How often do you use short-form",
        "كم مرة تستخدم",
        {level: level for level in FREQ} | AR_FREQ,
    ),
    "unable_to_stop": (
        "Do you feel unable to stop",
        "هل تشعر بعدم القدرة",
        STOP_SCALE | {ar: STOP_SCALE[en] for ar, en in AR_LIKERT.items()},
    ),
    "watch_before_sleep": (
        "Do you watch short-form",
        "هل تشاهد الفيديوهات",
        {level: level for level in FREQ} | AR_FREQ,
    ),
    "delayed_studying": (
        "Have you ever delayed",
        "هل سبق أن أخرت",
        {level: level for level in FREQ} | AR_FREQ,
    ),
    "sfv_influence_academic_perf": (
        "Do you believe short-form",
        "هل تعتقد أن",
        {
            "Yes negatively": "Yes negatively",
            "Yes positively": "Yes positively",
            "No effect": "No effect",
            "Unsure": "Unsure",
            "نعم، بشكل سلبي": "Yes negatively",
            "نعم، بشكل إيجابي": "Yes positively",
            "لا يوجد تأثير": "No effect",
            "غير متأكد": "Unsure",
        },
    ),
    # "Often Always" is a mislabelled option on the English form
    "sfv_decreases_study_time": (
        "Do short-form videos decrease",
        "هل تقلل الفيديوهات",
        {level: level for level in FREQ} | AR_FREQ | {"Often Always": "Always"},
    ),
    "feeling_after_scrolling": (
        "Following extended periods",
        "كيف تشعر",
        {
            "Guilty": "Guilty",
            "Distracted": "Distracted",
            "Mentally exhausted": "Mentally exhausted",
            "Relaxed": "Relaxed",
            "Motivated": "Motivated",
            "أشعر بالذنب": "Guilty",
            "مشتت الذهن": "Distracted",
            "مرهق ذهنيًا": "Mentally exhausted",
            "مسترخٍ": "Relaxed",
            "متحفز": "Motivated",
        },
    ),
    "tried_to_limit": (
        "Have you attempted to limit",
        "هل سبق أن حاولت",
        {
            "Yes successfully": "Yes successfully",
            "Yes unsuccessfully": "Yes unsuccessfully",
            "No": "No",
            "Never considered it": "Never considered it",
            "نعم، ونجحت": "Yes successfully",
            "نعم، ولم أنجح": "Yes unsuccessfully",
            "لا": "No",
            "لم أفكر في ذلك من قبل": "Never considered it",
        },
    ),
}

LIKERT_FIELDS = {
    "more_time_than_intended": ("I spend more time", "أقضي وقتًا أطول"),
    "att1_focus_single_task": ("[Maintaining focus", "[أجد صعوبة في الحفاظ"),
    "att2_attention_wanders": ("[My attention often", "[غالبًا ما يتشتت"),
    "att3_check_mobile": ("[I regularly consult", "[أتحقق من هاتفي"),
    "att4_focus_lectures": ("[My focus tends", "[يميل تركيزي"),
    "att5_lengthy_texts": ("[Completing lengthy", "[أجد صعوبة في إكمال"),
    "att6_resume_after_sm": ("[Resuming academic", "[أجد صعوبة في العودة"),
    "att7_disrupted_notifications": ("[My concentration", "[كثيرًا ما تتأثر"),
    "att8_prefer_brief_content": ("[I favor brief", "[أفضل المحتوى"),
    "proc1_begin_near_deadline": ("[I typically begin", "[عادةً ما أبدأ"),
    "proc2_put_off_studying": ("[I often put off", "[كثيرًا ما أؤجل"),
    "proc3_sm_over_academic": ("[I frequently spend", "[أقضي وقتًا على"),
    "proc4_study_before_exams": ("[I tend to study", "[أميل إلى الدراسة"),
    "proc5_organize_time": ("[I find it challenging", "[أجد صعوبة في تنظيم"),
    "proc6_avoid_demanding_tasks": ("[I avoid initiating", "[أتجنب البدء"),
    "proc7_procrastination_impacts": ("[Procrastination has", "[يؤثر التسويف"),
}
LIKERT_MAP = {level: level for level in LIKERT} | AR_LIKERT
FIELDS |= {name: (*heads, LIKERT_MAP) for name, heads in LIKERT_FIELDS.items()}


def find_column(frame, prefix):
    hits = [col for col in frame.columns if col.strip().startswith(prefix)]
    assert len(hits) == 1, f"{prefix!r} matched {len(hits)} columns"
    return frame[hits[0]]


def merge_languages(frame, english, arabic):
    merged = find_column(frame, english).fillna(find_column(frame, arabic))
    return merged.map(lambda v: v.strip() if isinstance(v, str) else v)


def parse_gpa(value):
    # The Arabic comma is deliberately not treated as a decimal point: the original
    # analysis read one such entry (2,69 in Arabic digits) as 2.00
    text = str(value).strip().translate(str.maketrans("٠١٢٣٤٥٦٧٨٩,:", "0123456789.."))
    match = re.match(r"\d+(\.\d+)?", text)
    if not match:
        return np.nan
    number = float(match.group())
    return number if 1 <= number <= 5 else np.nan


def codes(series, levels, start=1):
    return series.map({level: i for i, level in enumerate(levels, start)})


raw = pd.read_excel(RAW_PATH, sheet_name=0)
df = pd.DataFrame({"ID": range(1, len(raw) + 1)})

arabic_form = find_column(raw, "العمر").notna()
df["form_language"] = np.where(arabic_form, "Arabic", "English")
original_age = merge_languages(raw, "Age", "العمر")
df["age_band_original"] = original_age.str.replace("–", "-").str.replace("سنة", "years")
df["age_band_original"] = df["age_band_original"].str.replace("أكثر من", "Over")

for name, (english, arabic, mapping) in FIELDS.items():
    merged = merge_languages(raw, english, arabic)
    df[name] = merged.map(mapping)
    unmapped = sorted(set(merged.dropna()) - set(mapping))
    if name != "primary_platform":
        assert not unmapped and merged.notna().all(), f"{name}: {unmapped}"

df["gpa"] = merge_languages(raw, "GPA", "المعدل").map(parse_gpa)

chosen = merge_languages(raw, "Which short-form video platforms", "ما هي منصات").fillna(
    ""
)
for column, label in PLATFORMS.items():
    df[column] = chosen.str.contains(label, regex=False).astype(int)
df["n_platforms"] = df[list(PLATFORMS)].sum(axis=1)

df["gender_n"] = df["gender"].map({"Female": 0, "Male": 1})
df["age_n"] = codes(df["age"], AGES)
df["year_n"] = codes(df["academic_year"], YEARS)
df["study_hours_n"] = codes(df["avg_study_hours"], STUDY_HOURS)
df["sfv_hours_n"] = codes(df["sfv_hours_per_day"], HOURS)
df["sfv_freq_n"] = codes(df["sfv_freq_during_study"], FREQ)
df["unable_stop_n"] = codes(df["unable_to_stop"], FREQ)
df["sleep_n"] = codes(df["watch_before_sleep"], FREQ)
df["delay_n"] = codes(df["delayed_studying"], FREQ)
df["sfv_dec_n"] = codes(df["sfv_decreases_study_time"], FREQ)
df["more_time_n"] = codes(df["more_time_than_intended"], LIKERT)
df["platform_n"] = codes(df["primary_platform"], PLATFORMS.values())
for name, column in {
    "sfv_influence_n": "sfv_influence_academic_perf",
    "feeling_n": "feeling_after_scrolling",
    "limit_n": "tried_to_limit",
}.items():
    levels = dict.fromkeys(FIELDS[column][2].values())
    df[name] = codes(df[column], levels)

attention = [name for name in LIKERT_FIELDS if name.startswith("att")]
procrastination = [name for name in LIKERT_FIELDS if name.startswith("proc")]
for name in attention + procrastination:
    df[f"{name.split('_')[0]}_n"] = codes(df[name], LIKERT)

df["attention_score"] = df[[f"att{i}_n" for i in range(1, 9)]].sum(axis=1)
df["procrastination_score"] = df[[f"proc{i}_n" for i in range(1, 8)]].sum(axis=1)
problem_items = ["sfv_freq_n", "unable_stop_n", "sleep_n", "delay_n", "more_time_n"]
df["sfv_addiction_score"] = df[problem_items].sum(axis=1)
# Cut-off used in the reported logistic model; it is not the sample median
df["proc_high"] = (df["procrastination_score"] >= 23).astype(int)

Path(OUTPUT_PATH).parent.mkdir(parents=True, exist_ok=True)
df.to_excel(OUTPUT_PATH, sheet_name="SFV_Data", index=False)
print(f"Saved {OUTPUT_PATH}: {df.shape[0]} rows, {df.shape[1]} columns")
