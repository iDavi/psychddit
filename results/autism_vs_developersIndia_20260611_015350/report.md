# psychddit report -- r/autism vs. r/developersIndia

Generated: 2026-06-11 04:54 UTC  
Parameters: `{"limit": 300, "sort": "new", "time": "all", "comments": 0, "min_words": 10, "unit": "post", "boot": 1000, "vader": false, "custom_lexicons": null}`  
Documents analyzed: r/autism n=297, r/developersIndia n=300

## Methods

Post title + body (comment body for comments) were concatenated; markdown, URLs, code blocks and quoted text were removed. Tokens are lowercase alphabetic strings (apostrophes preserved). All `rate_*` and `distortion_*` features are occurrences per 1,000 tokens. MTLD/HD-D/MATTR reported only for documents with >= 50 tokens. Group tests: Mann-Whitney U (two-sided, tie-corrected), Cohen's d, Hedges' g, rank-biserial r (= Cliff's delta), Benjamini-Hochberg FDR across all features. Lexicon provenance and citations: lexicons.py.

## Clinical symptom-domain profile (r/autism relative to r/developersIndia)

DSM-5/RDoC-mapped domain lexicons; bar = Cohen's d (# = 0.125 d). `*` q<.05, `**` q<.01, `***` q<.001.

| Domain | r/autism | r/developersIndia | d | q | | effect |
|---|---|---|---|---|---|---|
| fatigue_energy | 1.06 | 0.13 | +0.36 | <0.0001 | *** | `+###` |
| worthlessness_guilt | 0.41 | 0.00 | +0.27 | <0.0001 | *** | `+##` |
| trauma_ptsd | 0.53 | 0.05 | +0.21 | 0.0001 | *** | `+##` |
| sleep_disturbance | 0.43 | 0.03 | +0.19 | 0.0119 | * | `+##` |
| emotional_dysregulation | 0.62 | 0.02 | +0.18 | 0.0002 | *** | `+#` |
| panic_somatic | 0.24 | 0.03 | +0.17 | 0.0324 | * | `+#` |
| thwarted_belonging | 0.20 | 0.06 | +0.17 | 0.0158 | * | `+#` |
| emptiness | 0.08 | 0.01 | +0.17 | 0.0501 |  | `+#` |
| paranoia_persecution | 0.09 | 0.00 | +0.17 | 0.0243 | * | `+#` |
| burdensomeness | 0.12 | 0.01 | +0.16 | 0.0501 |  | `+#` |
| psychomotor_restless | 0.07 | 0.00 | +0.14 | 0.0637 |  | `+#` |
| obsessions_compulsions | 0.08 | 0.01 | +0.14 | 0.0766 |  | `+#` |
| suicidality | 0.06 | 0.00 | +0.14 | 0.1033 |  | `+#` |
| impulsivity | 0.03 | 0.00 | +0.12 | 0.1033 |  | `+#` |
| dissociation | 0.11 | 0.02 | +0.12 | 0.1241 |  | `+#` |
| appetite_eating | 0.05 | 0.00 | +0.12 | 0.1033 |  | `+#` |
| identity_disturbance | 0.02 | 0.00 | +0.11 | 0.1855 |  | `+#` |
| worry_rumination | 0.27 | 0.14 | +0.11 | 0.0409 | * | `+#` |
| substance_use | 0.21 | 0.05 | +0.10 | 0.0761 |  | `+#` |
| self_harm | 0.07 | 0.02 | +0.10 | 0.3487 |  | `+#` |
| irritability | 0.03 | 0.00 | +0.09 | 0.1855 |  | `+#` |
| hopelessness | 0.43 | 0.25 | +0.07 | 0.0566 |  | `+#` |
| anhedonia | 0.04 | 0.02 | +0.04 | 0.3487 |  | `+` |
| abandonment | 0.17 | 0.14 | +0.02 | 0.0888 |  | `+` |
| mania_activation | 0.00 | 0.00 | +0.00 | 1.0000 |  | `+` |
| concentration | 0.04 | 0.04 | -0.00 | 0.6807 |  | `-` |

## Key markers -- effect sizes with bootstrap 95% CIs

| Marker | r/autism mean | r/developersIndia mean | diff [95% CI] | g | q |
|---|---|---|---|---|---|
| rate_pronoun_1st_singular | 94.350 | 53.826 | +40.524 [+34.586, +46.754] | +1.065 | <0.0001*** |
| rate_absolutist | 12.288 | 8.010 | +4.278 [+2.471, +5.970] | +0.380 | <0.0001*** |
| rate_negative_emotion | 9.745 | 2.008 | +7.737 [+6.298, +9.123] | +0.819 | <0.0001*** |
| rate_positive_emotion | 8.209 | 9.726 | -1.516 [-3.561, +0.518] | -0.122 | 0.3464 |
| distortions_total | 1.144 | 0.095 | +1.049 [+0.681, +1.446] | +0.441 | <0.0001*** |
| rate_dx_hopelessness | 0.430 | 0.246 | +0.184 [-0.245, +0.638] | +0.069 | 0.0566 |
| rate_dx_suicidality | 0.057 | 0.000 | +0.057 [+0.000, +0.132] | +0.136 | 0.1033 |
| rate_dx_emptiness | 0.079 | 0.008 | +0.071 [+0.014, +0.148] | +0.170 | 0.0501 |
| rate_dx_worry_rumination | 0.271 | 0.142 | +0.130 [-0.061, +0.320] | +0.109 | 0.0409* |
| analytic_thinking | 6.918 | 16.468 | -9.551 [-11.042, -8.051] | -1.041 | <0.0001*** |
| mtld | 89.968 | 104.594 | -14.626 [-19.935, -9.643] | -0.481 | <0.0001*** |
| negativity_index | 1.536 | -7.717 | +9.253 [+6.538, +11.726] | +0.580 | <0.0001*** |

## Full comparison (per-document distributions)

Positive d = higher in r/autism. Sorted by |d|.

| Feature | r/autism mean (SD) | r/developersIndia mean (SD) | d | g | r_rb | p | q | |
|---|---|---|---|---|---|---|---|---|
| rate_pronoun_1st_singular | 94.350 (41.453) | 53.826 (34.270) | +1.066 | +1.065 | +0.551 | <0.0001 | <0.0001 | *** |
| analytic_thinking | 6.918 (8.369) | 16.468 (9.894) | -1.042 | -1.041 | -0.579 | <0.0001 | <0.0001 | *** |
| rate_social | 24.755 (22.613) | 9.114 (11.629) | +0.871 | +0.870 | +0.477 | <0.0001 | <0.0001 | *** |
| rate_negative_emotion | 9.745 (12.161) | 2.008 (5.534) | +0.820 | +0.819 | +0.452 | <0.0001 | <0.0001 | *** |
| rate_body_health | 8.772 (13.428) | 0.999 (3.311) | +0.797 | +0.796 | +0.469 | <0.0001 | <0.0001 | *** |
| norm_entropy | 0.948 (0.024) | 0.963 (0.017) | -0.750 | -0.749 | -0.388 | <0.0001 | <0.0001 | *** |
| sentence_initial_i | 0.326 (0.214) | 0.187 (0.169) | +0.722 | +0.721 | +0.397 | <0.0001 | <0.0001 | *** |
| avg_word_length | 4.266 (0.377) | 4.563 (0.460) | -0.706 | -0.705 | -0.396 | <0.0001 | <0.0001 | *** |
| rate_common_adverbs | 46.254 (25.714) | 29.791 (21.193) | +0.699 | +0.698 | +0.399 | <0.0001 | <0.0001 | *** |
| rate_long_words | 172.810 (53.827) | 216.068 (69.606) | -0.695 | -0.694 | -0.385 | <0.0001 | <0.0001 | *** |
| rate_conjunctions | 76.291 (25.431) | 58.952 (26.396) | +0.669 | +0.668 | +0.403 | <0.0001 | <0.0001 | *** |
| rate_pronoun_3rd | 16.453 (21.149) | 5.720 (11.347) | +0.633 | +0.633 | +0.358 | <0.0001 | <0.0001 | *** |
| rate_negations | 22.854 (16.548) | 13.266 (15.254) | +0.603 | +0.602 | +0.379 | <0.0001 | <0.0001 | *** |
| rate_intensifiers | 13.598 (13.106) | 6.863 (9.575) | +0.587 | +0.586 | +0.339 | <0.0001 | <0.0001 | *** |
| negativity_index | 1.536 (16.567) | -7.717 (15.298) | +0.580 | +0.580 | +0.370 | <0.0001 | <0.0001 | *** |
| rate_connective_causal | 4.645 (6.351) | 1.663 (3.757) | +0.572 | +0.571 | +0.302 | <0.0001 | <0.0001 | *** |
| type_token_ratio | 0.632 (0.123) | 0.698 (0.106) | -0.569 | -0.568 | -0.318 | <0.0001 | <0.0001 | *** |
| rate_anger_words | 2.662 (6.089) | 0.178 (1.375) | +0.564 | +0.563 | +0.260 | <0.0001 | <0.0001 | *** |
| rate_anxiety_words | 4.085 (7.566) | 0.959 (3.100) | +0.542 | +0.541 | +0.274 | <0.0001 | <0.0001 | *** |
| rate_allcaps | 4.397 (12.531) | 13.010 (19.773) | -0.520 | -0.519 | -0.291 | <0.0001 | <0.0001 | *** |
| coleman_liau | 7.410 (2.194) | 8.618 (2.594) | -0.502 | -0.502 | -0.280 | <0.0001 | <0.0001 | *** |
| mattr_50 | 0.811 (0.040) | 0.832 (0.046) | -0.499 | -0.498 | -0.303 | <0.0001 | <0.0001 | *** |
| rate_certainty | 12.595 (12.344) | 7.152 (9.425) | +0.496 | +0.495 | +0.294 | <0.0001 | <0.0001 | *** |
| rate_connective_adversative | 11.055 (8.669) | 6.780 (8.767) | +0.490 | +0.490 | +0.315 | <0.0001 | <0.0001 | *** |
| mtld | 89.968 (26.097) | 104.594 (34.252) | -0.482 | -0.481 | -0.254 | <0.0001 | <0.0001 | *** |
| rate_sadness_words | 2.598 (5.584) | 0.591 (2.270) | +0.472 | +0.471 | +0.246 | <0.0001 | <0.0001 | *** |
| distortions_total | 1.144 (3.308) | 0.095 (0.629) | +0.442 | +0.441 | +0.176 | <0.0001 | <0.0001 | *** |
| word_count | 220.815 (202.190) | 148.793 (115.013) | +0.438 | +0.438 | +0.219 | <0.0001 | <0.0001 | *** |
| rate_cognitive_process | 27.142 (19.219) | 19.035 (17.827) | +0.437 | +0.437 | +0.284 | <0.0001 | <0.0001 | *** |
| words_per_sentence | 18.994 (14.415) | 14.142 (6.698) | +0.432 | +0.432 | +0.413 | <0.0001 | <0.0001 | *** |
| rate_impersonal_pronouns | 60.540 (29.058) | 48.427 (27.185) | +0.431 | +0.430 | +0.273 | <0.0001 | <0.0001 | *** |
| rate_focus_present | 21.805 (16.799) | 29.689 (21.286) | -0.411 | -0.410 | -0.252 | <0.0001 | <0.0001 | *** |
| hdd_42 | 0.838 (0.034) | 0.853 (0.039) | -0.401 | -0.401 | -0.269 | <0.0001 | <0.0001 | *** |
| rate_absolutist | 12.288 (12.510) | 8.010 (9.798) | +0.381 | +0.380 | +0.220 | <0.0001 | <0.0001 | *** |
| rate_focus_future | 3.574 (6.655) | 7.032 (11.661) | -0.364 | -0.363 | -0.117 | 0.0061 | 0.0118 | * |
| rate_dx_fatigue_energy | 1.062 (3.578) | 0.134 (0.871) | +0.357 | +0.357 | +0.102 | <0.0001 | <0.0001 | *** |
| rate_connective_temporal | 9.955 (11.183) | 6.583 (8.889) | +0.334 | +0.334 | +0.199 | <0.0001 | <0.0001 | *** |
| rigidity_index | 18.568 (25.119) | 11.127 (19.737) | +0.330 | +0.329 | +0.185 | <0.0001 | 0.0002 | *** |
| compression_ratio | 0.510 (0.055) | 0.528 (0.051) | -0.326 | -0.326 | -0.205 | <0.0001 | <0.0001 | *** |
| rate_tentative | 6.314 (7.964) | 4.036 (6.925) | +0.305 | +0.305 | +0.202 | <0.0001 | <0.0001 | *** |
| distortion_dichotomous_reasoning | 0.510 (2.213) | 0.034 (0.272) | +0.303 | +0.303 | +0.082 | <0.0001 | <0.0001 | *** |
| sd_sentence_length | 13.178 (19.911) | 8.685 (7.544) | +0.299 | +0.299 | +0.387 | <0.0001 | <0.0001 | *** |
| rate_dx_worthlessness_guilt | 0.410 (2.177) | 0.000 (0.000) | +0.267 | +0.267 | +0.081 | <0.0001 | <0.0001 | *** |
| rate_aux_verbs | 80.544 (30.130) | 72.781 (30.959) | +0.254 | +0.254 | +0.145 | 0.0022 | 0.0043 | ** |
| rate_focus_past | 13.496 (16.327) | 9.841 (13.351) | +0.245 | +0.245 | +0.151 | 0.0010 | 0.0021 | ** |
| word_entropy | 6.228 (0.826) | 6.027 (0.876) | +0.237 | +0.236 | +0.129 | 0.0064 | 0.0119 | * |
| rate_swear | 0.574 (1.755) | 0.173 (1.762) | +0.228 | +0.228 | +0.107 | <0.0001 | <0.0001 | *** |
| rate_emoji | 1.258 (4.621) | 0.449 (2.104) | +0.226 | +0.226 | +0.056 | 0.0171 | 0.0304 | * |
| distortion_overgeneralizing | 0.184 (1.024) | 0.016 (0.284) | +0.224 | +0.224 | +0.037 | 0.0019 | 0.0039 | ** |
| rate_dx_trauma_ptsd | 0.528 (3.114) | 0.050 (0.551) | +0.215 | +0.214 | +0.067 | <0.0001 | 0.0001 | *** |
| rate_ellipses | 1.382 (5.343) | 0.478 (3.284) | +0.204 | +0.204 | +0.100 | <0.0001 | <0.0001 | *** |
| repeated_bigram_prop | 0.062 (0.039) | 0.054 (0.049) | +0.198 | +0.197 | +0.173 | 0.0003 | 0.0006 | *** |
| fk_grade_level | 8.788 (5.620) | 7.920 (2.872) | +0.195 | +0.195 | +0.106 | 0.0254 | 0.0416 | * |
| gunning_fog | 11.726 (5.834) | 10.816 (3.217) | +0.193 | +0.193 | +0.108 | 0.0228 | 0.0385 | * |
| rate_questions | 13.501 (17.766) | 17.308 (21.489) | -0.193 | -0.193 | -0.063 | 0.1797 | 0.2128 |  |
| rate_dx_sleep_disturbance | 0.428 (2.912) | 0.033 (0.447) | +0.190 | +0.190 | +0.034 | 0.0064 | 0.0119 | * |
| rate_dx_emotional_dysregulation | 0.624 (4.604) | 0.024 (0.289) | +0.185 | +0.184 | +0.061 | <0.0001 | 0.0002 | *** |
| ari | 8.160 (7.149) | 7.133 (3.488) | +0.183 | +0.183 | +0.098 | 0.0385 | 0.0591 |  |
| rate_pronoun_2nd | 9.380 (16.896) | 12.806 (20.652) | -0.182 | -0.181 | -0.081 | 0.0695 | 0.0929 |  |
| distortion_should_statements | 0.175 (1.377) | 0.000 (0.000) | +0.180 | +0.180 | +0.034 | 0.0014 | 0.0028 | ** |
| rate_dx_panic_somatic | 0.242 (1.689) | 0.028 (0.370) | +0.175 | +0.175 | +0.027 | 0.0186 | 0.0324 | * |
| rate_dx_thwarted_belonging | 0.202 (1.047) | 0.059 (0.530) | +0.172 | +0.172 | +0.041 | 0.0086 | 0.0158 | * |
| rate_dx_emptiness | 0.079 (0.571) | 0.008 (0.140) | +0.170 | +0.170 | +0.020 | 0.0316 | 0.0501 |  |
| rate_dx_paranoia_persecution | 0.094 (0.804) | 0.000 (0.000) | +0.167 | +0.166 | +0.020 | 0.0134 | 0.0243 | * |
| flesch_reading_ease | 65.890 (16.933) | 63.474 (13.179) | +0.159 | +0.159 | +0.154 | 0.0011 | 0.0023 | ** |
| rate_dx_burdensomeness | 0.124 (0.983) | 0.013 (0.219) | +0.157 | +0.157 | +0.020 | 0.0316 | 0.0501 |  |
| rate_articles | 45.544 (23.220) | 49.355 (27.271) | -0.150 | -0.150 | -0.110 | 0.0198 | 0.0340 | * |
| distortion_personalizing | 0.043 (0.410) | 0.000 (0.000) | +0.148 | +0.148 | +0.013 | 0.0439 | 0.0637 |  |
| rate_dx_psychomotor_restless | 0.069 (0.679) | 0.000 (0.000) | +0.145 | +0.145 | +0.013 | 0.0439 | 0.0637 |  |
| rate_dx_obsessions_compulsions | 0.085 (0.702) | 0.012 (0.215) | +0.140 | +0.140 | +0.017 | 0.0558 | 0.0766 |  |
| sentence_count | 12.667 (11.525) | 11.227 (9.002) | +0.139 | +0.139 | +0.037 | 0.4317 | 0.4632 |  |
| rate_death | 0.447 (2.742) | 0.155 (1.215) | +0.138 | +0.138 | +0.034 | 0.0489 | 0.0700 |  |
| rate_dx_suicidality | 0.057 (0.590) | 0.000 (0.000) | +0.137 | +0.136 | +0.010 | 0.0812 | 0.1033 |  |
| distortion_fortune_telling | 0.033 (0.346) | 0.000 (0.000) | +0.136 | +0.136 | +0.010 | 0.0812 | 0.1033 |  |
| self_other_ratio | 0.772 (0.226) | 0.740 (0.282) | +0.127 | +0.126 | +0.001 | 0.9794 | 0.9988 |  |
| rate_positive_emotion | 8.209 (11.317) | 9.726 (13.485) | -0.122 | -0.122 | -0.048 | 0.2993 | 0.3464 |  |
| rate_dx_impulsivity | 0.027 (0.317) | 0.000 (0.000) | +0.121 | +0.121 | +0.010 | 0.0812 | 0.1033 |  |
| rate_dx_dissociation | 0.112 (1.108) | 0.016 (0.275) | +0.119 | +0.119 | +0.013 | 0.0988 | 0.1241 |  |
| rate_dx_appetite_eating | 0.050 (0.610) | 0.000 (0.000) | +0.116 | +0.116 | +0.010 | 0.0812 | 0.1033 |  |
| distortion_mindreading | 0.035 (0.434) | 0.000 (0.000) | +0.115 | +0.115 | +0.007 | 0.1549 | 0.1855 |  |
| i_we_ratio | 0.949 (0.150) | 0.929 (0.202) | +0.113 | +0.113 | -0.047 | 0.1875 | 0.2195 |  |
| rate_dx_identity_disturbance | 0.022 (0.285) | 0.000 (0.000) | +0.111 | +0.111 | +0.007 | 0.1549 | 0.1855 |  |
| distortion_emotional_reasoning | 0.064 (0.816) | 0.000 (0.000) | +0.111 | +0.111 | +0.013 | 0.0439 | 0.0637 |  |
| rate_dx_worry_rumination | 0.271 (1.302) | 0.142 (1.059) | +0.109 | +0.109 | +0.037 | 0.0246 | 0.0409 | * |
| distortion_disqualifying_positive | 0.013 (0.174) | 0.000 (0.000) | +0.106 | +0.106 | +0.007 | 0.1549 | 0.1855 |  |
| cohesion_adjacent_overlap | 0.038 (0.045) | 0.045 (0.074) | -0.105 | -0.105 | -0.043 | 0.3620 | 0.3925 |  |
| rate_dx_substance_use | 0.212 (2.095) | 0.049 (0.707) | +0.104 | +0.104 | +0.020 | 0.0547 | 0.0761 |  |
| rate_dx_self_harm | 0.075 (0.789) | 0.015 (0.267) | +0.101 | +0.101 | +0.007 | 0.3088 | 0.3487 |  |
| rate_prepositions | 109.940 (31.286) | 113.007 (33.059) | -0.095 | -0.095 | -0.021 | 0.6643 | 0.6911 |  |
| rate_dx_irritability | 0.026 (0.406) | 0.000 (0.000) | +0.092 | +0.092 | +0.007 | 0.1549 | 0.1855 |  |
| distortion_catastrophizing | 0.003 (0.056) | 0.000 (0.000) | +0.082 | +0.082 | +0.003 | 0.3149 | 0.3487 |  |
| distortion_labeling | 0.012 (0.203) | 0.000 (0.000) | +0.082 | +0.082 | +0.003 | 0.3149 | 0.3487 |  |
| rate_exclamations | 1.774 (5.790) | 4.183 (43.265) | -0.078 | -0.078 | +0.027 | 0.3549 | 0.3888 |  |
| smog | 10.644 (2.233) | 10.485 (2.003) | +0.075 | +0.075 | +0.026 | 0.5799 | 0.6158 |  |
| rate_dx_hopelessness | 0.430 (2.904) | 0.246 (2.393) | +0.069 | +0.069 | +0.030 | 0.0363 | 0.0566 |  |
| distortion_magnification | 0.071 (0.587) | 0.045 (0.430) | +0.049 | +0.049 | +0.004 | 0.7224 | 0.7441 |  |
| rate_connective_additive | 2.883 (5.513) | 2.641 (5.803) | +0.043 | +0.043 | +0.080 | 0.0390 | 0.0591 |  |
| rate_dx_anhedonia | 0.044 (0.575) | 0.024 (0.415) | +0.040 | +0.040 | +0.007 | 0.3121 | 0.3487 |  |
| rate_dx_abandonment | 0.172 (1.040) | 0.140 (1.571) | +0.024 | +0.023 | +0.024 | 0.0655 | 0.0888 |  |
| rate_pronoun_1st_plural | 3.127 (7.731) | 3.138 (9.663) | -0.001 | -0.001 | +0.067 | 0.0546 | 0.0761 |  |
| rate_dx_concentration | 0.038 (0.391) | 0.038 (0.490) | -0.001 | -0.001 | +0.003 | 0.6477 | 0.6807 |  |
| rate_dx_mania_activation | 0.000 (0.000) | 0.000 (0.000) | +0.000 | +0.000 | +0.000 | 1.0000 | 1.0000 |  |
| distortion_mental_filtering | 0.000 (0.000) | 0.000 (0.000) | +0.000 | +0.000 | +0.000 | 1.0000 | 1.0000 |  |

## Distinctive vocabulary (data-driven; Monroe et al. 2008 weighted log-odds)

Rates are per 10,000 tokens. Hypothesis-generating: candidate markers not covered by the predefined lexicons.

### Unigrams -- over-represented in r/autism

| term | z | r/autism /10k | r/developersIndia /10k |
|---|---|---|---|
| i | +15.28 | 501.05 | 312.96 |
| me | +12.35 | 121.07 | 46.37 |
| feel | +8.71 | 41.02 | 10.08 |
| like | +8.60 | 78.68 | 36.29 |
| don't | +8.42 | 48.79 | 16.35 |
| my | +8.19 | 166.81 | 106.86 |
| because | +8.16 | 46.96 | 16.13 |
| just | +8.11 | 64.96 | 28.68 |
| he | +7.97 | 28.21 | 3.14 |
| she | +7.74 | 29.12 | 1.57 |
| that | +7.44 | 118.48 | 72.58 |
| when | +6.96 | 39.04 | 15.01 |
| her | +6.82 | 23.18 | 1.12 |
| people | +6.65 | 45.59 | 20.61 |
| being | +6.51 | 24.55 | 6.72 |
| but | +6.41 | 99.57 | 63.17 |
| i'm | +6.36 | 78.22 | 46.37 |
| myself | +6.33 | 20.13 | 4.26 |
| them | +6.31 | 29.12 | 10.31 |
| it's | +6.28 | 38.73 | 17.03 |
| always | +6.25 | 17.84 | 2.69 |
| life | +6.02 | 20.13 | 5.15 |
| really | +5.87 | 33.09 | 14.34 |
| so | +5.86 | 68.77 | 41.22 |
| can't | +5.76 | 17.08 | 3.81 |

### Unigrams -- over-represented in r/developersIndia

| term | z | r/autism /10k | r/developersIndia /10k |
|---|---|---|---|
| ai | -10.09 | 1.52 | 38.76 |
| experience | -8.54 | 5.95 | 28.45 |
| from | -7.79 | 24.70 | 54.44 |
| working | -7.69 | 3.96 | 21.73 |
| should | -7.39 | 5.79 | 23.52 |
| data | -7.21 | 1.07 | 17.92 |
| company | -7.15 | 0.30 | 33.38 |
| on | -7.10 | 53.52 | 89.83 |
| your | -6.79 | 11.59 | 30.69 |
| currently | -6.77 | 2.44 | 15.91 |
| months | -6.64 | 5.64 | 20.61 |
| tech | -6.57 | 0.91 | 14.79 |
| you | -6.44 | 46.81 | 77.51 |
| based | -6.22 | 1.68 | 12.99 |
| offer | -6.21 | 0.30 | 20.83 |
| internship | -5.98 | 0.61 | 12.99 |
| job | -5.96 | 8.84 | 23.52 |
| learning | -5.84 | 2.29 | 12.55 |
| project | -5.82 | 0.61 | 12.10 |
| resume | -5.81 | 0.46 | 13.44 |
| using | -5.78 | 1.98 | 11.87 |
| career | -5.69 | 1.52 | 10.98 |
| will | -5.60 | 13.42 | 29.12 |
| current | -5.55 | 1.68 | 10.75 |
| learn | -5.54 | 1.52 | 10.53 |

### Bigrams -- over-represented in r/autism

| term | z | r/autism /10k | r/developersIndia /10k |
|---|---|---|---|
| i don't | +7.46 | 35.38 | 10.83 |
| and i | +7.18 | 42.74 | 16.69 |
| that i | +5.97 | 24.81 | 8.34 |
| i feel | +5.78 | 17.92 | 4.29 |
| to be | +5.70 | 23.74 | 8.34 |
| feel like | +5.57 | 15.47 | 3.16 |
| i just | +5.23 | 16.54 | 4.74 |
| when i | +5.21 | 15.78 | 4.29 |
| me and | +4.95 | 11.18 | 0.90 |
| to me | +4.83 | 11.79 | 2.48 |
| i was | +4.80 | 28.03 | 13.76 |
| because i | +4.73 | 15.16 | 4.96 |
| i can't | +4.60 | 11.03 | 2.48 |
| but i | +4.60 | 26.96 | 13.53 |
| anyone else | +4.26 | 9.65 | 2.26 |
| so much | +4.26 | 8.12 | 0.90 |
| a lot | +4.25 | 17.31 | 7.44 |
| my life | +4.13 | 7.66 | 0.90 |
| me i | +4.06 | 8.73 | 2.03 |
| i'm not | +4.04 | 10.72 | 3.38 |
| don't know | +3.97 | 10.88 | 3.61 |
| i also | +3.96 | 7.81 | 1.58 |
| like i | +3.87 | 10.26 | 3.38 |
| of my | +3.83 | 13.48 | 5.64 |
| i didn't | +3.83 | 6.59 | 0.68 |

### Bigrams -- over-represented in r/developersIndia

| term | z | r/autism /10k | r/developersIndia /10k |
|---|---|---|---|
| should i | -6.90 | 1.07 | 16.24 |
| years of | -4.67 | 0.77 | 7.22 |
| looking for | -4.47 | 4.29 | 12.18 |
| you can | -4.21 | 2.14 | 8.12 |
| would you | -4.18 | 1.23 | 6.54 |
| to learn | -4.09 | 0.92 | 5.86 |
| who have | -3.97 | 0.77 | 5.41 |
| my current | -3.87 | 0.77 | 5.19 |
| the work | -3.85 | 0.61 | 4.96 |
| my resume | -3.84 | 0.15 | 6.77 |
| to switch | -3.72 | 0.31 | 4.74 |
| to build | -3.72 | 0.31 | 4.74 |
| from people | -3.60 | 0.46 | 4.29 |
| people who | -3.53 | 2.30 | 6.99 |
| would love | -3.52 | 1.07 | 4.96 |
| open source | -3.52 | 0.15 | 5.19 |
| from a | -3.49 | 1.38 | 5.41 |
| hi everyone | -3.49 | 1.38 | 5.41 |
| i'm currently | -3.39 | 0.31 | 3.83 |
| focus on | -3.28 | 0.92 | 4.29 |
| has anyone | -3.28 | 2.30 | 6.54 |
| would be | -3.25 | 5.21 | 10.83 |
| am a | -3.24 | 1.23 | 4.74 |
| if you | -3.24 | 4.44 | 9.70 |
| everyone i | -3.23 | 1.38 | 4.96 |

## Circadian posting profile (UTC)

Night = 22:00-05:59 UTC. Between-group comparison only (poster timezones unknown).

- r/autism night-posting share: **40.1%** (n=297)
- r/developersIndia night-posting share: **21.3%** (n=300)
- Two-proportion test: p = <0.0001

## Author-level robustness check

Post-level significant features re-tested with the *author* (mean of their documents) as the unit of analysis. Effects that survive here are not driven by a few prolific posters.

| Feature | d (author level) | r_rb | p | n authors |
|---|---|---|---|---|
| rate_pronoun_1st_singular | +1.090 | +0.559 | <0.0001 | 281 vs 295 |
| analytic_thinking | -1.040 | -0.580 | <0.0001 | 281 vs 295 |
| rate_social | +0.920 | +0.499 | <0.0001 | 281 vs 295 |
| rate_negative_emotion | +0.840 | +0.467 | <0.0001 | 281 vs 295 |
| rate_body_health | +0.833 | +0.496 | <0.0001 | 281 vs 295 |
| norm_entropy | -0.774 | -0.401 | <0.0001 | 281 vs 295 |
| sentence_initial_i | +0.734 | +0.404 | <0.0001 | 281 vs 295 |
| avg_word_length | -0.697 | -0.393 | <0.0001 | 281 vs 295 |
| rate_common_adverbs | +0.697 | +0.398 | <0.0001 | 281 vs 295 |
| rate_long_words | -0.684 | -0.379 | <0.0001 | 281 vs 295 |
| rate_conjunctions | +0.700 | +0.421 | <0.0001 | 281 vs 295 |
| rate_pronoun_3rd | +0.637 | +0.361 | <0.0001 | 281 vs 295 |
| rate_negations | +0.602 | +0.383 | <0.0001 | 281 vs 295 |
| rate_intensifiers | +0.601 | +0.348 | <0.0001 | 281 vs 295 |
| negativity_index | +0.603 | +0.368 | <0.0001 | 281 vs 295 |

## Inter-marker Spearman correlations (r/autism)

Convergent/discriminant validity of the markers within the target community.

| pair | rho |
|---|---|
| rate_pronoun_1st_singular ~ analytic_thinking | -0.502 |
| rate_pronoun_1st_singular ~ rate_negative_emotion | +0.362 |
| rate_pronoun_1st_singular ~ mtld | -0.334 |
| rate_negative_emotion ~ analytic_thinking | -0.323 |
| rate_absolutist ~ rate_negative_emotion | +0.242 |
| analytic_thinking ~ mtld | +0.241 |
| rate_absolutist ~ distortions_total | +0.237 |
| rate_absolutist ~ analytic_thinking | -0.215 |
| rate_dx_emptiness ~ rate_dx_suicidality | +0.208 |
| distortions_total ~ rate_dx_worry_rumination | +0.172 |
| rate_negative_emotion ~ rate_dx_emptiness | +0.166 |
| rate_pronoun_1st_singular ~ rate_absolutist | +0.162 |
| rate_absolutist ~ rate_dx_hopelessness | +0.149 |
| rate_negative_emotion ~ distortions_total | +0.144 |
| distortions_total ~ analytic_thinking | -0.140 |
| rate_dx_hopelessness ~ rate_dx_suicidality | +0.131 |
| rate_pronoun_1st_singular ~ distortions_total | +0.121 |
| rate_dx_worry_rumination ~ analytic_thinking | -0.121 |
| rate_negative_emotion ~ rate_dx_worry_rumination | +0.120 |
| rate_pronoun_1st_singular ~ rate_dx_suicidality | +0.116 |
| rate_absolutist ~ rate_dx_worry_rumination | +0.113 |
| rate_pronoun_1st_singular ~ rate_dx_worry_rumination | +0.098 |
| rate_negative_emotion ~ mtld | -0.090 |
| rate_absolutist ~ mtld | -0.080 |
| rate_dx_hopelessness ~ analytic_thinking | -0.073 |
| rate_dx_hopelessness ~ rate_dx_emptiness | +0.072 |
| rate_negative_emotion ~ rate_dx_suicidality | +0.070 |
| rate_dx_emptiness ~ analytic_thinking | -0.068 |
| rate_dx_emptiness ~ mtld | +0.064 |
| rate_pronoun_1st_singular ~ rate_dx_hopelessness | +0.054 |
| rate_pronoun_1st_singular ~ rate_dx_emptiness | +0.051 |
| distortions_total ~ rate_dx_suicidality | -0.050 |
| rate_dx_worry_rumination ~ rate_dx_emptiness | +0.050 |
| rate_dx_worry_rumination ~ mtld | +0.040 |
| distortions_total ~ rate_dx_hopelessness | +0.037 |
| rate_negative_emotion ~ rate_dx_hopelessness | +0.034 |
| distortions_total ~ mtld | -0.032 |
| rate_dx_worry_rumination ~ rate_dx_suicidality | -0.026 |
| rate_absolutist ~ rate_dx_emptiness | +0.022 |
| rate_dx_suicidality ~ analytic_thinking | -0.020 |
| rate_absolutist ~ rate_dx_suicidality | +0.018 |
| distortions_total ~ rate_dx_emptiness | +0.017 |
| rate_dx_hopelessness ~ mtld | +0.016 |
| rate_dx_suicidality ~ mtld | -0.005 |
| rate_dx_hopelessness ~ rate_dx_worry_rumination | +0.004 |

## Descriptives -- r/autism

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 220.815 | 202.190 | 168.000 | 297 |
| sentence_count | 12.667 | 11.525 | 9.000 | 297 |
| words_per_sentence | 18.994 | 14.415 | 16.833 | 297 |
| sd_sentence_length | 13.178 | 19.911 | 10.090 | 297 |
| avg_word_length | 4.266 | 0.377 | 4.215 | 297 |
| rate_long_words | 172.810 | 53.827 | 166.667 | 297 |
| flesch_reading_ease | 65.890 | 16.933 | 67.930 | 297 |
| fk_grade_level | 8.788 | 5.620 | 7.990 | 297 |
| gunning_fog | 11.726 | 5.834 | 11.100 | 297 |
| smog | 10.644 | 2.233 | 10.540 | 297 |
| coleman_liau | 7.410 | 2.194 | 7.270 | 297 |
| ari | 8.160 | 7.149 | 7.300 | 297 |
| type_token_ratio | 0.632 | 0.123 | 0.621 | 297 |
| mattr_50 | 0.811 | 0.040 | 0.811 | 266 |
| mtld | 89.968 | 26.097 | 87.125 | 266 |
| hdd_42 | 0.838 | 0.034 | 0.839 | 266 |
| word_entropy | 6.228 | 0.826 | 6.323 | 297 |
| norm_entropy | 0.948 | 0.024 | 0.950 | 297 |
| compression_ratio | 0.510 | 0.055 | 0.499 | 277 |
| repeated_bigram_prop | 0.062 | 0.039 | 0.060 | 297 |
| rate_exclamations | 1.774 | 5.790 | 0.000 | 297 |
| rate_questions | 13.501 | 17.766 | 7.752 | 297 |
| rate_ellipses | 1.382 | 5.343 | 0.000 | 297 |
| rate_allcaps | 4.397 | 12.531 | 0.000 | 297 |
| rate_emoji | 1.258 | 4.621 | 0.000 | 297 |
| rate_articles | 45.544 | 23.220 | 43.011 | 297 |
| rate_prepositions | 109.940 | 31.286 | 109.756 | 297 |
| rate_aux_verbs | 80.544 | 30.130 | 80.994 | 297 |
| rate_common_adverbs | 46.254 | 25.714 | 45.643 | 297 |
| rate_conjunctions | 76.291 | 25.431 | 75.949 | 297 |
| rate_impersonal_pronouns | 60.540 | 29.058 | 57.878 | 297 |
| rate_intensifiers | 13.598 | 13.106 | 11.299 | 297 |
| analytic_thinking | 6.918 | 8.369 | 3.870 | 297 |
| i_we_ratio | 0.949 | 0.150 | 1.000 | 292 |
| self_other_ratio | 0.772 | 0.226 | 0.846 | 296 |
| sentence_initial_i | 0.326 | 0.214 | 0.333 | 297 |
| cohesion_adjacent_overlap | 0.038 | 0.045 | 0.027 | 297 |
| rate_connective_causal | 4.645 | 6.351 | 1.890 | 297 |
| rate_connective_adversative | 11.055 | 8.669 | 10.000 | 297 |
| rate_connective_temporal | 9.955 | 11.183 | 8.639 | 297 |
| rate_connective_additive | 2.883 | 5.513 | 0.000 | 297 |
| rate_absolutist | 12.288 | 12.510 | 10.050 | 297 |
| rate_pronoun_1st_singular | 94.350 | 41.453 | 97.744 | 297 |
| rate_pronoun_1st_plural | 3.127 | 7.731 | 0.000 | 297 |
| rate_pronoun_2nd | 9.380 | 16.896 | 0.000 | 297 |
| rate_pronoun_3rd | 16.453 | 21.149 | 9.132 | 297 |
| rate_negative_emotion | 9.745 | 12.161 | 6.431 | 297 |
| rate_positive_emotion | 8.209 | 11.317 | 4.975 | 297 |
| rate_anxiety_words | 4.085 | 7.566 | 0.000 | 297 |
| rate_anger_words | 2.662 | 6.089 | 0.000 | 297 |
| rate_sadness_words | 2.598 | 5.584 | 0.000 | 297 |
| rate_cognitive_process | 27.142 | 19.219 | 24.823 | 297 |
| rate_tentative | 6.314 | 7.964 | 3.509 | 297 |
| rate_certainty | 12.595 | 12.344 | 10.695 | 297 |
| rate_negations | 22.854 | 16.548 | 22.222 | 297 |
| rate_social | 24.755 | 22.613 | 20.833 | 297 |
| rate_body_health | 8.772 | 13.428 | 4.098 | 297 |
| rate_death | 0.447 | 2.742 | 0.000 | 297 |
| rate_focus_past | 13.496 | 16.327 | 10.225 | 297 |
| rate_focus_present | 21.805 | 16.799 | 18.957 | 297 |
| rate_focus_future | 3.574 | 6.655 | 0.000 | 297 |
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
| rate_dx_impulsivity | 0.027 | 0.317 | 0.000 | 297 |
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
| distortion_should_statements | 0.175 | 1.377 | 0.000 | 297 |
| distortions_total | 1.144 | 3.308 | 0.000 | 297 |
| rigidity_index | 18.568 | 25.119 | 14.286 | 297 |
| negativity_index | 1.536 | 16.567 | 0.000 | 297 |

## Descriptives -- r/developersIndia

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 148.793 | 115.013 | 117.500 | 300 |
| sentence_count | 11.227 | 9.002 | 9.000 | 300 |
| words_per_sentence | 14.142 | 6.698 | 12.693 | 300 |
| sd_sentence_length | 8.685 | 7.544 | 7.071 | 300 |
| avg_word_length | 4.563 | 0.460 | 4.507 | 300 |
| rate_long_words | 216.068 | 69.606 | 203.579 | 300 |
| flesch_reading_ease | 63.474 | 13.179 | 64.080 | 300 |
| fk_grade_level | 7.920 | 2.872 | 7.700 | 300 |
| gunning_fog | 10.816 | 3.217 | 10.615 | 300 |
| smog | 10.485 | 2.003 | 10.410 | 300 |
| coleman_liau | 8.618 | 2.594 | 8.285 | 300 |
| ari | 7.133 | 3.488 | 6.760 | 300 |
| type_token_ratio | 0.698 | 0.106 | 0.694 | 300 |
| mattr_50 | 0.832 | 0.046 | 0.839 | 256 |
| mtld | 104.594 | 34.252 | 99.655 | 256 |
| hdd_42 | 0.853 | 0.039 | 0.859 | 256 |
| word_entropy | 6.027 | 0.876 | 6.133 | 300 |
| norm_entropy | 0.963 | 0.017 | 0.965 | 300 |
| compression_ratio | 0.528 | 0.051 | 0.524 | 279 |
| repeated_bigram_prop | 0.054 | 0.049 | 0.048 | 300 |
| rate_exclamations | 4.183 | 43.265 | 0.000 | 300 |
| rate_questions | 17.308 | 21.489 | 10.870 | 300 |
| rate_ellipses | 0.478 | 3.284 | 0.000 | 300 |
| rate_allcaps | 13.010 | 19.773 | 5.540 | 300 |
| rate_emoji | 0.449 | 2.104 | 0.000 | 300 |
| rate_articles | 49.355 | 27.271 | 49.697 | 300 |
| rate_prepositions | 113.007 | 33.059 | 110.257 | 300 |
| rate_aux_verbs | 72.781 | 30.959 | 73.171 | 300 |
| rate_common_adverbs | 29.791 | 21.193 | 27.778 | 300 |
| rate_conjunctions | 58.952 | 26.396 | 57.532 | 300 |
| rate_impersonal_pronouns | 48.427 | 27.185 | 44.944 | 300 |
| rate_intensifiers | 6.863 | 9.575 | 3.091 | 300 |
| analytic_thinking | 16.468 | 9.894 | 16.000 | 300 |
| i_we_ratio | 0.929 | 0.202 | 1.000 | 283 |
| self_other_ratio | 0.740 | 0.282 | 0.833 | 290 |
| sentence_initial_i | 0.187 | 0.169 | 0.167 | 300 |
| cohesion_adjacent_overlap | 0.045 | 0.074 | 0.028 | 297 |
| rate_connective_causal | 1.663 | 3.757 | 0.000 | 300 |
| rate_connective_adversative | 6.780 | 8.767 | 4.372 | 300 |
| rate_connective_temporal | 6.583 | 8.889 | 0.780 | 300 |
| rate_connective_additive | 2.641 | 5.803 | 0.000 | 300 |
| rate_absolutist | 8.010 | 9.798 | 5.333 | 300 |
| rate_pronoun_1st_singular | 53.826 | 34.270 | 52.632 | 300 |
| rate_pronoun_1st_plural | 3.138 | 9.663 | 0.000 | 300 |
| rate_pronoun_2nd | 12.806 | 20.652 | 4.059 | 300 |
| rate_pronoun_3rd | 5.720 | 11.347 | 0.000 | 300 |
| rate_negative_emotion | 2.008 | 5.534 | 0.000 | 300 |
| rate_positive_emotion | 9.726 | 13.485 | 5.236 | 300 |
| rate_anxiety_words | 0.959 | 3.100 | 0.000 | 300 |
| rate_anger_words | 0.178 | 1.375 | 0.000 | 300 |
| rate_sadness_words | 0.591 | 2.270 | 0.000 | 300 |
| rate_cognitive_process | 19.035 | 17.827 | 15.361 | 300 |
| rate_tentative | 4.036 | 6.925 | 0.000 | 300 |
| rate_certainty | 7.152 | 9.425 | 4.167 | 300 |
| rate_negations | 13.266 | 15.254 | 9.877 | 300 |
| rate_social | 9.114 | 11.629 | 5.715 | 300 |
| rate_body_health | 0.999 | 3.311 | 0.000 | 300 |
| rate_death | 0.155 | 1.215 | 0.000 | 300 |
| rate_focus_past | 9.841 | 13.351 | 5.739 | 300 |
| rate_focus_present | 29.689 | 21.286 | 28.622 | 300 |
| rate_focus_future | 7.032 | 11.661 | 0.000 | 300 |
| rate_swear | 0.173 | 1.762 | 0.000 | 300 |
| rate_dx_anhedonia | 0.024 | 0.415 | 0.000 | 300 |
| rate_dx_hopelessness | 0.246 | 2.393 | 0.000 | 300 |
| rate_dx_worthlessness_guilt | 0.000 | 0.000 | 0.000 | 300 |
| rate_dx_fatigue_energy | 0.134 | 0.871 | 0.000 | 300 |
| rate_dx_sleep_disturbance | 0.033 | 0.447 | 0.000 | 300 |
| rate_dx_appetite_eating | 0.000 | 0.000 | 0.000 | 300 |
| rate_dx_concentration | 0.038 | 0.490 | 0.000 | 300 |
| rate_dx_psychomotor_restless | 0.000 | 0.000 | 0.000 | 300 |
| rate_dx_irritability | 0.000 | 0.000 | 0.000 | 300 |
| rate_dx_panic_somatic | 0.028 | 0.370 | 0.000 | 300 |
| rate_dx_worry_rumination | 0.142 | 1.059 | 0.000 | 300 |
| rate_dx_emptiness | 0.008 | 0.140 | 0.000 | 300 |
| rate_dx_identity_disturbance | 0.000 | 0.000 | 0.000 | 300 |
| rate_dx_abandonment | 0.140 | 1.571 | 0.000 | 300 |
| rate_dx_dissociation | 0.016 | 0.275 | 0.000 | 300 |
| rate_dx_emotional_dysregulation | 0.024 | 0.289 | 0.000 | 300 |
| rate_dx_impulsivity | 0.000 | 0.000 | 0.000 | 300 |
| rate_dx_self_harm | 0.015 | 0.267 | 0.000 | 300 |
| rate_dx_suicidality | 0.000 | 0.000 | 0.000 | 300 |
| rate_dx_burdensomeness | 0.013 | 0.219 | 0.000 | 300 |
| rate_dx_thwarted_belonging | 0.059 | 0.530 | 0.000 | 300 |
| rate_dx_trauma_ptsd | 0.050 | 0.551 | 0.000 | 300 |
| rate_dx_paranoia_persecution | 0.000 | 0.000 | 0.000 | 300 |
| rate_dx_obsessions_compulsions | 0.012 | 0.215 | 0.000 | 300 |
| rate_dx_mania_activation | 0.000 | 0.000 | 0.000 | 300 |
| rate_dx_substance_use | 0.049 | 0.707 | 0.000 | 300 |
| distortion_catastrophizing | 0.000 | 0.000 | 0.000 | 300 |
| distortion_dichotomous_reasoning | 0.034 | 0.272 | 0.000 | 300 |
| distortion_disqualifying_positive | 0.000 | 0.000 | 0.000 | 300 |
| distortion_emotional_reasoning | 0.000 | 0.000 | 0.000 | 300 |
| distortion_fortune_telling | 0.000 | 0.000 | 0.000 | 300 |
| distortion_labeling | 0.000 | 0.000 | 0.000 | 300 |
| distortion_magnification | 0.045 | 0.430 | 0.000 | 300 |
| distortion_mental_filtering | 0.000 | 0.000 | 0.000 | 300 |
| distortion_mindreading | 0.000 | 0.000 | 0.000 | 300 |
| distortion_overgeneralizing | 0.016 | 0.284 | 0.000 | 300 |
| distortion_personalizing | 0.000 | 0.000 | 0.000 | 300 |
| distortion_should_statements | 0.000 | 0.000 | 0.000 | 300 |
| distortions_total | 0.095 | 0.629 | 0.000 | 300 |
| rigidity_index | 11.127 | 19.737 | 5.499 | 300 |
| negativity_index | -7.717 | 15.298 | -3.724 | 300 |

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
