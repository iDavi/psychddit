# psychddit report -- r/BPD vs. r/autism

Generated: 2026-06-11 04:24 UTC  
Parameters: {"limit": 200, "sort": "new", "time": "all", "min_words": 10, "vader": false, "custom_lexicons": null}  
Posts analyzed: r/BPD n=200, r/autism n=198

## Methods

Post title + body were concatenated; markdown, URLs, code blocks and quoted text were removed. Tokens are lowercase alphabetic strings (apostrophes preserved). All `rate_*` and `distortion_*` features are occurrences per 1,000 tokens. MTLD uses the standard 0.72 factor threshold, forward+backward mean, and is reported only for posts with >= 50 tokens. Lexicon provenance and citations: lexicons.py.

## Group comparison (per-post distributions)

Mann-Whitney U (two-sided, tie-corrected normal approximation), Cohen's d, rank-biserial r, Benjamini-Hochberg FDR. Positive d = higher in r/BPD. `*` q<.05, `**` q<.01, `***` q<.001.

| Feature | r/BPD mean (SD) | r/autism mean (SD) | d | r_rb | p | q (FDR) | |
|---|---|---|---|---|---|---|---|
| rate_sadness_words | 6.415 (8.831) | 2.859 (6.225) | +0.465 | +0.287 | <0.0001 | <0.0001 | *** |
| rate_pronoun_1st_singular | 109.200 (39.201) | 91.855 (42.713) | +0.423 | +0.241 | <0.0001 | 0.0003 | *** |
| rate_negative_emotion | 15.612 (14.714) | 9.852 (12.538) | +0.421 | +0.293 | <0.0001 | <0.0001 | *** |
| rate_pronoun_3rd | 24.826 (25.744) | 15.728 (19.569) | +0.398 | +0.222 | 0.0001 | 0.0007 | *** |
| avg_word_length | 4.148 (0.311) | 4.284 (0.378) | -0.390 | -0.247 | <0.0001 | 0.0002 | *** |
| rate_swear | 1.841 (4.317) | 0.616 (1.838) | +0.368 | +0.101 | 0.0094 | 0.0319 | * |
| rate_positive_emotion | 11.679 (12.323) | 7.960 (11.167) | +0.316 | +0.228 | <0.0001 | 0.0005 | *** |
| mtld | 83.675 (24.404) | 90.922 (28.178) | -0.276 | -0.152 | 0.0114 | 0.0319 | * |
| flesch_reading_ease | 70.698 (15.980) | 66.095 (18.983) | +0.262 | +0.211 | 0.0003 | 0.0015 | ** |
| rate_death | 1.290 (3.009) | 0.534 (3.153) | +0.245 | +0.153 | <0.0001 | 0.0001 | *** |
| type_token_ratio | 0.608 (0.118) | 0.636 (0.120) | -0.234 | -0.111 | 0.0560 | 0.1149 |  |
| rate_anger_words | 3.915 (6.540) | 2.463 (6.176) | +0.228 | +0.155 | 0.0016 | 0.0072 | ** |
| rate_focus_past | 15.533 (14.718) | 12.439 (14.387) | +0.213 | +0.136 | 0.0177 | 0.0466 | * |
| rate_absolutist | 14.990 (12.454) | 12.400 (12.762) | +0.205 | +0.146 | 0.0112 | 0.0319 | * |
| rate_focus_future | 4.582 (6.604) | 3.315 (6.153) | +0.199 | +0.116 | 0.0276 | 0.0644 |  |
| rate_negations | 26.878 (15.489) | 23.765 (16.640) | +0.194 | +0.116 | 0.0447 | 0.0989 |  |
| distortion_emotional_reasoning | 0.187 (1.196) | 0.026 (0.229) | +0.186 | +0.010 | 0.4679 | 0.5780 |  |
| sentence_count | 13.940 (11.082) | 11.990 (10.324) | +0.182 | +0.150 | 0.0093 | 0.0319 | * |
| rate_body_health | 11.654 (15.703) | 9.071 (14.267) | +0.172 | +0.154 | 0.0065 | 0.0275 | * |
| distortion_magnification | 0.146 (0.758) | 0.042 (0.471) | +0.165 | +0.030 | 0.0575 | 0.1149 |  |
| word_count | 238.675 (194.959) | 208.343 (175.298) | +0.164 | +0.106 | 0.0687 | 0.1311 |  |
| distortion_catastrophizing | 0.048 (0.436) | 0.000 (0.000) | +0.154 | +0.015 | 0.0840 | 0.1535 |  |
| fk_grade_level | 8.033 (5.419) | 8.847 (6.591) | -0.135 | -0.149 | 0.0102 | 0.0319 | * |
| rate_pronoun_2nd | 7.826 (16.351) | 10.033 (17.957) | -0.129 | -0.087 | 0.0984 | 0.1723 |  |
| distortion_personalizing | 0.135 (0.737) | 0.056 (0.487) | +0.128 | +0.025 | 0.1303 | 0.2105 |  |
| rate_certainty | 14.039 (11.824) | 12.721 (12.426) | +0.109 | +0.083 | 0.1490 | 0.2318 |  |
| distortion_mindreading | 0.000 (0.000) | 0.022 (0.313) | -0.101 | -0.005 | 0.3149 | 0.4408 |  |
| rate_pronoun_1st_plural | 3.685 (6.824) | 2.993 (7.201) | +0.099 | +0.109 | 0.0190 | 0.0470 | * |
| rate_focus_present | 21.072 (14.203) | 22.551 (17.457) | -0.093 | -0.018 | 0.7559 | 0.8581 |  |
| distortion_fortune_telling | 0.119 (1.014) | 0.050 (0.424) | +0.089 | +0.005 | 0.7076 | 0.8255 |  |
| distortion_overgeneralizing | 0.124 (0.887) | 0.192 (1.056) | -0.070 | -0.025 | 0.1621 | 0.2431 |  |
| rate_tentative | 6.721 (8.094) | 6.248 (7.835) | +0.059 | +0.052 | 0.3488 | 0.4726 |  |
| distortions_total | 1.451 (3.247) | 1.264 (3.484) | +0.056 | +0.038 | 0.3742 | 0.4912 |  |
| distortion_dichotomous_reasoning | 0.496 (1.873) | 0.612 (2.516) | -0.052 | -0.002 | 0.9467 | 1.0000 |  |
| distortion_should_statements | 0.177 (0.993) | 0.244 (1.672) | -0.049 | +0.004 | 0.8325 | 0.9202 |  |
| words_per_sentence | 18.657 (13.746) | 19.347 (16.912) | -0.045 | -0.028 | 0.6311 | 0.7573 |  |
| rate_cognitive_process | 26.356 (14.872) | 26.041 (18.894) | +0.019 | +0.045 | 0.4407 | 0.5609 |  |
| rate_social | 25.013 (16.307) | 24.773 (22.562) | +0.012 | +0.073 | 0.2069 | 0.2997 |  |
| distortion_disqualifying_positive | 0.018 (0.180) | 0.020 (0.213) | -0.008 | -0.000 | 0.9920 | 1.0000 |  |
| rate_anxiety_words | 4.377 (6.305) | 4.335 (8.208) | +0.006 | +0.085 | 0.1080 | 0.1815 |  |
| distortion_labeling | 0.000 (0.000) | 0.000 (0.000) | +0.000 | +0.000 | 1.0000 | 1.0000 |  |
| distortion_mental_filtering | 0.000 (0.000) | 0.000 (0.000) | +0.000 | +0.000 | 1.0000 | 1.0000 |  |

## Descriptives -- r/BPD

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 238.675 | 194.959 | 176.000 | 200 |
| sentence_count | 13.940 | 11.082 | 11.000 | 200 |
| words_per_sentence | 18.657 | 13.746 | 16.555 | 200 |
| avg_word_length | 4.148 | 0.311 | 4.092 | 200 |
| type_token_ratio | 0.608 | 0.118 | 0.616 | 200 |
| mtld | 83.675 | 24.404 | 81.350 | 193 |
| flesch_reading_ease | 70.698 | 15.980 | 72.870 | 200 |
| fk_grade_level | 8.033 | 5.419 | 7.320 | 200 |
| rate_absolutist | 14.990 | 12.454 | 12.448 | 200 |
| rate_pronoun_1st_singular | 109.200 | 39.201 | 111.111 | 200 |
| rate_pronoun_1st_plural | 3.685 | 6.824 | 0.000 | 200 |
| rate_pronoun_2nd | 7.826 | 16.351 | 0.000 | 200 |
| rate_pronoun_3rd | 24.826 | 25.744 | 16.552 | 200 |
| rate_negative_emotion | 15.612 | 14.714 | 12.945 | 200 |
| rate_positive_emotion | 11.679 | 12.323 | 9.060 | 200 |
| rate_anxiety_words | 4.377 | 6.305 | 0.000 | 200 |
| rate_anger_words | 3.915 | 6.540 | 0.000 | 200 |
| rate_sadness_words | 6.415 | 8.831 | 3.977 | 200 |
| rate_cognitive_process | 26.356 | 14.872 | 24.601 | 200 |
| rate_tentative | 6.721 | 8.094 | 5.276 | 200 |
| rate_certainty | 14.039 | 11.824 | 12.072 | 200 |
| rate_negations | 26.878 | 15.489 | 24.936 | 200 |
| rate_social | 25.013 | 16.307 | 22.642 | 200 |
| rate_body_health | 11.654 | 15.703 | 7.080 | 200 |
| rate_death | 1.290 | 3.009 | 0.000 | 200 |
| rate_focus_past | 15.533 | 14.718 | 11.254 | 200 |
| rate_focus_present | 21.072 | 14.203 | 19.672 | 200 |
| rate_focus_future | 4.582 | 6.604 | 0.000 | 200 |
| rate_swear | 1.841 | 4.317 | 0.000 | 200 |
| distortion_catastrophizing | 0.048 | 0.436 | 0.000 | 200 |
| distortion_dichotomous_reasoning | 0.496 | 1.873 | 0.000 | 200 |
| distortion_disqualifying_positive | 0.018 | 0.180 | 0.000 | 200 |
| distortion_emotional_reasoning | 0.187 | 1.196 | 0.000 | 200 |
| distortion_fortune_telling | 0.119 | 1.014 | 0.000 | 200 |
| distortion_labeling | 0.000 | 0.000 | 0.000 | 200 |
| distortion_magnification | 0.146 | 0.758 | 0.000 | 200 |
| distortion_mental_filtering | 0.000 | 0.000 | 0.000 | 200 |
| distortion_mindreading | 0.000 | 0.000 | 0.000 | 200 |
| distortion_overgeneralizing | 0.124 | 0.887 | 0.000 | 200 |
| distortion_personalizing | 0.135 | 0.737 | 0.000 | 200 |
| distortion_should_statements | 0.177 | 0.993 | 0.000 | 200 |
| distortions_total | 1.451 | 3.247 | 0.000 | 200 |

## Descriptives -- r/autism

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 208.343 | 175.298 | 165.000 | 198 |
| sentence_count | 11.990 | 10.324 | 9.000 | 198 |
| words_per_sentence | 19.347 | 16.912 | 17.035 | 198 |
| avg_word_length | 4.284 | 0.378 | 4.252 | 198 |
| type_token_ratio | 0.636 | 0.120 | 0.630 | 198 |
| mtld | 90.922 | 28.178 | 86.580 | 178 |
| flesch_reading_ease | 66.095 | 18.983 | 68.780 | 198 |
| fk_grade_level | 8.847 | 6.591 | 7.965 | 198 |
| rate_absolutist | 12.400 | 12.762 | 9.780 | 198 |
| rate_pronoun_1st_singular | 91.855 | 42.713 | 97.261 | 198 |
| rate_pronoun_1st_plural | 2.993 | 7.201 | 0.000 | 198 |
| rate_pronoun_2nd | 10.033 | 17.957 | 0.000 | 198 |
| rate_pronoun_3rd | 15.728 | 19.569 | 9.509 | 198 |
| rate_negative_emotion | 9.852 | 12.538 | 6.354 | 198 |
| rate_positive_emotion | 7.960 | 11.167 | 4.950 | 198 |
| rate_anxiety_words | 4.335 | 8.208 | 0.000 | 198 |
| rate_anger_words | 2.463 | 6.176 | 0.000 | 198 |
| rate_sadness_words | 2.859 | 6.225 | 0.000 | 198 |
| rate_cognitive_process | 26.041 | 18.894 | 24.331 | 198 |
| rate_tentative | 6.248 | 7.835 | 3.546 | 198 |
| rate_certainty | 12.721 | 12.426 | 10.695 | 198 |
| rate_negations | 23.765 | 16.640 | 22.976 | 198 |
| rate_social | 24.773 | 22.562 | 21.396 | 198 |
| rate_body_health | 9.071 | 14.267 | 3.979 | 198 |
| rate_death | 0.534 | 3.153 | 0.000 | 198 |
| rate_focus_past | 12.439 | 14.387 | 9.829 | 198 |
| rate_focus_present | 22.551 | 17.457 | 19.282 | 198 |
| rate_focus_future | 3.315 | 6.153 | 0.000 | 198 |
| rate_swear | 0.616 | 1.838 | 0.000 | 198 |
| distortion_catastrophizing | 0.000 | 0.000 | 0.000 | 198 |
| distortion_dichotomous_reasoning | 0.612 | 2.516 | 0.000 | 198 |
| distortion_disqualifying_positive | 0.020 | 0.213 | 0.000 | 198 |
| distortion_emotional_reasoning | 0.026 | 0.229 | 0.000 | 198 |
| distortion_fortune_telling | 0.050 | 0.424 | 0.000 | 198 |
| distortion_labeling | 0.000 | 0.000 | 0.000 | 198 |
| distortion_magnification | 0.042 | 0.471 | 0.000 | 198 |
| distortion_mental_filtering | 0.000 | 0.000 | 0.000 | 198 |
| distortion_mindreading | 0.022 | 0.313 | 0.000 | 198 |
| distortion_overgeneralizing | 0.192 | 1.056 | 0.000 | 198 |
| distortion_personalizing | 0.056 | 0.487 | 0.000 | 198 |
| distortion_should_statements | 0.244 | 1.672 | 0.000 | 198 |
| distortions_total | 1.264 | 3.484 | 0.000 | 198 |

## Interpretation notes (group-level, descriptive)

- **rate_absolutist** -- Absolutist words (always, never, completely...). Al-Mosaiwi & Johnstone (2018) found ~50% higher rates in anxiety/depression forums and ~80% higher in suicidal-ideation forums vs. controls; a marker more specific to affective disorder than negative-emotion words themselves.
- **rate_pronoun_1st_singular** -- First-person singular pronouns ('I-talk'). Robust small-to-moderate correlate of depression and general negative emotionality (Rude et al. 2004; Edwards & Holtzman 2017 meta-analysis; Tackman et al. 2019). Reflects heightened self-focused attention.
- **distortions_total** -- Cognitive-distortion schemata (catastrophizing, overgeneralizing, labeling...). Bathina et al. (2021, Nature Human Behaviour) found individuals with depression express significantly more of these n-grams on social media. This tool uses an adapted subset of their published list.
- **rate_negative_emotion** -- Negative-emotion words. Classic affective marker; elevated rates predicted depression onset from Facebook language (Eichstaedt et al. 2018) and forum activity (De Choudhury et al. 2013).
- **rate_positive_emotion** -- Positive-emotion words. Typically reduced in depressed samples, though the negative-emotion effect is usually stronger.
- **mtld** -- Lexical diversity (MTLD; McCarthy & Jarvis 2010 -- robust to text length, unlike raw TTR). Reduced diversity is reported in depression and in formal-thought-disorder/psychosis-spectrum language.
- **rate_focus_past** -- Past temporal focus. Elevated past focus accompanies rumination and depressive cognition; reduced future focus accompanies hopelessness.
- **rate_tentative** -- Tentativeness vs. certainty. High certainty plus high absolutist use indexes rigid, black-and-white cognition; high tentativeness can index worry and intolerance of uncertainty in anxious samples.
- **rate_death** -- Death/self-harm language. Group-level frequency is a standard feature in suicidality-research corpora (O'Dea et al. 2015; Coppersmith et al. 2018). NOT an individual risk score.
- **rate_social** -- Social words. Lowered rates index social withdrawal; raised rates together with negative affect index interpersonal distress.
- **words_per_sentence** -- Sentence length / syntactic complexity. Reduced complexity appears in schizophrenia-spectrum and cognitive-impairment language research.

## Limitations & ethics

- Findings describe *language in a community*, not the mental state of any individual; subreddit membership is not a diagnosis.
- Posts are a convenience sample subject to self-selection, moderation policy, and platform norms; compare against a matched control subreddit rather than interpreting raw rates.
- Open exemplar lexicons approximate, but are not, LIWC2015; for publication consider licensed LIWC-22 or NRC EmoLex via --custom-lexicons, and report which dictionary was used.
- Each post is treated as an independent observation; users posting repeatedly violate independence (author hashes in the JSONL allow per-user aggregation as a robustness check).
- Use requires compliance with Reddit's Terms of Service and, for human-subjects research, IRB/ethics-board approval.
