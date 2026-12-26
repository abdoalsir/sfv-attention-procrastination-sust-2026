* Short-form video use, attention span and academic procrastination, SUST 2026.
* Analyst: Abdulrahman Sirelkhatim.
* Recoding and composite scores are produced by 2_cleaning/cleaning.py.

* NOTE: Update the FILE path below before running.
GET DATA
  /TYPE=XLSX
  /FILE="1_data/cleaned/cleaned_data.xlsx"
  /SHEET=NAME "SFV_Data"
  /CELLRANGE=FULL
  /READNAMES=ON
  /ASSUMEDSTRWIDTH=50.
EXECUTE.
DATASET NAME sfv_data WINDOW=FRONT.

VARIABLE LABELS
  gender_n "Gender"
  age_n "Age group"
  year_n "Academic year"
  study_hours_n "Average daily study hours"
  platform_n "Primary platform"
  sfv_hours_n "SFV hours per day"
  sfv_freq_n "SFV use during studying"
  unable_stop_n "Unable to stop scrolling"
  sleep_n "SFV before sleeping"
  delay_n "Delayed studying due to SFV"
  more_time_n "More time than intended"
  sfv_influence_n "Perceived influence on academic performance"
  feeling_n "Feeling after extended scrolling"
  limit_n "Attempted to limit SFV use"
  attention_score "Attention Impairment Score (8-40)"
  procrastination_score "Academic Procrastination Score (7-35)"
  sfv_addiction_score "SFV Problematic Use Score"
  proc_high "High procrastination (score 23 or above)".

VALUE LABELS gender_n 0 "Female" 1 "Male"
  /age_n 1 "17-20" 2 "21-23" 3 "24-26" 4 "Over 28"
  /year_n 1 "First" 2 "Second" 3 "Third" 4 "Fourth" 5 "Fifth"
  /study_hours_n 1 "< 1 hr" 2 "1-3 hrs" 3 "4-6 hrs" 4 "> 6 hrs"
  /platform_n 1 "TikTok" 2 "Instagram Reels" 3 "YouTube Shorts" 4 "Facebook Reels"
    5 "Snapchat Spotlight"
  /sfv_hours_n 1 "< 30 min" 2 "30 min-1 hr" 3 "1-2 hrs" 4 "2-4 hrs" 5 "> 4 hrs"
  /sfv_freq_n unable_stop_n sleep_n delay_n
    1 "Never" 2 "Rarely" 3 "Sometimes" 4 "Often" 5 "Very often" 6 "Always"
  /sfv_influence_n 1 "Negatively" 2 "Positively" 3 "No effect" 4 "Unsure"
  /feeling_n 1 "Guilty" 2 "Distracted" 3 "Mentally exhausted" 4 "Relaxed"
    5 "Motivated"
  /limit_n 1 "Yes, successfully" 2 "Yes, unsuccessfully" 3 "No"
    4 "Never considered it"
  /plat_tiktok plat_instagram plat_youtube plat_facebook plat_snapchat 0 "No" 1 "Yes"
  /att1_n att2_n att3_n att4_n att5_n att6_n att7_n att8_n
    proc1_n proc2_n proc3_n proc4_n proc5_n proc6_n proc7_n more_time_n
    1 "Strongly disagree" 2 "Disagree" 3 "Neutral" 4 "Agree" 5 "Strongly agree".

MRSETS
  /MDGROUP NAME=$platforms LABEL="SFV platforms used"
    VARIABLES=plat_tiktok plat_instagram plat_youtube plat_facebook plat_snapchat
    VALUE=1
  /DISPLAY NAME=[$platforms].

* Table 4.3: reliability.
RELIABILITY
  /VARIABLES=att1_n att2_n att3_n att4_n att5_n att6_n att7_n att8_n
  /SCALE("Attention Impairment") ALL
  /MODEL=ALPHA
  /STATISTICS=CORR
  /SUMMARY=TOTAL.
RELIABILITY
  /VARIABLES=proc1_n proc2_n proc3_n proc4_n proc5_n proc6_n proc7_n
  /SCALE("Academic Procrastination") ALL
  /MODEL=ALPHA
  /STATISTICS=CORR
  /SUMMARY=TOTAL.
RELIABILITY
  /VARIABLES=sfv_freq_n unable_stop_n sleep_n delay_n more_time_n
  /SCALE("SFV Problematic Use") ALL
  /MODEL=ALPHA
  /STATISTICS=CORR
  /SUMMARY=TOTAL.

* Tables 4.1, 4.2 and 4.4 to 4.6: descriptives.
FREQUENCIES VARIABLES=gender_n age_n year_n study_hours_n platform_n n_platforms
  plat_tiktok plat_instagram plat_youtube plat_facebook plat_snapchat
  sfv_hours_n sfv_freq_n unable_stop_n sleep_n delay_n more_time_n
  sfv_influence_n feeling_n limit_n.
FREQUENCIES VARIABLES=att1_n att2_n att3_n att4_n att5_n att6_n att7_n att8_n
  proc1_n proc2_n proc3_n proc4_n proc5_n proc6_n proc7_n
  /STATISTICS=MEAN STDDEV.
DESCRIPTIVES VARIABLES=gpa attention_score procrastination_score sfv_addiction_score
  /STATISTICS=MEAN STDDEV MIN MAX SKEWNESS.
FREQUENCIES VARIABLES=attention_score procrastination_score sfv_addiction_score
  /FORMAT=NOTABLE
  /STATISTICS=MEDIAN
  /HISTOGRAM NORMAL.

* Section 4.2.1: use patterns by demographics.
CROSSTABS
  /TABLES=sfv_hours_n BY gender_n age_n year_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=plat_tiktok plat_instagram plat_youtube plat_facebook plat_snapchat
    platform_n BY gender_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.

* Table 4.7: Spearman correlations.
NONPAR CORR
  /VARIABLES=sfv_hours_n sfv_freq_n unable_stop_n sleep_n delay_n
    sfv_addiction_score attention_score procrastination_score gpa
  /PRINT=SPEARMAN TWOTAIL SIG.

* Sections 4.4.2 to 4.4.5: group comparisons.
ONEWAY attention_score procrastination_score BY sfv_hours_n
  /STATISTICS DESCRIPTIVES HOMOGENEITY
  /POSTHOC=TUKEY ALPHA(0.05).
ONEWAY attention_score BY n_platforms
  /STATISTICS DESCRIPTIVES.
ONEWAY attention_score BY platform_n
  /STATISTICS DESCRIPTIVES
  /POSTHOC=TUKEY ALPHA(0.05).
T-TEST GROUPS=gender_n(0 1)
  /VARIABLES=attention_score procrastination_score
  /CRITERIA=CI(.95).
ONEWAY attention_score procrastination_score BY year_n
  /STATISTICS DESCRIPTIVES HOMOGENEITY
  /POSTHOC=TUKEY ALPHA(0.05).

* Section 4.5: perceived influence and feelings after scrolling.
CROSSTABS
  /TABLES=sfv_influence_n BY gender_n year_n sfv_hours_n limit_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=feeling_n BY sfv_hours_n
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
ONEWAY attention_score BY feeling_n
  /STATISTICS DESCRIPTIVES.

* Table 4.9: linear regression, attention impairment.
REGRESSION
  /MISSING LISTWISE
  /STATISTICS COEFF OUTS R ANOVA COLLIN TOL
  /DEPENDENT attention_score
  /METHOD=ENTER sfv_hours_n sfv_freq_n unable_stop_n gender_n year_n.

* Table 4.10: linear regression, academic procrastination.
REGRESSION
  /MISSING LISTWISE
  /STATISTICS COEFF OUTS R ANOVA COLLIN TOL
  /DEPENDENT procrastination_score
  /METHOD=ENTER sfv_hours_n attention_score gender_n year_n gpa.

* Table 4.11: logistic regression, high procrastination.
LOGISTIC REGRESSION VARIABLES proc_high
  /METHOD=ENTER sfv_hours_n attention_score gender_n year_n gpa
  /PRINT=GOODFIT CI(95)
  /CRITERIA=PIN(.05) POUT(.10) ITERATE(20) CUT(.5).

SAVE OUTFILE="1_data/cleaned/cleaned_data.sav".
* NOTE: Update the SAVE OUTFILE path above before running.
