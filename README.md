# psychddit

Psycholinguistic analysis of subreddit language for psychology research.
Give it a subreddit name; it scrapes posts (Reddit public JSON API, no
credentials required) and computes language markers grounded in the
clinical-psycholinguistics literature, with proper inferential statistics
when comparing communities.

**This is a descriptive, group-level research instrument. It does not
diagnose anyone, cannot assess individual risk, and must not be used to
label individual users. Obtain IRB/ethics approval before using it in
human-subjects research.**

## Quick start

```bash
# Analyze one subreddit (stdlib only -- nothing to install)
python3 psychddit.py depression --limit 300

# The design intended for real research: case vs. matched control community,
# merging several listings and adding recent comments for a bigger corpus
python3 psychddit.py BPD --compare CasualConversation \
    --limit 500 --sort new,top --comments 500

# Author as the unit of analysis (independence-respecting)
python3 psychddit.py BPD --compare CasualConversation --unit author

# Optional VADER sentiment
pip install vaderSentiment

# Re-analyze an archived corpus (exact reproducibility, no re-scraping)
python3 psychddit.py depression --input-jsonl results/run1/depression_posts.jsonl
```

## Feature battery (~105 per-document features + corpus-level analyses)

**Theory-driven, per document:** absolutist index; full pronoun profile with
I/we and self/other ratios and sentence-initial-I; cognitive-distortion
n-grams (12 CBT types); **24 clinical symptom-domain lexicons mapped to
DSM-5 criteria and RDoC constructs** (anhedonia, hopelessness,
worthlessness/guilt, fatigue, sleep, appetite, concentration, psychomotor,
irritability, panic/somatic, worry/rumination, emptiness, identity
disturbance, abandonment, dissociation, emotional dysregulation,
impulsivity, self-harm, suicidality, burdensomeness, thwarted belonging,
trauma/PTSD, paranoia, obsessions/compulsions, mania, substance use);
LIWC2015-style affect/cognition categories; analytic-thinking index
(Categorical-Dynamic Index, Pennebaker et al. 2014); lexical diversity
(TTR, MATTR, MTLD, HD-D); information theory (word entropy, normalized
entropy, zlib compressibility, repeated-bigram proportion); discourse
cohesion (adjacent-sentence content overlap; causal/adversative/temporal/
additive connectives); temporal orientation; tentativeness vs. certainty;
intensifiers; six readability indices (Flesch, FK, Gunning Fog, SMOG,
Coleman-Liau, ARI); style/paralinguistics (exclamations, questions,
ellipses, ALL-CAPS, emoji); two flagged-exploratory composites (rigidity,
negativity); optional VADER.

**Data-driven, corpus level:** distinctive unigrams/bigrams via weighted
log-odds with informative Dirichlet prior (Monroe, Colaresi & Quinn 2008,
"Fightin' Words") -- surfaces candidate markers your lexicons don't cover;
circadian posting profile with night-posting share (De Choudhury et al.
2013) and two-proportion test.

**Why this supports criterion-level hypotheses:** the symptom-domain
profile lets you ask discriminant questions (does community X show the
domain pattern its putative criteria predict, relative to both a healthy
control and a neighboring-disorder community?), the distinctive-vocabulary
analysis generates candidate criteria language you didn't pre-specify, and
the robustness/CI machinery tells you which effects are solid enough to
build on.

## What it measures, and why

| Feature(s) | Rationale | Key source |
|---|---|---|
| `rate_absolutist` | Absolutist words ("always", "never", "completely") are elevated ~50% in anxiety/depression forums and ~80% in suicidal-ideation forums; more specific to affective disturbance than negative-emotion words. Full published 19-word dictionary. | Al-Mosaiwi & Johnstone (2018), *Clin. Psych. Sci.* |
| `rate_pronoun_1st_singular` (+ other pronouns) | "I-talk" is a robust correlate of depression and negative emotionality (self-focused attention). | Rude et al. (2004); Edwards & Holtzman (2017) meta-analysis; Tackman et al. (2019) |
| `distortion_*`, `distortions_total` | Cognitive-distortion n-grams (catastrophizing, overgeneralizing, labeling, mind-reading...) are expressed more by individuals with depression. Adapted subset of the published 241 n-grams, organised by the 12 CBT distortion types. | Bathina et al. (2021), *Nature Human Behaviour*; Burns (1980); Beck (1976) |
| `rate_negative_emotion`, `rate_positive_emotion`, `rate_anxiety_words`, `rate_anger_words`, `rate_sadness_words` | Classic affect markers; predicted depression from Facebook language and forum behavior. | De Choudhury et al. (2013); Eichstaedt et al. (2018), *PNAS* |
| `mtld`, `type_token_ratio` | Lexical diversity; MTLD is robust to text length. Reduced diversity reported in depression and psychosis-spectrum language. | McCarthy & Jarvis (2010) |
| `rate_focus_past/present/future` | Past focus accompanies rumination/depression; reduced future focus accompanies hopelessness. | Eichstaedt et al. (2018); LIWC temporal-focus tradition |
| `rate_tentative`, `rate_certainty`, `rate_negations`, `rate_cognitive_process` | Cognitive style: rigidity vs. uncertainty, rumination signatures. | Pennebaker et al. (2015) |
| `rate_social`, `rate_body_health`, `rate_death`, `rate_swear` | Social withdrawal, somatic/treatment focus, death/self-harm language (standard suicidality-corpus features). | Gkotsis et al. (2016); O'Dea et al. (2015); Coppersmith et al. (2018) |
| `words_per_sentence`, `flesch_reading_ease`, `fk_grade_level`, `avg_word_length` | Syntactic/structural complexity. | readability tradition |
| `vader_compound` (optional) | Validated social-media sentiment as a convergent measure. | Hutto & Gilbert (2014) |

All `rate_*` / `distortion_*` features are occurrences **per 1,000 tokens**,
so they are comparable across posts of different lengths.

## Statistics

With `--compare CONTROL_SUB`, every feature's per-document distribution is
contrasted with:

- **Mann-Whitney U** (two-sided, tie-corrected normal approximation) --
  appropriate because per-document rates are heavily skewed and
  zero-inflated;
- **Cohen's d**, **Hedges' g** (small-sample corrected), and
  **rank-biserial r** (= Cliff's delta) as effect sizes;
- **Benjamini-Hochberg FDR** correction across all features tested;
- **percentile-bootstrap 95% CIs** for key-marker mean differences
  (`--boot`, default 1000 resamples, seeded for reproducibility);
- an **author-level robustness re-analysis** of every significant feature
  (each author's documents averaged first), so effects driven by a few
  prolific posters are exposed; or run the whole comparison with
  `--unit author`;
- **Spearman inter-marker correlations** within the target community
  (convergent/discriminant validity of the markers).

The report leads with the clinical symptom-domain profile (effect-size
bars), then key markers with CIs, the full comparison sorted by |d| with
q < .05 / .01 / .001 flags, distinctive vocabulary, circadian profile,
robustness, and correlations.

## Outputs (per run, in `results/<name>_<timestamp>/`)

- `report.md` -- methods, comparison table, descriptives, interpretation
  notes with citations, limitations.
- `summary.json` -- machine-readable aggregates and test statistics.
- `<sub>_features.csv` -- per-post feature matrix (one row per post) for
  downstream modeling in R/Python.
- `<sub>_posts.jsonl` -- archived corpus (authors SHA-256-hashed by default)
  enabling exact re-analysis via `--input-jsonl`.

## Methodological notes

- **Text preparation:** title + body concatenated; markdown, URLs, code
  blocks, and quoted (`>`) text removed (quotes are not the author's words).
  Posts with fewer than `--min-words` tokens (default 10) are excluded.
  `[removed]`/`[deleted]` bodies are treated as empty; stickied posts skipped.
- **Lexicons:** the affect/cognition categories are *open exemplar lists*
  modelled on LIWC2015 category definitions -- they are not the proprietary
  LIWC dictionary. For publication-grade work, license LIWC-22 or use NRC
  EmoLex and load it with `--custom-lexicons DIR` (one `<category>.txt` per
  category, one word/phrase per line; `distortion_<type>.txt` targets
  distortion types). The absolutist list and the distortion n-grams come
  from the cited publications (distortions: representative subset).
- **Independence:** posts, not users, are the unit of analysis. Users who
  post repeatedly violate independence assumptions; the hashed `author`
  field in the JSONL lets you aggregate per user as a robustness check
  (recommended for publication).
- **Sampling:** `--sort new` gives an unbiased recent sample; `--sort top`
  oversamples high-engagement posts. Report whichever you use. Reddit's
  public listings cap at ~1,000 posts; for larger corpora use the
  authenticated API or academic Pushshift dumps and feed them in via
  `--input-jsonl` (fields needed: `id`, `title`, `selftext`).
- **Control communities:** raw rates are hard to interpret in isolation
  (Reddit register != everyday language). Always compare against a matched
  non-clinical community, e.g. `r/CasualConversation`, `r/Advice`, or a
  topically similar non-clinical forum.

## Ethics

Analysis of public Reddit data is common in computational mental-health
research (CLPsych shared tasks, etc.) but still carries obligations:
comply with Reddit's Terms of Service and API rules; obtain IRB/ethics
review; never attempt to identify or contact users; do not quote posts
verbatim in publications (they are searchable); report group-level
statistics only. Author names are hashed by default for this reason.

## References

- Al-Mosaiwi & Johnstone (2018). In an Absolute State. *Clinical Psychological Science*, 6(4).
- Bathina, ten Thij, Lorenzo-Luaces, Rutter & Bollen (2021). Individuals with depression express more distorted thinking on social media. *Nature Human Behaviour*, 5.
- Rude, Gortner & Pennebaker (2004). Language use of depressed and depression-vulnerable college students. *Cognition & Emotion*, 18(8).
- Edwards & Holtzman (2017). A meta-analysis of correlations between depression and first person singular pronoun use. *J. Research in Personality*, 68.
- Tackman et al. (2019). Depression, negative emotionality, and self-referential language. *JPSP*, 116(5).
- Pennebaker, Boyd, Jordan & Blackburn (2015). The Development and Psychometric Properties of LIWC2015.
- McCarthy & Jarvis (2010). MTLD, vocd-D, and HD-D. *Behavior Research Methods*, 42(2).
- De Choudhury, Gamon, Counts & Horvitz (2013). Predicting Depression via Social Media. *ICWSM*.
- Eichstaedt et al. (2018). Facebook language predicts depression in medical records. *PNAS*, 115(44).
- O'Dea et al. (2015). Detecting suicidality on Twitter. *Internet Interventions*, 2(2).
- Coppersmith, Leary, Crutchley & Fine (2018). Natural language processing of social media as screening for suicide risk. *Biomedical Informatics Insights*, 10.
- Gkotsis et al. (2016). The language of mental health problems in social media. *CLPsych*.
- Hutto & Gilbert (2014). VADER. *ICWSM*.
- Monroe, Colaresi & Quinn (2008). Fightin' Words: Lexical Feature Selection and Evaluation for Identifying the Content of Political Conflict. *Political Analysis*, 16(4).
- Pennebaker, Chung, Frazee, Lavergne & Beaver (2014). When Small Words Foretell Academic Success: The Case of College Admissions Essays. *PLOS ONE*, 9(12).
- Covington & McFall (2010). Cutting the Gordian Knot: The Moving-Average Type-Token Ratio (MATTR). *J. Quantitative Linguistics*, 17(2).
- Graesser, McNamara, Louwerse & Cai (2004). Coh-Metrix: Analysis of text on cohesion and language. *Behavior Research Methods*, 36(2).
- Hedges (1981). Distribution theory for Glass's estimator of effect size. *J. Educational Statistics*, 6(2).
- Joiner (2005). *Why People Die by Suicide*. Harvard University Press.
