# psychddit report -- r/BPD vs. r/autism

Generated: 2026-06-11 05:17 UTC  
Parameters: `{"limit": 300, "sort": "new", "time": "all", "comments": 0, "min_words": 10, "unit": "post", "boot": 1000, "vader": false, "custom_lexicons": null}`  
Documents analyzed: r/BPD n=300, r/autism n=297

## Methods

Post title + body (comment body for comments) were concatenated; markdown, URLs, code blocks and quoted text were removed. Tokens are lowercase alphabetic strings (apostrophes preserved). All `rate_*` and `distortion_*` features are occurrences per 1,000 tokens. MTLD/HD-D/MATTR reported only for documents with >= 50 tokens. Group tests: Mann-Whitney U (two-sided, tie-corrected), Cohen's d, Hedges' g, rank-biserial r (= Cliff's delta), Benjamini-Hochberg FDR across all features. Lexicon provenance and citations: lexicons.py.

## Clinical symptom-domain profile (r/BPD relative to r/autism)

DSM-5/RDoC-mapped domain lexicons; bar = Cohen's d (# = 0.125 d). `*` q<.05, `**` q<.01, `***` q<.001.

| Domain | r/BPD | r/autism | d | q | | effect |
|---|---|---|---|---|---|---|
| abandonment | 1.20 | 0.17 | +0.43 | <0.0001 | *** | `+###` |
| trauma_ptsd | 1.94 | 0.53 | +0.38 | <0.0001 | *** | `+###` |
| suicidality | 0.72 | 0.06 | +0.36 | <0.0001 | *** | `+###` |
| self_harm | 0.52 | 0.07 | +0.28 | 0.0001 | *** | `+##` |
| impulsivity | 0.34 | 0.04 | +0.26 | 0.0121 | * | `+##` |
| emptiness | 0.85 | 0.08 | +0.24 | 0.0029 | ** | `+##` |
| identity_disturbance | 0.26 | 0.02 | +0.24 | 0.0088 | ** | `+##` |
| worthlessness_guilt | 1.08 | 0.41 | +0.23 | 0.0056 | ** | `+##` |
| mania_activation | 0.11 | 0.00 | +0.20 | 0.0227 | * | `+##` |
| worry_rumination | 0.78 | 0.27 | +0.18 | 0.0122 | * | `+#` |
| paranoia_persecution | 0.42 | 0.09 | +0.17 | 0.0456 | * | `+#` |
| substance_use | 0.62 | 0.21 | +0.16 | 0.0029 | ** | `+#` |
| dissociation | 0.40 | 0.11 | +0.14 | 0.0545 |  | `+#` |
| thwarted_belonging | 0.36 | 0.20 | +0.13 | 0.2573 |  | `+#` |
| irritability | 0.11 | 0.03 | +0.11 | 0.3754 |  | `+#` |
| anhedonia | 0.08 | 0.04 | +0.06 | 0.4124 |  | `+` |
| appetite_eating | 0.09 | 0.05 | +0.06 | 0.4124 |  | `+` |
| concentration | 0.08 | 0.04 | +0.05 | 1.0000 |  | `+` |
| emotional_dysregulation | 0.80 | 0.62 | +0.04 | 0.6197 |  | `+` |
| obsessions_compulsions | 0.11 | 0.08 | +0.04 | 0.6710 |  | `+` |
| hopelessness | 0.36 | 0.43 | -0.03 | 0.2481 |  | `-` |
| psychomotor_restless | 0.05 | 0.07 | -0.03 | 0.8040 |  | `-` |
| burdensomeness | 0.08 | 0.12 | -0.06 | 0.6199 |  | `-` |
| panic_somatic | 0.15 | 0.24 | -0.06 | 0.4124 |  | `-` |
| fatigue_energy | 0.66 | 1.06 | -0.13 | 0.6710 |  | `-#` |
| sleep_disturbance | 0.07 | 0.43 | -0.17 | 0.3410 |  | `-#` |

## Key markers -- effect sizes with bootstrap 95% CIs

| Marker | r/BPD mean | r/autism mean | diff [95% CI] | g | q |
|---|---|---|---|---|---|
| rate_pronoun_1st_singular | 109.382 | 94.192 | +15.190 [+9.179, +21.514] | +0.373 | <0.0001*** |
| rate_absolutist | 14.677 | 12.368 | +2.309 [+0.405, +4.202] | +0.189 | 0.0094** |
| rate_negative_emotion | 15.294 | 9.785 | +5.509 [+3.302, +7.494] | +0.420 | <0.0001*** |
| rate_positive_emotion | 11.061 | 8.276 | +2.785 [+0.978, +4.453] | +0.242 | 0.0002*** |
| distortions_total | 1.474 | 1.158 | +0.317 [-0.149, +0.792] | +0.099 | 0.0887 |
| rate_dx_hopelessness | 0.359 | 0.430 | -0.071 [-0.484, +0.306] | -0.031 | 0.2481 |
| rate_dx_suicidality | 0.721 | 0.057 | +0.664 [+0.366, +0.985] | +0.358 | <0.0001*** |
| rate_dx_emptiness | 0.847 | 0.079 | +0.769 [+0.333, +1.299] | +0.244 | 0.0029** |
| rate_dx_worry_rumination | 0.776 | 0.271 | +0.504 [+0.121, +0.985] | +0.178 | 0.0122* |
| analytic_thinking | 3.447 | 6.986 | -3.539 [-4.680, -2.415] | -0.480 | <0.0001*** |
| mtld | 83.471 | 90.147 | -6.676 [-10.796, -2.636] | -0.266 | 0.0056** |
| negativity_index | 4.233 | 1.509 | +2.724 [-0.014, +5.576] | +0.159 | 0.0952 |

## Full comparison (per-document distributions)

Positive d = higher in r/BPD. Sorted by |d|.

| Feature | r/BPD mean (SD) | r/autism mean (SD) | d | g | r_rb | p | q | |
|---|---|---|---|---|---|---|---|---|
| rate_sadness_words | 6.172 (8.481) | 2.569 (5.534) | +0.503 | +0.502 | +0.297 | <0.0001 | <0.0001 | *** |
| analytic_thinking | 3.447 (6.151) | 6.986 (8.399) | -0.481 | -0.480 | -0.276 | <0.0001 | <0.0001 | *** |
| coleman_liau | 6.431 (1.925) | 7.410 (2.183) | -0.476 | -0.475 | -0.293 | <0.0001 | <0.0001 | *** |
| avg_word_length | 4.104 (0.308) | 4.266 (0.376) | -0.471 | -0.470 | -0.290 | <0.0001 | <0.0001 | *** |
| rate_articles | 36.561 (16.824) | 45.840 (24.304) | -0.444 | -0.444 | -0.238 | <0.0001 | <0.0001 | *** |
| rate_dx_abandonment | 1.196 (3.185) | 0.172 (1.040) | +0.431 | +0.431 | +0.171 | <0.0001 | <0.0001 | *** |
| rate_negative_emotion | 15.294 (13.986) | 9.785 (12.149) | +0.420 | +0.420 | +0.284 | <0.0001 | <0.0001 | *** |
| rate_long_words | 152.399 (46.230) | 172.808 (53.817) | -0.407 | -0.406 | -0.243 | <0.0001 | <0.0001 | *** |
| rate_swear | 1.822 (4.291) | 0.574 (1.755) | +0.380 | +0.379 | +0.117 | 0.0002 | 0.0012 | ** |
| rate_dx_trauma_ptsd | 1.939 (4.313) | 0.528 (3.114) | +0.375 | +0.374 | +0.182 | <0.0001 | <0.0001 | *** |
| rate_pronoun_1st_singular | 109.382 (39.918) | 94.192 (41.371) | +0.374 | +0.373 | +0.223 | <0.0001 | <0.0001 | *** |
| rate_pronoun_3rd | 25.230 (25.660) | 16.535 (21.111) | +0.370 | +0.369 | +0.209 | <0.0001 | <0.0001 | *** |
| rate_dx_suicidality | 0.721 (2.543) | 0.057 (0.590) | +0.359 | +0.358 | +0.103 | <0.0001 | <0.0001 | *** |
| flesch_reading_ease | 70.855 (15.101) | 65.867 (16.879) | +0.312 | +0.311 | +0.251 | <0.0001 | <0.0001 | *** |
| mattr_50 | 0.799 (0.039) | 0.811 (0.040) | -0.301 | -0.301 | -0.173 | 0.0004 | 0.0021 | ** |
| rate_dx_self_harm | 0.517 (2.078) | 0.075 (0.789) | +0.281 | +0.280 | +0.076 | <0.0001 | 0.0001 | *** |
| mtld | 83.471 (24.140) | 90.147 (26.004) | -0.267 | -0.266 | -0.156 | 0.0014 | 0.0056 | ** |
| rate_dx_impulsivity | 0.337 (1.566) | 0.041 (0.391) | +0.259 | +0.258 | +0.044 | 0.0039 | 0.0121 | * |
| rate_negations | 27.320 (15.940) | 23.122 (16.571) | +0.258 | +0.258 | +0.150 | 0.0015 | 0.0057 | ** |
| rate_dx_emptiness | 0.847 (4.401) | 0.079 (0.571) | +0.244 | +0.244 | +0.064 | 0.0006 | 0.0029 | ** |
| rate_positive_emotion | 11.061 (11.533) | 8.276 (11.490) | +0.242 | +0.242 | +0.194 | <0.0001 | 0.0002 | *** |
| rate_dx_identity_disturbance | 0.261 (1.387) | 0.022 (0.285) | +0.238 | +0.238 | +0.040 | 0.0025 | 0.0088 | ** |
| norm_entropy | 0.942 (0.025) | 0.948 (0.024) | -0.236 | -0.236 | -0.127 | 0.0074 | 0.0212 | * |
| rate_dx_worthlessness_guilt | 1.078 (3.381) | 0.410 (2.177) | +0.235 | +0.234 | +0.086 | 0.0014 | 0.0056 | ** |
| hdd_42 | 0.831 (0.034) | 0.839 (0.033) | -0.224 | -0.223 | -0.123 | 0.0124 | 0.0311 | * |
| rate_focus_future | 5.022 (6.844) | 3.528 (6.631) | +0.222 | +0.221 | +0.145 | 0.0009 | 0.0039 | ** |
| rate_questions | 10.088 (14.361) | 13.423 (17.454) | -0.209 | -0.209 | -0.139 | 0.0027 | 0.0094 | ** |
| type_token_ratio | 0.608 (0.118) | 0.632 (0.124) | -0.204 | -0.204 | -0.089 | 0.0591 | 0.1127 |  |
| smog | 10.197 (2.201) | 10.644 (2.230) | -0.202 | -0.202 | -0.155 | 0.0011 | 0.0045 | ** |
| rate_allcaps | 7.264 (15.988) | 4.397 (12.531) | +0.199 | +0.199 | +0.151 | 0.0003 | 0.0017 | ** |
| rate_dx_mania_activation | 0.113 (0.807) | 0.000 (0.000) | +0.198 | +0.198 | +0.023 | 0.0082 | 0.0227 | * |
| rate_absolutist | 14.677 (11.843) | 12.368 (12.507) | +0.190 | +0.189 | +0.140 | 0.0028 | 0.0094 | ** |
| rate_aux_verbs | 85.763 (24.841) | 80.628 (29.998) | +0.187 | +0.186 | +0.099 | 0.0373 | 0.0784 |  |
| distortion_personalizing | 0.170 (0.894) | 0.043 (0.410) | +0.183 | +0.183 | +0.033 | 0.0174 | 0.0406 | * |
| rate_dx_worry_rumination | 0.776 (3.777) | 0.271 (1.302) | +0.178 | +0.178 | +0.069 | 0.0040 | 0.0122 | * |
| rate_dx_sleep_disturbance | 0.071 (0.585) | 0.428 (2.912) | -0.170 | -0.170 | -0.018 | 0.2185 | 0.3410 |  |
| cohesion_adjacent_overlap | 0.031 (0.028) | 0.037 (0.044) | -0.167 | -0.167 | -0.011 | 0.8109 | 0.8437 |  |
| word_entropy | 6.355 (0.624) | 6.233 (0.829) | +0.166 | +0.165 | +0.057 | 0.2255 | 0.3467 |  |
| rate_dx_paranoia_persecution | 0.416 (2.624) | 0.094 (0.804) | +0.165 | +0.165 | +0.037 | 0.0199 | 0.0456 | * |
| fk_grade_level | 7.941 (4.843) | 8.794 (5.613) | -0.163 | -0.163 | -0.180 | 0.0001 | 0.0009 | *** |
| rate_dx_substance_use | 0.617 (2.824) | 0.212 (2.095) | +0.163 | +0.162 | +0.067 | 0.0006 | 0.0029 | ** |
| ari | 7.088 (6.148) | 8.166 (7.138) | -0.162 | -0.162 | -0.186 | <0.0001 | 0.0005 | *** |
| rate_body_health | 11.040 (14.544) | 8.799 (13.418) | +0.160 | +0.160 | +0.135 | 0.0034 | 0.0110 | * |
| negativity_index | 4.233 (17.593) | 1.509 (16.620) | +0.159 | +0.159 | +0.093 | 0.0471 | 0.0952 |  |
| repeated_bigram_prop | 0.069 (0.045) | 0.062 (0.039) | +0.157 | +0.157 | +0.060 | 0.2047 | 0.3243 |  |
| rate_anger_words | 3.682 (6.506) | 2.689 (6.095) | +0.157 | +0.157 | +0.110 | 0.0057 | 0.0169 | * |
| rate_focus_past | 15.960 (15.215) | 13.510 (16.318) | +0.155 | +0.155 | +0.118 | 0.0115 | 0.0297 | * |
| rate_emoji | 0.663 (2.852) | 1.238 (4.579) | -0.151 | -0.151 | -0.042 | 0.0832 | 0.1558 |  |
| rigidity_index | 22.043 (23.443) | 18.524 (25.230) | +0.145 | +0.144 | +0.119 | 0.0114 | 0.0297 | * |
| distortion_magnification | 0.170 (0.772) | 0.071 (0.587) | +0.144 | +0.144 | +0.036 | 0.0165 | 0.0405 | * |
| rate_dx_dissociation | 0.401 (2.752) | 0.112 (1.108) | +0.138 | +0.138 | +0.033 | 0.0243 | 0.0545 |  |
| sentence_count | 14.297 (11.717) | 12.700 (11.512) | +0.137 | +0.137 | +0.122 | 0.0098 | 0.0266 | * |
| rate_dx_fatigue_energy | 0.659 (2.306) | 1.062 (3.578) | -0.134 | -0.134 | -0.014 | 0.6002 | 0.6710 |  |
| gunning_fog | 11.003 (5.045) | 11.730 (5.831) | -0.133 | -0.133 | -0.148 | 0.0018 | 0.0065 | ** |
| rate_connective_additive | 2.275 (4.327) | 2.925 (5.538) | -0.131 | -0.131 | -0.037 | 0.3584 | 0.4558 |  |
| rate_dx_thwarted_belonging | 0.360 (1.350) | 0.202 (1.047) | +0.131 | +0.131 | +0.030 | 0.1523 | 0.2573 |  |
| rate_common_adverbs | 49.338 (21.638) | 46.288 (25.555) | +0.129 | +0.129 | +0.090 | 0.0574 | 0.1116 |  |
| rate_certainty | 14.121 (11.482) | 12.594 (12.344) | +0.128 | +0.128 | +0.098 | 0.0366 | 0.0784 |  |
| rate_conjunctions | 79.129 (24.210) | 76.085 (24.718) | +0.124 | +0.124 | +0.057 | 0.2291 | 0.3469 |  |
| sentence_initial_i | 0.351 (0.205) | 0.326 (0.214) | +0.123 | +0.123 | +0.062 | 0.1862 | 0.3045 |  |
| distortion_mindreading | 0.000 (0.000) | 0.035 (0.434) | -0.115 | -0.115 | -0.007 | 0.1549 | 0.2573 |  |
| distortion_catastrophizing | 0.032 (0.357) | 0.003 (0.056) | +0.112 | +0.111 | +0.007 | 0.3185 | 0.4124 |  |
| rate_dx_irritability | 0.107 (0.973) | 0.026 (0.406) | +0.109 | +0.109 | +0.010 | 0.2579 | 0.3754 |  |
| rate_pronoun_1st_plural | 3.860 (7.037) | 3.127 (7.731) | +0.099 | +0.099 | +0.083 | 0.0314 | 0.0688 |  |
| distortions_total | 1.474 (3.068) | 1.158 (3.312) | +0.099 | +0.099 | +0.071 | 0.0431 | 0.0887 |  |
| distortion_emotional_reasoning | 0.159 (1.099) | 0.064 (0.816) | +0.098 | +0.098 | +0.010 | 0.3652 | 0.4587 |  |
| distortion_fortune_telling | 0.097 (0.859) | 0.033 (0.346) | +0.097 | +0.097 | +0.010 | 0.3203 | 0.4124 |  |
| word_count | 241.050 (201.819) | 221.764 (201.990) | +0.096 | +0.095 | +0.080 | 0.0919 | 0.1689 |  |
| rate_death | 0.670 (2.270) | 0.447 (2.742) | +0.089 | +0.089 | +0.057 | 0.0169 | 0.0406 | * |
| distortion_labeling | 0.000 (0.000) | 0.012 (0.203) | -0.082 | -0.082 | -0.003 | 0.3149 | 0.4124 |  |
| i_we_ratio | 0.958 (0.095) | 0.949 (0.150) | +0.069 | +0.069 | -0.077 | 0.0489 | 0.0969 |  |
| rate_dx_anhedonia | 0.080 (0.606) | 0.044 (0.575) | +0.062 | +0.061 | +0.010 | 0.3192 | 0.4124 |  |
| rate_dx_panic_somatic | 0.149 (1.333) | 0.242 (1.689) | -0.061 | -0.061 | -0.014 | 0.3024 | 0.4124 |  |
| rate_dx_appetite_eating | 0.086 (0.619) | 0.050 (0.610) | +0.058 | +0.058 | +0.010 | 0.3181 | 0.4124 |  |
| rate_dx_burdensomeness | 0.076 (0.633) | 0.124 (0.983) | -0.058 | -0.058 | -0.007 | 0.5477 | 0.6199 |  |
| distortion_overgeneralizing | 0.129 (0.948) | 0.184 (1.024) | -0.057 | -0.056 | -0.017 | 0.2396 | 0.3577 |  |
| rate_connective_temporal | 10.312 (10.040) | 9.764 (10.503) | +0.053 | +0.053 | +0.048 | 0.3061 | 0.4124 |  |
| rate_connective_causal | 4.884 (5.705) | 4.570 (6.300) | +0.052 | +0.052 | +0.065 | 0.1479 | 0.2573 |  |
| rate_focus_present | 20.926 (14.361) | 21.744 (16.784) | -0.052 | -0.052 | -0.009 | 0.8432 | 0.8685 |  |
| rate_dx_concentration | 0.076 (0.963) | 0.038 (0.391) | +0.052 | +0.052 | -0.000 | 0.9934 | 1.0000 |  |
| distortion_disqualifying_positive | 0.024 (0.260) | 0.013 (0.174) | +0.051 | +0.051 | +0.003 | 0.6596 | 0.7228 |  |
| rate_pronoun_2nd | 8.433 (17.703) | 9.287 (16.553) | -0.050 | -0.050 | -0.062 | 0.1526 | 0.2573 |  |
| words_per_sentence | 18.373 (12.043) | 19.005 (14.419) | -0.048 | -0.047 | -0.036 | 0.4515 | 0.5408 |  |
| rate_connective_adversative | 11.494 (8.023) | 11.095 (8.633) | +0.048 | +0.048 | +0.036 | 0.4455 | 0.5398 |  |
| distortion_should_statements | 0.136 (0.844) | 0.189 (1.395) | -0.045 | -0.045 | -0.001 | 0.9722 | 0.9914 |  |
| rate_tentative | 6.754 (8.609) | 6.437 (8.123) | +0.038 | +0.038 | +0.032 | 0.4844 | 0.5670 |  |
| rate_dx_emotional_dysregulation | 0.799 (4.744) | 0.624 (4.604) | +0.037 | +0.037 | +0.013 | 0.5355 | 0.6197 |  |
| rate_dx_obsessions_compulsions | 0.114 (0.901) | 0.085 (0.702) | +0.035 | +0.035 | +0.006 | 0.6059 | 0.6710 |  |
| rate_dx_psychomotor_restless | 0.051 (0.410) | 0.069 (0.679) | -0.033 | -0.033 | +0.003 | 0.7572 | 0.8040 |  |
| rate_dx_hopelessness | 0.359 (1.441) | 0.430 (2.904) | -0.031 | -0.031 | +0.029 | 0.1397 | 0.2481 |  |
| rate_exclamations | 1.465 (5.952) | 1.634 (5.305) | -0.030 | -0.030 | -0.037 | 0.1895 | 0.3050 |  |
| rate_ellipses | 1.532 (4.942) | 1.382 (5.343) | +0.029 | +0.029 | +0.026 | 0.3877 | 0.4812 |  |
| rate_intensifiers | 14.091 (12.719) | 13.718 (13.112) | +0.029 | +0.029 | +0.028 | 0.5449 | 0.6199 |  |
| rate_anxiety_words | 4.309 (6.450) | 4.127 (7.578) | +0.026 | +0.026 | +0.068 | 0.1120 | 0.2023 |  |
| rate_impersonal_pronouns | 61.057 (23.245) | 60.415 (28.956) | +0.024 | +0.024 | +0.034 | 0.4758 | 0.5633 |  |
| distortion_dichotomous_reasoning | 0.558 (1.834) | 0.510 (2.213) | +0.023 | +0.023 | +0.026 | 0.3140 | 0.4124 |  |
| sd_sentence_length | 12.814 (15.634) | 13.155 (19.909) | -0.019 | -0.019 | +0.017 | 0.7226 | 0.7753 |  |
| self_other_ratio | 0.767 (0.204) | 0.771 (0.225) | -0.019 | -0.019 | -0.053 | 0.2600 | 0.3754 |  |
| rate_social | 24.375 (16.630) | 24.660 (22.442) | -0.014 | -0.014 | +0.053 | 0.2624 | 0.3754 |  |
| rate_prepositions | 110.503 (28.755) | 110.211 (31.330) | +0.010 | +0.010 | -0.013 | 0.7880 | 0.8283 |  |
| rate_cognitive_process | 27.263 (16.281) | 27.311 (19.696) | -0.003 | -0.003 | +0.037 | 0.4377 | 0.5367 |  |
| compression_ratio | 0.510 (0.054) | 0.510 (0.054) | +0.001 | +0.001 | +0.017 | 0.7216 | 0.7753 |  |
| distortion_mental_filtering | 0.000 (0.000) | 0.000 (0.000) | +0.000 | +0.000 | +0.000 | 1.0000 | 1.0000 |  |

## Distinctive vocabulary (data-driven; Monroe et al. 2008 weighted log-odds)

Rates are per 10,000 tokens. Hypothesis-generating: candidate markers not covered by the predefined lexicons.

### Unigrams -- over-represented in r/BPD

| term | z | r/BPD /10k | r/autism /10k |
|---|---|---|---|
| him | +11.16 | 52.41 | 14.73 |
| he | +9.79 | 65.55 | 28.09 |
| bpd | +8.84 | 40.10 | 0.61 |
| i | +7.50 | 590.75 | 500.88 |
| me | +6.82 | 164.42 | 120.70 |
| feel | +6.46 | 66.51 | 40.69 |
| relationship | +6.25 | 15.90 | 4.25 |
| again | +5.78 | 17.84 | 6.38 |
| was | +5.70 | 78.41 | 53.29 |
| partner | +5.49 | 10.51 | 2.13 |
| felt | +5.36 | 13.69 | 4.40 |
| myself | +4.78 | 34.02 | 20.34 |
| im | +4.40 | 18.94 | 9.72 |
| everything | +4.31 | 14.52 | 6.68 |
| and | +4.30 | 342.25 | 301.83 |
| leave | +4.26 | 8.57 | 2.73 |
| hurt | +4.19 | 9.13 | 3.19 |
| over | +4.14 | 19.50 | 10.63 |
| feelings | +4.05 | 8.16 | 2.73 |
| ended | +4.05 | 5.81 | 1.21 |
| we | +4.00 | 33.88 | 22.32 |
| away | +3.97 | 12.03 | 5.47 |
| he's | +3.95 | 13.69 | 6.68 |
| want | +3.93 | 43.70 | 30.67 |
| self | +3.87 | 9.40 | 3.80 |

### Unigrams -- over-represented in r/autism

| term | z | r/BPD /10k | r/autism /10k |
|---|---|---|---|
| autism | -9.55 | 2.49 | 26.27 |
| autistic | -7.99 | 0.55 | 27.18 |
| school | -6.72 | 2.63 | 14.27 |
| adhd | -5.76 | 0.97 | 9.57 |
| de | -5.53 | 0.69 | 8.96 |
| are | -5.26 | 21.02 | 36.29 |
| social | -5.17 | 3.04 | 10.78 |
| the | -4.95 | 182.81 | 220.00 |
| study | -4.90 | 0.41 | 7.44 |
| mom | -4.85 | 2.35 | 8.96 |
| sensory | -4.82 | 0.41 | 7.14 |
| different | -4.60 | 2.49 | 8.65 |
| issues | -4.45 | 3.46 | 9.87 |
| que | -4.30 | 0.55 | 5.31 |
| eu | -3.97 | 0.41 | 4.55 |
| experiences | -3.96 | 1.24 | 5.47 |
| kids | -3.91 | 0.14 | 6.38 |
| special | -3.89 | 0.55 | 4.40 |
| s | -3.88 | 1.24 | 5.31 |
| high | -3.81 | 2.07 | 6.53 |
| o | -3.77 | 0.41 | 4.10 |
| if | -3.71 | 39.83 | 53.44 |
| burnout | -3.70 | 0.41 | 3.95 |
| problem | -3.69 | 2.21 | 6.53 |
| looking | -3.65 | 3.04 | 7.74 |

### Bigrams -- over-represented in r/BPD

| term | z | r/BPD /10k | r/autism /10k |
|---|---|---|---|
| i feel | +6.21 | 35.69 | 17.84 |
| that he | +4.47 | 6.53 | 1.07 |
| my partner | +4.33 | 5.83 | 0.61 |
| bpd and | +4.30 | 6.53 | 0.31 |
| with bpd | +4.27 | 9.03 | 0.15 |
| him and | +4.05 | 5.14 | 0.46 |
| he was | +3.88 | 5.28 | 1.07 |
| do i | +3.78 | 9.72 | 4.12 |
| with him | +3.65 | 5.55 | 1.53 |
| don't want | +3.52 | 9.86 | 4.58 |
| him i | +3.47 | 4.30 | 0.92 |
| we were | +3.46 | 3.89 | 0.61 |
| feel like | +3.46 | 23.61 | 15.25 |
| in a | +3.43 | 14.44 | 8.08 |
| my mind | +3.35 | 4.58 | 1.22 |
| ended up | +3.31 | 3.61 | 0.61 |
| my boyfriend | +3.30 | 4.03 | 0.92 |
| i felt | +3.19 | 5.97 | 2.29 |
| me i | +3.14 | 14.58 | 8.69 |
| leave me | +3.09 | 3.05 | 0.46 |
| him to | +3.08 | 4.17 | 1.22 |
| want to | +3.07 | 32.49 | 23.64 |
| feel so | +3.06 | 6.67 | 2.90 |
| so hard | +3.00 | 3.33 | 0.76 |
| i can't | +2.99 | 17.50 | 11.29 |

### Bigrams -- over-represented in r/autism

| term | z | r/BPD /10k | r/autism /10k |
|---|---|---|---|
| my mom | -5.17 | 1.39 | 8.24 |
| anyone else | -3.89 | 3.89 | 9.46 |
| with autism | -3.43 | 0.14 | 4.27 |
| my autism | -3.32 | 0.28 | 3.20 |
| as a | -3.30 | 3.47 | 7.78 |
| sensory issues | -3.21 | 0.14 | 3.51 |
| at me | -3.00 | 2.22 | 5.49 |
| don't really | -2.90 | 0.83 | 3.20 |
| autistic and | -2.81 | 0.42 | 2.44 |
| my dad | -2.81 | 0.42 | 2.44 |
| at home | -2.81 | 0.42 | 2.44 |
| my sister | -2.80 | 0.28 | 2.29 |
| i struggle | -2.77 | 0.56 | 2.59 |
| of the | -2.76 | 11.94 | 17.69 |
| a kid | -2.71 | 0.69 | 2.75 |
| what are | -2.70 | 0.28 | 2.14 |
| if this | -2.67 | 1.11 | 3.36 |
| if i | -2.65 | 8.89 | 13.73 |
| did you | -2.57 | 0.42 | 2.14 |
| because it's | -2.57 | 0.42 | 2.14 |
| but not | -2.57 | 0.42 | 2.14 |
| that if | -2.52 | 0.83 | 2.75 |
| looking for | -2.52 | 1.94 | 4.42 |
| school and | -2.51 | 0.56 | 2.29 |
| is it | -2.48 | 1.67 | 3.97 |

## Circadian posting profile (UTC)

Night = 22:00-05:59 UTC. Between-group comparison only (poster timezones unknown).

- r/BPD night-posting share: **32.3%** (n=300)
- r/autism night-posting share: **40.1%** (n=297)
- Two-proportion test: p = 0.0491

## Author-level robustness check

Post-level significant features re-tested with the *author* (mean of their documents) as the unit of analysis. Effects that survive here are not driven by a few prolific posters.

| Feature | d (author level) | r_rb | p | n authors |
|---|---|---|---|---|
| rate_sadness_words | +0.501 | +0.301 | <0.0001 | 283 vs 281 |
| analytic_thinking | -0.519 | -0.286 | <0.0001 | 283 vs 281 |
| coleman_liau | -0.506 | -0.300 | <0.0001 | 283 vs 281 |
| avg_word_length | -0.498 | -0.292 | <0.0001 | 283 vs 281 |
| rate_articles | -0.444 | -0.238 | <0.0001 | 283 vs 281 |
| rate_dx_abandonment | +0.434 | +0.175 | <0.0001 | 283 vs 281 |
| rate_negative_emotion | +0.419 | +0.288 | <0.0001 | 283 vs 281 |
| rate_long_words | -0.439 | -0.256 | <0.0001 | 283 vs 281 |
| rate_swear | +0.383 | +0.123 | 0.0002 | 283 vs 281 |
| rate_dx_trauma_ptsd | +0.377 | +0.187 | <0.0001 | 283 vs 281 |
| rate_pronoun_1st_singular | +0.389 | +0.226 | <0.0001 | 283 vs 281 |
| rate_pronoun_3rd | +0.382 | +0.220 | <0.0001 | 283 vs 281 |
| rate_dx_suicidality | +0.363 | +0.109 | <0.0001 | 283 vs 281 |
| flesch_reading_ease | +0.354 | +0.259 | <0.0001 | 283 vs 281 |
| mattr_50 | -0.301 | -0.174 | 0.0005 | 276 vs 254 |

## Inter-marker Spearman correlations (r/BPD)

Convergent/discriminant validity of the markers within the target community.

| pair | rho |
|---|---|
| rate_pronoun_1st_singular ~ analytic_thinking | -0.393 |
| rate_pronoun_1st_singular ~ mtld | -0.326 |
| rate_absolutist ~ distortions_total | +0.298 |
| analytic_thinking ~ mtld | +0.286 |
| rate_pronoun_1st_singular ~ rate_negative_emotion | +0.277 |
| rate_negative_emotion ~ analytic_thinking | -0.230 |
| rate_absolutist ~ analytic_thinking | -0.223 |
| rate_pronoun_1st_singular ~ rate_dx_hopelessness | +0.217 |
| rate_pronoun_1st_singular ~ rate_absolutist | +0.173 |
| distortions_total ~ rate_dx_worry_rumination | +0.151 |
| rate_absolutist ~ rate_dx_hopelessness | +0.148 |
| rate_negative_emotion ~ rate_dx_hopelessness | +0.139 |
| rate_dx_hopelessness ~ analytic_thinking | -0.112 |
| rate_negative_emotion ~ rate_dx_emptiness | +0.109 |
| distortions_total ~ rate_dx_hopelessness | +0.102 |
| rate_dx_hopelessness ~ rate_dx_suicidality | +0.092 |
| rate_dx_emptiness ~ analytic_thinking | -0.083 |
| rate_pronoun_1st_singular ~ rate_dx_suicidality | +0.080 |
| rate_dx_emptiness ~ rate_dx_suicidality | +0.080 |
| rate_negative_emotion ~ distortions_total | +0.077 |
| rate_pronoun_1st_singular ~ distortions_total | +0.070 |
| rate_dx_hopelessness ~ mtld | -0.064 |
| rate_negative_emotion ~ rate_dx_suicidality | +0.057 |
| rate_absolutist ~ rate_negative_emotion | +0.053 |
| distortions_total ~ mtld | +0.047 |
| rate_dx_worry_rumination ~ rate_dx_emptiness | +0.045 |
| rate_dx_worry_rumination ~ mtld | +0.043 |
| rate_pronoun_1st_singular ~ rate_dx_worry_rumination | +0.041 |
| rate_absolutist ~ rate_dx_worry_rumination | +0.036 |
| rate_negative_emotion ~ rate_dx_worry_rumination | -0.030 |
| rate_dx_worry_rumination ~ rate_dx_suicidality | -0.027 |
| rate_dx_suicidality ~ analytic_thinking | +0.026 |
| distortions_total ~ rate_dx_suicidality | +0.024 |
| rate_absolutist ~ rate_dx_emptiness | +0.020 |
| rate_dx_worry_rumination ~ analytic_thinking | -0.018 |
| distortions_total ~ rate_dx_emptiness | -0.014 |
| rate_absolutist ~ rate_dx_suicidality | +0.011 |
| rate_dx_emptiness ~ mtld | -0.011 |
| rate_pronoun_1st_singular ~ rate_dx_emptiness | +0.010 |
| rate_absolutist ~ mtld | +0.010 |
| distortions_total ~ analytic_thinking | -0.010 |
| rate_negative_emotion ~ mtld | +0.009 |
| rate_dx_hopelessness ~ rate_dx_worry_rumination | +0.002 |
| rate_dx_suicidality ~ mtld | -0.002 |
| rate_dx_hopelessness ~ rate_dx_emptiness | -0.000 |

## Descriptives -- r/BPD

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 241.050 | 201.819 | 171.000 | 300 |
| sentence_count | 14.297 | 11.717 | 10.500 | 300 |
| words_per_sentence | 18.373 | 12.043 | 16.609 | 300 |
| sd_sentence_length | 12.814 | 15.634 | 9.993 | 300 |
| avg_word_length | 4.104 | 0.308 | 4.066 | 300 |
| rate_long_words | 152.399 | 46.230 | 145.435 | 300 |
| flesch_reading_ease | 70.855 | 15.101 | 73.065 | 300 |
| fk_grade_level | 7.941 | 4.843 | 7.300 | 300 |
| gunning_fog | 11.003 | 5.045 | 10.525 | 300 |
| smog | 10.197 | 2.201 | 9.980 | 300 |
| coleman_liau | 6.431 | 1.925 | 6.250 | 300 |
| ari | 7.088 | 6.148 | 6.365 | 300 |
| type_token_ratio | 0.608 | 0.118 | 0.623 | 300 |
| mattr_50 | 0.799 | 0.039 | 0.800 | 291 |
| mtld | 83.471 | 24.140 | 81.280 | 291 |
| hdd_42 | 0.831 | 0.034 | 0.835 | 291 |
| word_entropy | 6.355 | 0.624 | 6.405 | 300 |
| norm_entropy | 0.942 | 0.025 | 0.945 | 300 |
| compression_ratio | 0.510 | 0.054 | 0.507 | 300 |
| repeated_bigram_prop | 0.069 | 0.045 | 0.061 | 300 |
| rate_exclamations | 1.465 | 5.952 | 0.000 | 300 |
| rate_questions | 10.088 | 14.361 | 4.740 | 300 |
| rate_ellipses | 1.532 | 4.942 | 0.000 | 300 |
| rate_allcaps | 7.264 | 15.988 | 0.000 | 300 |
| rate_emoji | 0.663 | 2.852 | 0.000 | 300 |
| rate_articles | 36.561 | 16.824 | 33.914 | 300 |
| rate_prepositions | 110.503 | 28.755 | 109.576 | 300 |
| rate_aux_verbs | 85.763 | 24.841 | 84.123 | 300 |
| rate_common_adverbs | 49.338 | 21.638 | 48.673 | 300 |
| rate_conjunctions | 79.129 | 24.210 | 78.796 | 300 |
| rate_impersonal_pronouns | 61.057 | 23.245 | 58.561 | 300 |
| rate_intensifiers | 14.091 | 12.719 | 12.346 | 300 |
| analytic_thinking | 3.447 | 6.151 | 0.000 | 300 |
| i_we_ratio | 0.958 | 0.095 | 1.000 | 292 |
| self_other_ratio | 0.767 | 0.204 | 0.803 | 296 |
| sentence_initial_i | 0.351 | 0.205 | 0.333 | 300 |
| cohesion_adjacent_overlap | 0.031 | 0.028 | 0.023 | 300 |
| rate_connective_causal | 4.884 | 5.705 | 3.575 | 300 |
| rate_connective_adversative | 11.494 | 8.023 | 11.195 | 300 |
| rate_connective_temporal | 10.312 | 10.040 | 8.493 | 300 |
| rate_connective_additive | 2.275 | 4.327 | 0.000 | 300 |
| rate_absolutist | 14.677 | 11.843 | 12.371 | 300 |
| rate_pronoun_1st_singular | 109.382 | 39.918 | 112.653 | 300 |
| rate_pronoun_1st_plural | 3.860 | 7.037 | 0.000 | 300 |
| rate_pronoun_2nd | 8.433 | 17.703 | 0.000 | 300 |
| rate_pronoun_3rd | 25.230 | 25.660 | 17.414 | 300 |
| rate_negative_emotion | 15.294 | 13.986 | 13.136 | 300 |
| rate_positive_emotion | 11.061 | 11.533 | 8.993 | 300 |
| rate_anxiety_words | 4.309 | 6.450 | 0.000 | 300 |
| rate_anger_words | 3.682 | 6.506 | 0.000 | 300 |
| rate_sadness_words | 6.172 | 8.481 | 3.752 | 300 |
| rate_cognitive_process | 27.263 | 16.281 | 25.157 | 300 |
| rate_tentative | 6.754 | 8.609 | 4.814 | 300 |
| rate_certainty | 14.121 | 11.482 | 12.369 | 300 |
| rate_negations | 27.320 | 15.940 | 25.254 | 300 |
| rate_social | 24.375 | 16.630 | 21.855 | 300 |
| rate_body_health | 11.040 | 14.544 | 6.957 | 300 |
| rate_death | 0.670 | 2.270 | 0.000 | 300 |
| rate_focus_past | 15.960 | 15.215 | 12.049 | 300 |
| rate_focus_present | 20.926 | 14.361 | 19.003 | 300 |
| rate_focus_future | 5.022 | 6.844 | 1.870 | 300 |
| rate_swear | 1.822 | 4.291 | 0.000 | 300 |
| rate_dx_anhedonia | 0.080 | 0.606 | 0.000 | 300 |
| rate_dx_hopelessness | 0.359 | 1.441 | 0.000 | 300 |
| rate_dx_worthlessness_guilt | 1.078 | 3.381 | 0.000 | 300 |
| rate_dx_fatigue_energy | 0.659 | 2.306 | 0.000 | 300 |
| rate_dx_sleep_disturbance | 0.071 | 0.585 | 0.000 | 300 |
| rate_dx_appetite_eating | 0.086 | 0.619 | 0.000 | 300 |
| rate_dx_concentration | 0.076 | 0.963 | 0.000 | 300 |
| rate_dx_psychomotor_restless | 0.051 | 0.410 | 0.000 | 300 |
| rate_dx_irritability | 0.107 | 0.973 | 0.000 | 300 |
| rate_dx_panic_somatic | 0.149 | 1.333 | 0.000 | 300 |
| rate_dx_worry_rumination | 0.776 | 3.777 | 0.000 | 300 |
| rate_dx_emptiness | 0.847 | 4.401 | 0.000 | 300 |
| rate_dx_identity_disturbance | 0.261 | 1.387 | 0.000 | 300 |
| rate_dx_abandonment | 1.196 | 3.185 | 0.000 | 300 |
| rate_dx_dissociation | 0.401 | 2.752 | 0.000 | 300 |
| rate_dx_emotional_dysregulation | 0.799 | 4.744 | 0.000 | 300 |
| rate_dx_impulsivity | 0.337 | 1.566 | 0.000 | 300 |
| rate_dx_self_harm | 0.517 | 2.078 | 0.000 | 300 |
| rate_dx_suicidality | 0.721 | 2.543 | 0.000 | 300 |
| rate_dx_burdensomeness | 0.076 | 0.633 | 0.000 | 300 |
| rate_dx_thwarted_belonging | 0.360 | 1.350 | 0.000 | 300 |
| rate_dx_trauma_ptsd | 1.939 | 4.313 | 0.000 | 300 |
| rate_dx_paranoia_persecution | 0.416 | 2.624 | 0.000 | 300 |
| rate_dx_obsessions_compulsions | 0.114 | 0.901 | 0.000 | 300 |
| rate_dx_mania_activation | 0.113 | 0.807 | 0.000 | 300 |
| rate_dx_substance_use | 0.617 | 2.824 | 0.000 | 300 |
| distortion_catastrophizing | 0.032 | 0.357 | 0.000 | 300 |
| distortion_dichotomous_reasoning | 0.558 | 1.834 | 0.000 | 300 |
| distortion_disqualifying_positive | 0.024 | 0.260 | 0.000 | 300 |
| distortion_emotional_reasoning | 0.159 | 1.099 | 0.000 | 300 |
| distortion_fortune_telling | 0.097 | 0.859 | 0.000 | 300 |
| distortion_labeling | 0.000 | 0.000 | 0.000 | 300 |
| distortion_magnification | 0.170 | 0.772 | 0.000 | 300 |
| distortion_mental_filtering | 0.000 | 0.000 | 0.000 | 300 |
| distortion_mindreading | 0.000 | 0.000 | 0.000 | 300 |
| distortion_overgeneralizing | 0.129 | 0.948 | 0.000 | 300 |
| distortion_personalizing | 0.170 | 0.894 | 0.000 | 300 |
| distortion_should_statements | 0.136 | 0.844 | 0.000 | 300 |
| distortions_total | 1.474 | 3.068 | 0.000 | 300 |
| rigidity_index | 22.043 | 23.443 | 18.487 | 300 |
| negativity_index | 4.233 | 17.593 | 2.461 | 300 |

## Descriptives -- r/autism

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 221.764 | 201.990 | 170.000 | 297 |
| sentence_count | 12.700 | 11.512 | 9.000 | 297 |
| words_per_sentence | 19.005 | 14.419 | 17.000 | 297 |
| sd_sentence_length | 13.155 | 19.909 | 10.090 | 297 |
| avg_word_length | 4.266 | 0.376 | 4.215 | 297 |
| rate_long_words | 172.808 | 53.817 | 166.667 | 297 |
| flesch_reading_ease | 65.867 | 16.879 | 67.930 | 297 |
| fk_grade_level | 8.794 | 5.613 | 7.990 | 297 |
| gunning_fog | 11.730 | 5.831 | 11.110 | 297 |
| smog | 10.644 | 2.230 | 10.540 | 297 |
| coleman_liau | 7.410 | 2.183 | 7.270 | 297 |
| ari | 8.166 | 7.138 | 7.320 | 297 |
| type_token_ratio | 0.632 | 0.124 | 0.618 | 297 |
| mattr_50 | 0.811 | 0.040 | 0.811 | 266 |
| mtld | 90.147 | 26.004 | 87.435 | 266 |
| hdd_42 | 0.839 | 0.033 | 0.840 | 266 |
| word_entropy | 6.233 | 0.829 | 6.325 | 297 |
| norm_entropy | 0.948 | 0.024 | 0.950 | 297 |
| compression_ratio | 0.510 | 0.054 | 0.499 | 277 |
| repeated_bigram_prop | 0.062 | 0.039 | 0.060 | 297 |
| rate_exclamations | 1.634 | 5.305 | 0.000 | 297 |
| rate_questions | 13.423 | 17.454 | 7.752 | 297 |
| rate_ellipses | 1.382 | 5.343 | 0.000 | 297 |
| rate_allcaps | 4.397 | 12.531 | 0.000 | 297 |
| rate_emoji | 1.238 | 4.579 | 0.000 | 297 |
| rate_articles | 45.840 | 24.304 | 43.165 | 297 |
| rate_prepositions | 110.211 | 31.330 | 109.756 | 297 |
| rate_aux_verbs | 80.628 | 29.998 | 80.495 | 297 |
| rate_common_adverbs | 46.288 | 25.555 | 45.643 | 297 |
| rate_conjunctions | 76.085 | 24.718 | 75.949 | 297 |
| rate_impersonal_pronouns | 60.415 | 28.956 | 57.878 | 297 |
| rate_intensifiers | 13.718 | 13.112 | 11.299 | 297 |
| analytic_thinking | 6.986 | 8.399 | 3.890 | 297 |
| i_we_ratio | 0.949 | 0.150 | 1.000 | 292 |
| self_other_ratio | 0.771 | 0.225 | 0.846 | 296 |
| sentence_initial_i | 0.326 | 0.214 | 0.333 | 297 |
| cohesion_adjacent_overlap | 0.037 | 0.044 | 0.026 | 297 |
| rate_connective_causal | 4.570 | 6.300 | 1.473 | 297 |
| rate_connective_adversative | 11.095 | 8.633 | 10.000 | 297 |
| rate_connective_temporal | 9.764 | 10.503 | 8.639 | 297 |
| rate_connective_additive | 2.925 | 5.538 | 0.000 | 297 |
| rate_absolutist | 12.368 | 12.507 | 10.101 | 297 |
| rate_pronoun_1st_singular | 94.192 | 41.371 | 97.561 | 297 |
| rate_pronoun_1st_plural | 3.127 | 7.731 | 0.000 | 297 |
| rate_pronoun_2nd | 9.287 | 16.553 | 0.000 | 297 |
| rate_pronoun_3rd | 16.535 | 21.111 | 9.132 | 297 |
| rate_negative_emotion | 9.785 | 12.149 | 6.757 | 297 |
| rate_positive_emotion | 8.276 | 11.490 | 4.975 | 297 |
| rate_anxiety_words | 4.127 | 7.578 | 0.000 | 297 |
| rate_anger_words | 2.689 | 6.095 | 0.000 | 297 |
| rate_sadness_words | 2.569 | 5.534 | 0.000 | 297 |
| rate_cognitive_process | 27.311 | 19.696 | 24.823 | 297 |
| rate_tentative | 6.437 | 8.123 | 3.571 | 297 |
| rate_certainty | 12.594 | 12.344 | 10.695 | 297 |
| rate_negations | 23.122 | 16.571 | 22.222 | 297 |
| rate_social | 24.660 | 22.442 | 20.794 | 297 |
| rate_body_health | 8.799 | 13.418 | 4.149 | 297 |
| rate_death | 0.447 | 2.742 | 0.000 | 297 |
| rate_focus_past | 13.510 | 16.318 | 10.225 | 297 |
| rate_focus_present | 21.744 | 16.784 | 18.957 | 297 |
| rate_focus_future | 3.528 | 6.631 | 0.000 | 297 |
| rate_swear | 0.574 | 1.755 | 0.000 | 297 |
| rate_dx_anhedonia | 0.044 | 0.575 | 0.000 | 297 |
| rate_dx_hopelessness | 0.430 | 2.904 | 0.000 | 297 |
| rate_dx_worthlessness_guilt | 0.410 | 2.177 | 0.000 | 297 |
| rate_dx_fatigue_energy | 1.062 | 3.578 | 0.000 | 297 |
| rate_dx_sleep_disturbance | 0.428 | 2.912 | 0.000 | 297 |
| rate_dx_appetite_eating | 0.050 | 0.610 | 0.000 | 297 |
| rate_dx_concentration | 0.038 | 0.391 | 0.000 | 297 |
| rate_dx_psychomotor_restless | 0.069 | 0.679 | 0.000 | 297 |
| rate_dx_irritability | 0.026 | 0.406 | 0.000 | 297 |
| rate_dx_panic_somatic | 0.242 | 1.689 | 0.000 | 297 |
| rate_dx_worry_rumination | 0.271 | 1.302 | 0.000 | 297 |
| rate_dx_emptiness | 0.079 | 0.571 | 0.000 | 297 |
| rate_dx_identity_disturbance | 0.022 | 0.285 | 0.000 | 297 |
| rate_dx_abandonment | 0.172 | 1.040 | 0.000 | 297 |
| rate_dx_dissociation | 0.112 | 1.108 | 0.000 | 297 |
| rate_dx_emotional_dysregulation | 0.624 | 4.604 | 0.000 | 297 |
| rate_dx_impulsivity | 0.041 | 0.391 | 0.000 | 297 |
| rate_dx_self_harm | 0.075 | 0.789 | 0.000 | 297 |
| rate_dx_suicidality | 0.057 | 0.590 | 0.000 | 297 |
| rate_dx_burdensomeness | 0.124 | 0.983 | 0.000 | 297 |
| rate_dx_thwarted_belonging | 0.202 | 1.047 | 0.000 | 297 |
| rate_dx_trauma_ptsd | 0.528 | 3.114 | 0.000 | 297 |
| rate_dx_paranoia_persecution | 0.094 | 0.804 | 0.000 | 297 |
| rate_dx_obsessions_compulsions | 0.085 | 0.702 | 0.000 | 297 |
| rate_dx_mania_activation | 0.000 | 0.000 | 0.000 | 297 |
| rate_dx_substance_use | 0.212 | 2.095 | 0.000 | 297 |
| distortion_catastrophizing | 0.003 | 0.056 | 0.000 | 297 |
| distortion_dichotomous_reasoning | 0.510 | 2.213 | 0.000 | 297 |
| distortion_disqualifying_positive | 0.013 | 0.174 | 0.000 | 297 |
| distortion_emotional_reasoning | 0.064 | 0.816 | 0.000 | 297 |
| distortion_fortune_telling | 0.033 | 0.346 | 0.000 | 297 |
| distortion_labeling | 0.012 | 0.203 | 0.000 | 297 |
| distortion_magnification | 0.071 | 0.587 | 0.000 | 297 |
| distortion_mental_filtering | 0.000 | 0.000 | 0.000 | 297 |
| distortion_mindreading | 0.035 | 0.434 | 0.000 | 297 |
| distortion_overgeneralizing | 0.184 | 1.024 | 0.000 | 297 |
| distortion_personalizing | 0.043 | 0.410 | 0.000 | 297 |
| distortion_should_statements | 0.189 | 1.395 | 0.000 | 297 |
| distortions_total | 1.158 | 3.312 | 0.000 | 297 |
| rigidity_index | 18.524 | 25.230 | 14.286 | 297 |
| negativity_index | 1.509 | 16.620 | 0.000 | 297 |

## Interpretation notes (group-level, descriptive)

- **rate_absolutist** -- Absolutist words. Al-Mosaiwi & Johnstone (2018): ~50% higher in anxiety/depression forums, ~80% higher in suicidal-ideation forums; more specific to affective disorder than negative-emotion words.
- **rate_pronoun_1st_singular / i_we_ratio / self_other_ratio / sentence_initial_i** -- Self-focused attention ('I-talk'). Robust correlate of depression and negative emotionality (Rude et al. 2004; Edwards & Holtzman 2017; Tackman et al. 2019).
- **distortions_total / distortion_*** -- Cognitive-distortion schemata (Bathina et al. 2021, Nature Human Behaviour). Adapted subset of their published n-gram list, organised by the 12 CBT distortion types.
- **rate_dx_*** -- Clinical symptom-domain lexicons mapped to DSM-5 criteria / RDoC constructs (see lexicons.py for the per-domain mapping). Domain profiles support discriminant questions, e.g. whether a community shows the criterion pattern its diagnosis predicts (emptiness + abandonment + identity disturbance for BPD) vs. a neighboring disorder's pattern. Seed lexicons -- validate before publication.
- **analytic_thinking** -- Categorical-Dynamic Index rescaled 0-100 (Pennebaker et al. 2014). Low scores = narrative, experiential, here-and-now thinking; distressed writing is typically low-analytic.
- **mtld / mattr_50 / hdd_42 / word_entropy / compression_ratio / repeated_bigram_prop** -- Lexical diversity and repetitiveness. Reduced diversity and higher repetitiveness appear in depression and formal-thought-disorder research (McCarthy & Jarvis 2010 for the measures).
- **cohesion_adjacent_overlap / rate_connective_*** -- Discourse cohesion (Coh-Metrix tradition). Atypical cohesion and reduced causal connectives appear in psychosis-spectrum language; high overlap can also reflect perseverative focus.
- **rate_focus_past / rate_focus_future** -- Temporal orientation. Elevated past focus accompanies rumination; reduced future focus accompanies hopelessness (Eichstaedt et al. 2018).
- **rate_dx_suicidality / rate_dx_burdensomeness / rate_dx_thwarted_belonging** -- Joiner's interpersonal theory components plus ideation language (O'Dea et al. 2015; Coppersmith et al. 2018). GROUP-level only; never an individual risk score.
- **rigidity_index / negativity_index** -- Exploratory composites (this tool, not validated scales): absolutist+certainty-tentative; negative-positive emotion.
- **Distinctive vocabulary** -- Weighted log-odds, informative Dirichlet prior (Monroe et al. 2008). Data-driven: surfaces discriminating vocabulary beyond the predefined lexicons; treat as hypothesis-generating, not confirmatory.
- **night_share** -- Posting between 22:00-05:59 UTC. Night activity indexed sleep disturbance in De Choudhury et al. (2013). UTC caveat: valid between-group, not absolute.

## Limitations & ethics

- Findings describe *language in a community*, not the mental state of any individual; subreddit membership is not a diagnosis.
- Posts are a convenience sample shaped by self-selection, moderation, and platform norms; interpret against the matched control, not in absolute terms.
- Clinical-domain lexicons are content-valid seed lists, not validated instruments; inspect matched contexts (distinctive-vocabulary tables help) and refine via --custom-lexicons before publication. Affect categories approximate but are not LIWC2015.
- Default unit of analysis is the document; see the author-level robustness section (or rerun with --unit author) for the independence-respecting analysis. For publication, fit multilevel models on the per-document CSV (author and document identifiers included).
- The distinctive-vocabulary analysis is exploratory; confirm any candidate marker on a held-out sample before claiming it.
- Use requires compliance with Reddit's Terms of Service and, for human-subjects research, IRB/ethics-board approval.
