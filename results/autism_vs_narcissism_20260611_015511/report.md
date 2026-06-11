# psychddit report -- r/autism vs. r/narcissism

Generated: 2026-06-11 04:55 UTC  
Parameters: `{"limit": 300, "sort": "new", "time": "all", "comments": 0, "min_words": 10, "unit": "post", "boot": 1000, "vader": false, "custom_lexicons": null}`  
Documents analyzed: r/autism n=297, r/narcissism n=277

## Methods

Post title + body (comment body for comments) were concatenated; markdown, URLs, code blocks and quoted text were removed. Tokens are lowercase alphabetic strings (apostrophes preserved). All `rate_*` and `distortion_*` features are occurrences per 1,000 tokens. MTLD/HD-D/MATTR reported only for documents with >= 50 tokens. Group tests: Mann-Whitney U (two-sided, tie-corrected), Cohen's d, Hedges' g, rank-biserial r (= Cliff's delta), Benjamini-Hochberg FDR across all features. Lexicon provenance and citations: lexicons.py.

## Clinical symptom-domain profile (r/autism relative to r/narcissism)

DSM-5/RDoC-mapped domain lexicons; bar = Cohen's d (# = 0.125 d). `*` q<.05, `**` q<.01, `***` q<.001.

| Domain | r/autism | r/narcissism | d | q | | effect |
|---|---|---|---|---|---|---|
| fatigue_energy | 1.06 | 0.10 | +0.37 | 0.0009 | *** | `+###` |
| sleep_disturbance | 0.43 | 0.01 | +0.20 | 0.0154 | * | `+##` |
| panic_somatic | 0.24 | 0.00 | +0.20 | 0.0323 | * | `+##` |
| emotional_dysregulation | 0.62 | 0.11 | +0.15 | 0.1024 |  | `+#` |
| hopelessness | 0.43 | 0.13 | +0.14 | 0.7643 |  | `+#` |
| psychomotor_restless | 0.07 | 0.01 | +0.13 | 0.3713 |  | `+#` |
| dissociation | 0.11 | 0.02 | +0.12 | 0.6838 |  | `+#` |
| appetite_eating | 0.05 | 0.00 | +0.10 | 0.5458 |  | `+#` |
| thwarted_belonging | 0.20 | 0.12 | +0.09 | 0.5378 |  | `+#` |
| burdensomeness | 0.12 | 0.05 | +0.09 | 0.7643 |  | `+#` |
| anhedonia | 0.04 | 0.01 | +0.08 | 0.9592 |  | `+#` |
| concentration | 0.04 | 0.01 | +0.07 | 0.5458 |  | `+#` |
| worry_rumination | 0.27 | 0.22 | +0.04 | 0.6204 |  | `+` |
| suicidality | 0.06 | 0.07 | -0.02 | 0.6062 |  | `-` |
| substance_use | 0.21 | 0.33 | -0.06 | 0.0318 | * | `-` |
| self_harm | 0.07 | 0.17 | -0.08 | 0.4614 |  | `-#` |
| abandonment | 0.17 | 0.27 | -0.09 | 0.1694 |  | `-#` |
| irritability | 0.03 | 0.13 | -0.10 | 0.1301 |  | `-#` |
| paranoia_persecution | 0.09 | 0.22 | -0.11 | 0.2536 |  | `-#` |
| obsessions_compulsions | 0.08 | 0.25 | -0.14 | 0.2497 |  | `-#` |
| emptiness | 0.08 | 0.42 | -0.16 | 0.2001 |  | `-#` |
| impulsivity | 0.03 | 0.15 | -0.16 | 0.0306 | * | `-#` |
| mania_activation | 0.00 | 0.63 | -0.22 | 0.0001 | *** | `-##` |
| identity_disturbance | 0.02 | 0.33 | -0.26 | 0.0003 | *** | `-##` |
| worthlessness_guilt | 0.41 | 1.09 | -0.26 | 0.0003 | *** | `-##` |
| trauma_ptsd | 0.53 | 2.65 | -0.49 | <0.0001 | *** | `-####` |

## Key markers -- effect sizes with bootstrap 95% CIs

| Marker | r/autism mean | r/narcissism mean | diff [95% CI] | g | q |
|---|---|---|---|---|---|
| rate_pronoun_1st_singular | 94.350 | 82.963 | +11.387 [+3.489, +19.910] | +0.227 | 0.1917 |
| rate_absolutist | 12.288 | 12.810 | -0.522 [-2.827, +1.726] | -0.037 | 0.8238 |
| rate_negative_emotion | 9.745 | 7.921 | +1.824 [-0.265, +3.600] | +0.150 | 0.1322 |
| rate_positive_emotion | 8.209 | 8.354 | -0.145 [-1.895, +1.669] | -0.013 | 0.8843 |
| distortions_total | 1.144 | 1.041 | +0.104 [-0.417, +0.593] | +0.034 | 0.9143 |
| rate_dx_hopelessness | 0.430 | 0.135 | +0.295 [-0.013, +0.686] | +0.137 | 0.7643 |
| rate_dx_suicidality | 0.057 | 0.068 | -0.011 [-0.108, +0.090] | -0.018 | 0.6062 |
| rate_dx_emptiness | 0.079 | 0.421 | -0.343 [-0.759, -0.030] | -0.157 | 0.2001 |
| rate_dx_worry_rumination | 0.271 | 0.216 | +0.055 [-0.171, +0.276] | +0.040 | 0.6204 |
| analytic_thinking | 6.974 | 9.014 | -2.040 [-3.410, -0.645] | -0.235 | 0.0154* |
| mtld | 89.968 | 89.656 | +0.313 [-4.356, +4.791] | +0.011 | 0.7257 |
| negativity_index | 1.536 | -0.433 | +1.969 [-0.877, +4.533] | +0.121 | 0.1431 |

## Full comparison (per-document distributions)

Positive d = higher in r/autism. Sorted by |d|.

| Feature | r/autism mean (SD) | r/narcissism mean (SD) | d | g | r_rb | p | q | |
|---|---|---|---|---|---|---|---|---|
| rate_dx_trauma_ptsd | 0.528 (3.114) | 2.647 (5.246) | -0.495 | -0.495 | -0.256 | <0.0001 | <0.0001 | *** |
| rate_long_words | 172.923 (53.799) | 203.602 (71.026) | -0.489 | -0.489 | -0.274 | <0.0001 | <0.0001 | *** |
| self_other_ratio | 0.772 (0.226) | 0.625 (0.373) | +0.483 | +0.482 | +0.182 | 0.0002 | 0.0012 | ** |
| avg_word_length | 4.267 (0.377) | 4.475 (0.481) | -0.481 | -0.481 | -0.273 | <0.0001 | <0.0001 | *** |
| coleman_liau | 7.415 (2.194) | 8.453 (2.802) | -0.414 | -0.414 | -0.232 | <0.0001 | <0.0001 | *** |
| rate_allcaps | 4.397 (12.531) | 11.195 (21.212) | -0.394 | -0.393 | -0.245 | <0.0001 | <0.0001 | *** |
| rate_dx_fatigue_energy | 1.062 (3.578) | 0.097 (0.557) | +0.371 | +0.370 | +0.091 | <0.0001 | 0.0009 | *** |
| rate_pronoun_2nd | 9.289 (16.554) | 16.933 (27.923) | -0.336 | -0.335 | -0.127 | 0.0056 | 0.0261 | * |
| rate_intensifiers | 13.598 (13.106) | 9.690 (9.935) | +0.334 | +0.334 | +0.180 | 0.0002 | 0.0012 | ** |
| rate_common_adverbs | 46.452 (25.583) | 38.594 (21.463) | +0.332 | +0.331 | +0.200 | <0.0001 | 0.0004 | *** |
| i_we_ratio | 0.949 (0.150) | 0.877 (0.304) | +0.312 | +0.311 | +0.084 | 0.0429 | 0.1301 |  |
| sentence_initial_i | 0.326 (0.214) | 0.256 (0.232) | +0.312 | +0.312 | +0.182 | 0.0001 | 0.0011 | ** |
| smog | 10.644 (2.233) | 11.306 (2.325) | -0.290 | -0.290 | -0.176 | 0.0003 | 0.0018 | ** |
| rate_negations | 23.052 (16.625) | 18.735 (12.891) | +0.289 | +0.289 | +0.153 | 0.0015 | 0.0088 | ** |
| rate_exclamations | 1.774 (5.790) | 0.507 (2.308) | +0.284 | +0.283 | +0.069 | 0.0139 | 0.0510 |  |
| rate_articles | 45.849 (24.321) | 52.702 (24.879) | -0.279 | -0.278 | -0.192 | <0.0001 | 0.0007 | *** |
| rate_dx_worthlessness_guilt | 0.410 (2.177) | 1.088 (2.947) | -0.263 | -0.263 | -0.123 | <0.0001 | 0.0003 | *** |
| compression_ratio | 0.510 (0.055) | 0.496 (0.055) | +0.260 | +0.259 | +0.153 | 0.0024 | 0.0129 | * |
| rate_dx_identity_disturbance | 0.022 (0.285) | 0.329 (1.683) | -0.258 | -0.258 | -0.069 | <0.0001 | 0.0003 | *** |
| sentence_count | 12.663 (11.528) | 16.448 (17.855) | -0.254 | -0.253 | -0.103 | 0.0329 | 0.1092 |  |
| analytic_thinking | 6.974 (8.388) | 9.014 (8.970) | -0.235 | -0.235 | -0.141 | 0.0031 | 0.0154 | * |
| rate_anxiety_words | 4.085 (7.566) | 2.541 (5.578) | +0.231 | +0.231 | +0.084 | 0.0446 | 0.1314 |  |
| rate_pronoun_1st_singular | 94.350 (41.453) | 82.963 (57.985) | +0.227 | +0.227 | +0.084 | 0.0800 | 0.1917 |  |
| flesch_reading_ease | 65.856 (16.907) | 62.312 (15.265) | +0.220 | +0.219 | +0.163 | 0.0008 | 0.0046 | ** |
| rate_dx_mania_activation | 0.000 (0.000) | 0.627 (4.186) | -0.216 | -0.215 | -0.065 | <0.0001 | 0.0001 | *** |
| rate_dx_sleep_disturbance | 0.428 (2.912) | 0.009 (0.145) | +0.200 | +0.200 | +0.037 | 0.0030 | 0.0154 | * |
| rate_conjunctions | 75.912 (24.841) | 71.304 (21.800) | +0.197 | +0.196 | +0.130 | 0.0071 | 0.0306 | * |
| rate_dx_panic_somatic | 0.242 (1.689) | 0.003 (0.048) | +0.196 | +0.196 | +0.030 | 0.0085 | 0.0323 | * |
| word_count | 220.754 (202.249) | 262.303 (270.600) | -0.175 | -0.175 | -0.053 | 0.2733 | 0.4615 |  |
| words_per_sentence | 18.983 (14.422) | 16.952 (8.528) | +0.170 | +0.170 | +0.130 | 0.0073 | 0.0306 | * |
| rate_dx_emptiness | 0.079 (0.571) | 0.421 (3.084) | -0.157 | -0.157 | -0.027 | 0.0855 | 0.2001 |  |
| rate_dx_impulsivity | 0.027 (0.317) | 0.154 (1.117) | -0.157 | -0.157 | -0.037 | 0.0074 | 0.0306 | * |
| rate_emoji | 1.258 (4.621) | 0.513 (4.974) | +0.156 | +0.155 | +0.086 | 0.0001 | 0.0009 | *** |
| rate_social | 24.755 (22.613) | 21.725 (16.197) | +0.153 | +0.153 | +0.037 | 0.4443 | 0.6161 |  |
| rate_dx_emotional_dysregulation | 0.624 (4.604) | 0.114 (0.910) | +0.151 | +0.151 | +0.039 | 0.0298 | 0.1024 |  |
| rate_negative_emotion | 9.745 (12.161) | 7.921 (12.117) | +0.150 | +0.150 | +0.093 | 0.0462 | 0.1322 |  |
| rate_dx_obsessions_compulsions | 0.085 (0.702) | 0.246 (1.508) | -0.139 | -0.139 | -0.023 | 0.1115 | 0.2497 |  |
| rate_dx_hopelessness | 0.430 (2.904) | 0.135 (0.743) | +0.137 | +0.137 | +0.008 | 0.6414 | 0.7643 |  |
| distortion_overgeneralizing | 0.184 (1.024) | 0.061 (0.842) | +0.131 | +0.131 | +0.026 | 0.0567 | 0.1497 |  |
| rate_dx_psychomotor_restless | 0.069 (0.679) | 0.007 (0.117) | +0.126 | +0.126 | +0.010 | 0.2022 | 0.3713 |  |
| negativity_index | 1.536 (16.567) | -0.433 (15.974) | +0.121 | +0.121 | +0.092 | 0.0518 | 0.1431 |  |
| rate_aux_verbs | 80.453 (30.155) | 76.658 (32.980) | +0.120 | +0.120 | +0.101 | 0.0367 | 0.1181 |  |
| rate_dx_dissociation | 0.112 (1.108) | 0.016 (0.179) | +0.119 | +0.119 | +0.006 | 0.5311 | 0.6838 |  |
| sd_sentence_length | 13.168 (19.916) | 11.348 (9.413) | +0.116 | +0.115 | +0.054 | 0.2655 | 0.4614 |  |
| rate_connective_adversative | 11.055 (8.669) | 10.070 (8.582) | +0.114 | +0.114 | +0.073 | 0.1288 | 0.2654 |  |
| distortion_emotional_reasoning | 0.064 (0.816) | 0.000 (0.000) | +0.109 | +0.108 | +0.013 | 0.0528 | 0.1431 |  |
| rate_dx_paranoia_persecution | 0.094 (0.804) | 0.223 (1.543) | -0.106 | -0.105 | -0.023 | 0.1157 | 0.2536 |  |
| rate_dx_irritability | 0.026 (0.406) | 0.130 (1.346) | -0.105 | -0.105 | -0.022 | 0.0427 | 0.1301 |  |
| rate_dx_appetite_eating | 0.050 (0.610) | 0.004 (0.070) | +0.104 | +0.104 | +0.007 | 0.3480 | 0.5458 |  |
| rate_connective_causal | 4.645 (6.351) | 3.935 (7.856) | +0.100 | +0.100 | +0.081 | 0.0692 | 0.1698 |  |
| rate_tentative | 6.314 (7.964) | 7.146 (9.251) | -0.097 | -0.097 | -0.068 | 0.1464 | 0.2901 |  |
| hdd_42 | 0.838 (0.034) | 0.841 (0.032) | -0.094 | -0.094 | -0.083 | 0.1068 | 0.2445 |  |
| rate_dx_thwarted_belonging | 0.202 (1.047) | 0.118 (0.679) | +0.094 | +0.094 | +0.018 | 0.3289 | 0.5378 |  |
| norm_entropy | 0.948 (0.024) | 0.946 (0.029) | +0.093 | +0.093 | +0.031 | 0.5203 | 0.6838 |  |
| rate_swear | 0.574 (1.755) | 0.806 (3.355) | -0.087 | -0.087 | -0.004 | 0.8951 | 0.9408 |  |
| rate_dx_abandonment | 0.172 (1.040) | 0.271 (1.248) | -0.087 | -0.087 | -0.035 | 0.0670 | 0.1694 |  |
| rate_dx_burdensomeness | 0.124 (0.983) | 0.055 (0.531) | +0.087 | +0.087 | +0.006 | 0.6322 | 0.7643 |  |
| gunning_fog | 11.726 (5.834) | 12.155 (3.949) | -0.086 | -0.086 | -0.109 | 0.0234 | 0.0832 |  |
| rate_impersonal_pronouns | 60.449 (29.021) | 62.854 (28.057) | -0.084 | -0.084 | -0.068 | 0.1614 | 0.3138 |  |
| rate_dx_anhedonia | 0.044 (0.575) | 0.009 (0.088) | +0.083 | +0.083 | -0.001 | 0.9396 | 0.9592 |  |
| distortion_catastrophizing | 0.003 (0.056) | 0.000 (0.000) | +0.081 | +0.081 | +0.003 | 0.3342 | 0.5378 |  |
| rate_focus_present | 21.805 (16.799) | 23.256 (19.597) | -0.080 | -0.080 | -0.017 | 0.7289 | 0.8238 |  |
| distortion_disqualifying_positive | 0.013 (0.174) | 0.038 (0.413) | -0.080 | -0.080 | -0.004 | 0.5937 | 0.7457 |  |
| distortion_should_statements | 0.175 (1.377) | 0.088 (0.726) | +0.079 | +0.078 | +0.012 | 0.3810 | 0.5606 |  |
| rate_dx_self_harm | 0.075 (0.789) | 0.173 (1.642) | -0.077 | -0.077 | -0.011 | 0.2688 | 0.4614 |  |
| rate_focus_past | 13.496 (16.327) | 12.296 (16.132) | +0.074 | +0.074 | +0.036 | 0.4486 | 0.6161 |  |
| rate_dx_concentration | 0.038 (0.391) | 0.014 (0.237) | +0.073 | +0.073 | +0.007 | 0.3498 | 0.5458 |  |
| rate_connective_temporal | 9.864 (10.664) | 10.596 (10.262) | -0.070 | -0.070 | -0.072 | 0.1283 | 0.2654 |  |
| repeated_bigram_prop | 0.062 (0.039) | 0.065 (0.044) | -0.069 | -0.069 | -0.022 | 0.6455 | 0.7643 |  |
| rate_certainty | 12.595 (12.344) | 13.505 (14.085) | -0.069 | -0.069 | -0.043 | 0.3751 | 0.5606 |  |
| rate_pronoun_3rd | 16.453 (21.149) | 15.105 (18.310) | +0.068 | +0.068 | +0.009 | 0.8521 | 0.9143 |  |
| distortion_dichotomous_reasoning | 0.510 (2.213) | 0.647 (1.972) | -0.065 | -0.065 | -0.041 | 0.1279 | 0.2654 |  |
| distortion_mindreading | 0.035 (0.434) | 0.068 (0.577) | -0.065 | -0.065 | -0.011 | 0.2205 | 0.3915 |  |
| rate_prepositions | 109.946 (31.276) | 108.020 (28.273) | +0.064 | +0.064 | +0.034 | 0.4749 | 0.6353 |  |
| word_entropy | 6.227 (0.830) | 6.282 (0.958) | -0.062 | -0.062 | -0.072 | 0.1377 | 0.2780 |  |
| rate_connective_additive | 2.883 (5.513) | 2.554 (5.076) | +0.062 | +0.062 | +0.015 | 0.7242 | 0.8238 |  |
| rate_dx_substance_use | 0.212 (2.095) | 0.329 (1.656) | -0.062 | -0.061 | -0.049 | 0.0080 | 0.0318 | * |
| distortion_magnification | 0.071 (0.587) | 0.043 (0.335) | +0.059 | +0.058 | -0.005 | 0.6909 | 0.8086 |  |
| cohesion_adjacent_overlap | 0.038 (0.044) | 0.040 (0.040) | -0.055 | -0.055 | -0.089 | 0.0674 | 0.1694 |  |
| mattr_50 | 0.811 (0.040) | 0.813 (0.039) | -0.053 | -0.053 | -0.052 | 0.3100 | 0.5150 |  |
| rate_body_health | 8.772 (13.428) | 9.539 (19.967) | -0.045 | -0.045 | -0.022 | 0.6361 | 0.7643 |  |
| rate_anger_words | 2.662 (6.089) | 2.430 (5.133) | +0.041 | +0.041 | -0.013 | 0.7438 | 0.8238 |  |
| rate_dx_worry_rumination | 0.271 (1.302) | 0.216 (1.430) | +0.040 | +0.040 | +0.014 | 0.4577 | 0.6204 |  |
| rate_absolutist | 12.288 (12.510) | 12.810 (15.781) | -0.037 | -0.037 | +0.016 | 0.7388 | 0.8238 |  |
| distortions_total | 1.144 (3.308) | 1.041 (2.747) | +0.034 | +0.034 | -0.006 | 0.8507 | 0.9143 |  |
| rate_questions | 13.410 (17.463) | 12.919 (19.749) | +0.026 | +0.026 | +0.043 | 0.3686 | 0.5606 |  |
| distortion_labeling | 0.012 (0.203) | 0.008 (0.127) | +0.025 | +0.024 | -0.000 | 0.9626 | 0.9720 |  |
| rate_death | 0.447 (2.742) | 0.394 (1.483) | +0.024 | +0.024 | -0.019 | 0.3791 | 0.5606 |  |
| rigidity_index | 18.568 (25.119) | 19.169 (30.095) | -0.022 | -0.022 | -0.008 | 0.8633 | 0.9167 |  |
| rate_ellipses | 1.382 (5.343) | 1.264 (6.226) | +0.020 | +0.020 | +0.036 | 0.1878 | 0.3583 |  |
| rate_dx_suicidality | 0.057 (0.590) | 0.068 (0.563) | -0.018 | -0.018 | -0.008 | 0.4238 | 0.6062 |  |
| rate_sadness_words | 2.598 (5.584) | 2.704 (7.074) | -0.017 | -0.017 | +0.025 | 0.5284 | 0.6838 |  |
| rate_cognitive_process | 27.442 (19.923) | 27.123 (16.849) | +0.017 | +0.017 | -0.025 | 0.6039 | 0.7495 |  |
| distortion_personalizing | 0.043 (0.410) | 0.048 (0.318) | -0.015 | -0.015 | -0.015 | 0.2055 | 0.3713 |  |
| distortion_fortune_telling | 0.033 (0.346) | 0.039 (0.482) | -0.014 | -0.014 | -0.001 | 0.9351 | 0.9592 |  |
| rate_positive_emotion | 8.209 (11.317) | 8.354 (10.956) | -0.013 | -0.013 | -0.011 | 0.8071 | 0.8843 |  |
| rate_pronoun_1st_plural | 3.127 (7.731) | 3.005 (12.227) | +0.012 | +0.012 | -0.014 | 0.7139 | 0.8238 |  |
| mtld | 89.968 (26.097) | 89.656 (28.929) | +0.011 | +0.011 | +0.029 | 0.5707 | 0.7257 |  |
| rate_focus_future | 3.574 (6.655) | 3.517 (5.145) | +0.010 | +0.010 | -0.056 | 0.2022 | 0.3713 |  |
| ari | 8.161 (7.148) | 8.121 (4.493) | +0.007 | +0.007 | -0.039 | 0.4190 | 0.6062 |  |
| type_token_ratio | 0.633 (0.124) | 0.632 (0.144) | +0.006 | +0.006 | +0.004 | 0.9406 | 0.9592 |  |
| fk_grade_level | 8.790 (5.618) | 8.780 (3.602) | +0.002 | +0.002 | -0.037 | 0.4480 | 0.6161 |  |
| distortion_mental_filtering | 0.000 (0.000) | 0.000 (0.000) | +0.000 | +0.000 | +0.000 | 1.0000 | 1.0000 |  |

## Distinctive vocabulary (data-driven; Monroe et al. 2008 weighted log-odds)

Rates are per 10,000 tokens. Hypothesis-generating: candidate markers not covered by the predefined lexicons.

### Unigrams -- over-represented in r/autism

| term | z | r/autism /10k | r/narcissism /10k |
|---|---|---|---|
| autism | +9.59 | 26.39 | 2.48 |
| autistic | +9.40 | 27.30 | 1.51 |
| anyone | +6.47 | 21.66 | 7.84 |
| school | +6.41 | 14.34 | 3.30 |
| just | +6.06 | 65.13 | 41.29 |
| de | +5.45 | 9.00 | 0.55 |
| work | +5.26 | 18.30 | 7.84 |
| adhd | +5.25 | 9.61 | 2.20 |
| study | +5.10 | 7.47 | 0.69 |
| mom | +5.08 | 9.00 | 2.06 |
| job | +4.81 | 8.85 | 2.34 |
| kids | +4.72 | 6.41 | 0.69 |
| day | +4.32 | 12.66 | 5.51 |
| handle | +4.22 | 5.19 | 0.41 |
| dont | +4.19 | 7.17 | 2.06 |
| does | +4.07 | 13.12 | 6.19 |
| sensory | +4.06 | 7.17 | 0.14 |
| week | +3.97 | 5.03 | 0.96 |
| today | +3.87 | 5.95 | 1.65 |
| year | +3.83 | 10.68 | 4.82 |
| so | +3.81 | 68.79 | 52.85 |
| o | +3.71 | 4.12 | 0.28 |
| talk | +3.69 | 13.27 | 6.88 |
| d | +3.67 | 4.12 | 0.69 |
| sleep | +3.67 | 4.12 | 0.69 |

### Unigrams -- over-represented in r/narcissism

| term | z | r/autism /10k | r/narcissism /10k |
|---|---|---|---|
| self | -9.20 | 3.81 | 26.84 |
| narcissism | -6.76 | 0.15 | 37.16 |
| others | -6.62 | 8.54 | 23.67 |
| traits | -6.59 | 2.75 | 14.73 |
| comment | -6.52 | 1.37 | 13.21 |
| your | -6.49 | 11.59 | 27.80 |
| myself | -6.41 | 20.13 | 39.50 |
| narcissistic | -5.93 | 0.15 | 25.32 |
| you | -5.92 | 46.67 | 71.43 |
| personality | -5.91 | 1.07 | 10.87 |
| narcissist | -5.84 | 0.00 | 42.67 |
| a | -5.57 | 195.08 | 238.65 |
| disorder | -5.51 | 1.37 | 9.63 |
| am | -5.33 | 32.94 | 51.89 |
| this | -5.25 | 71.84 | 97.99 |
| post | -5.25 | 4.27 | 13.21 |
| you're | -5.07 | 3.05 | 10.87 |
| community | -4.91 | 1.68 | 8.40 |
| empathy | -4.88 | 1.07 | 7.57 |
| thread | -4.85 | 0.00 | 29.45 |
| yourself | -4.75 | 0.76 | 7.02 |
| as | -4.60 | 39.05 | 56.29 |
| relationship | -4.52 | 3.51 | 10.32 |
| use | -4.51 | 3.97 | 11.01 |
| free | -4.51 | 1.83 | 7.71 |

### Bigrams -- over-represented in r/autism

| term | z | r/autism /10k | r/narcissism /10k |
|---|---|---|---|
| my mom | +5.20 | 8.27 | 1.38 |
| anyone else | +5.07 | 9.65 | 2.49 |
| and i | +4.57 | 42.75 | 28.05 |
| autistic people | +4.33 | 5.52 | 0.41 |
| does anyone | +4.29 | 5.36 | 0.69 |
| to go | +3.87 | 5.52 | 1.38 |
| with autism | +3.84 | 4.29 | 0.55 |
| go to | +3.67 | 4.75 | 1.11 |
| to do | +3.60 | 14.25 | 7.74 |
| i dont | +3.44 | 5.06 | 1.52 |
| on my | +3.17 | 6.74 | 2.90 |
| do you | +3.10 | 6.44 | 2.76 |
| people in | +3.09 | 3.22 | 0.69 |
| so much | +3.05 | 8.12 | 4.01 |
| if this | +3.04 | 3.37 | 0.83 |
| and i'm | +3.03 | 7.51 | 3.59 |
| it's so | +3.01 | 2.60 | 0.28 |
| be able | +3.00 | 3.98 | 1.24 |
| talk to | +3.00 | 6.28 | 2.76 |
| i get | +2.99 | 7.05 | 3.32 |
| would be | +2.97 | 5.21 | 2.07 |
| to explain | +2.91 | 2.45 | 0.28 |
| i just | +2.88 | 16.55 | 10.78 |
| every time | +2.82 | 2.45 | 0.41 |
| all day | +2.82 | 2.45 | 0.41 |

### Bigrams -- over-represented in r/narcissism

| term | z | r/autism /10k | r/narcissism /10k |
|---|---|---|---|
| if you | -5.73 | 4.44 | 14.78 |
| in this | -5.61 | 3.06 | 12.30 |
| a narcissist | -5.05 | 0.00 | 31.91 |
| to post | -4.26 | 0.61 | 5.66 |
| so that | -4.23 | 0.77 | 5.66 |
| of your | -4.23 | 0.77 | 5.66 |
| you can | -4.22 | 2.15 | 7.60 |
| free to | -4.17 | 0.77 | 5.53 |
| see it | -4.13 | 0.46 | 5.39 |
| time but | -4.10 | 0.92 | 5.53 |
| a question | -4.09 | 0.61 | 5.25 |
| it's time | -4.06 | 0.15 | 7.74 |
| feel free | -4.05 | 0.77 | 5.25 |
| this before | -4.03 | 0.46 | 5.11 |
| especially if | -3.98 | 0.77 | 5.11 |
| people will | -3.98 | 0.77 | 5.11 |
| making a | -3.98 | 0.46 | 4.97 |
| your time | -3.96 | 0.31 | 5.25 |
| this thread | -3.93 | 0.00 | 19.34 |
| make sure | -3.93 | 1.07 | 5.39 |
| not a | -3.92 | 3.06 | 8.43 |
| more people | -3.91 | 0.31 | 5.11 |
| when the | -3.85 | 1.53 | 5.94 |
| personality disorder | -3.84 | 0.15 | 6.49 |
| the background | -3.83 | 0.31 | 4.84 |

## Circadian posting profile (UTC)

Night = 22:00-05:59 UTC. Between-group comparison only (poster timezones unknown).

- r/autism night-posting share: **40.1%** (n=297)
- r/narcissism night-posting share: **36.5%** (n=277)
- Two-proportion test: p = 0.3740

## Author-level robustness check

Post-level significant features re-tested with the *author* (mean of their documents) as the unit of analysis. Effects that survive here are not driven by a few prolific posters.

| Feature | d (author level) | r_rb | p | n authors |
|---|---|---|---|---|
| rate_dx_trauma_ptsd | -0.216 | -0.140 | <0.0001 | 281 vs 177 |
| rate_long_words | -0.291 | -0.155 | 0.0051 | 281 vs 177 |
| self_other_ratio | -0.026 | -0.031 | 0.5788 | 280 vs 176 |
| avg_word_length | -0.203 | -0.118 | 0.0327 | 281 vs 177 |
| coleman_liau | -0.149 | -0.087 | 0.1159 | 281 vs 177 |
| rate_allcaps | -0.126 | -0.118 | 0.0156 | 281 vs 177 |
| rate_dx_fatigue_energy | +0.356 | +0.094 | 0.0011 | 281 vs 177 |
| rate_pronoun_2nd | -0.013 | +0.019 | 0.7148 | 281 vs 177 |
| rate_intensifiers | +0.289 | +0.139 | 0.0119 | 281 vs 177 |
| rate_common_adverbs | +0.191 | +0.099 | 0.0734 | 281 vs 177 |
| sentence_initial_i | -0.069 | -0.041 | 0.4640 | 281 vs 177 |
| smog | -0.219 | -0.129 | 0.0202 | 281 vs 177 |
| rate_negations | +0.113 | +0.052 | 0.3476 | 281 vs 177 |
| rate_articles | -0.167 | -0.107 | 0.0540 | 281 vs 177 |
| rate_dx_worthlessness_guilt | -0.323 | -0.165 | <0.0001 | 281 vs 177 |

## Inter-marker Spearman correlations (r/autism)

Convergent/discriminant validity of the markers within the target community.

| pair | rho |
|---|---|
| rate_pronoun_1st_singular ~ analytic_thinking | -0.511 |
| rate_pronoun_1st_singular ~ rate_negative_emotion | +0.362 |
| rate_pronoun_1st_singular ~ mtld | -0.334 |
| rate_negative_emotion ~ analytic_thinking | -0.330 |
| rate_absolutist ~ rate_negative_emotion | +0.242 |
| analytic_thinking ~ mtld | +0.241 |
| rate_absolutist ~ distortions_total | +0.237 |
| rate_absolutist ~ analytic_thinking | -0.222 |
| rate_dx_emptiness ~ rate_dx_suicidality | +0.208 |
| distortions_total ~ rate_dx_worry_rumination | +0.172 |
| rate_negative_emotion ~ rate_dx_emptiness | +0.166 |
| rate_pronoun_1st_singular ~ rate_absolutist | +0.162 |
| rate_absolutist ~ rate_dx_hopelessness | +0.149 |
| rate_negative_emotion ~ distortions_total | +0.144 |
| distortions_total ~ analytic_thinking | -0.143 |
| rate_dx_hopelessness ~ rate_dx_suicidality | +0.131 |
| rate_dx_worry_rumination ~ analytic_thinking | -0.123 |
| rate_pronoun_1st_singular ~ distortions_total | +0.121 |
| rate_negative_emotion ~ rate_dx_worry_rumination | +0.120 |
| rate_pronoun_1st_singular ~ rate_dx_suicidality | +0.116 |
| rate_absolutist ~ rate_dx_worry_rumination | +0.113 |
| rate_pronoun_1st_singular ~ rate_dx_worry_rumination | +0.098 |
| rate_negative_emotion ~ mtld | -0.090 |
| rate_absolutist ~ mtld | -0.080 |
| rate_dx_hopelessness ~ analytic_thinking | -0.074 |
| rate_dx_hopelessness ~ rate_dx_emptiness | +0.072 |
| rate_negative_emotion ~ rate_dx_suicidality | +0.070 |
| rate_dx_emptiness ~ analytic_thinking | -0.069 |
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
| rate_dx_suicidality ~ analytic_thinking | -0.021 |
| rate_absolutist ~ rate_dx_suicidality | +0.018 |
| distortions_total ~ rate_dx_emptiness | +0.017 |
| rate_dx_hopelessness ~ mtld | +0.016 |
| rate_dx_suicidality ~ mtld | -0.005 |
| rate_dx_hopelessness ~ rate_dx_worry_rumination | +0.004 |

## Descriptives -- r/autism

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 220.754 | 202.249 | 168.000 | 297 |
| sentence_count | 12.663 | 11.528 | 9.000 | 297 |
| words_per_sentence | 18.983 | 14.422 | 16.833 | 297 |
| sd_sentence_length | 13.168 | 19.916 | 10.090 | 297 |
| avg_word_length | 4.267 | 0.377 | 4.215 | 297 |
| rate_long_words | 172.923 | 53.799 | 166.667 | 297 |
| flesch_reading_ease | 65.856 | 16.907 | 67.930 | 297 |
| fk_grade_level | 8.790 | 5.618 | 7.990 | 297 |
| gunning_fog | 11.726 | 5.834 | 11.100 | 297 |
| smog | 10.644 | 2.233 | 10.540 | 297 |
| coleman_liau | 7.415 | 2.194 | 7.270 | 297 |
| ari | 8.161 | 7.148 | 7.300 | 297 |
| type_token_ratio | 0.633 | 0.124 | 0.621 | 297 |
| mattr_50 | 0.811 | 0.040 | 0.811 | 266 |
| mtld | 89.968 | 26.097 | 87.125 | 266 |
| hdd_42 | 0.838 | 0.034 | 0.839 | 266 |
| word_entropy | 6.227 | 0.830 | 6.323 | 297 |
| norm_entropy | 0.948 | 0.024 | 0.950 | 297 |
| compression_ratio | 0.510 | 0.055 | 0.499 | 277 |
| repeated_bigram_prop | 0.062 | 0.039 | 0.060 | 297 |
| rate_exclamations | 1.774 | 5.790 | 0.000 | 297 |
| rate_questions | 13.410 | 17.463 | 7.752 | 297 |
| rate_ellipses | 1.382 | 5.343 | 0.000 | 297 |
| rate_allcaps | 4.397 | 12.531 | 0.000 | 297 |
| rate_emoji | 1.258 | 4.621 | 0.000 | 297 |
| rate_articles | 45.849 | 24.321 | 43.011 | 297 |
| rate_prepositions | 109.946 | 31.276 | 109.756 | 297 |
| rate_aux_verbs | 80.453 | 30.155 | 80.495 | 297 |
| rate_common_adverbs | 46.452 | 25.583 | 45.699 | 297 |
| rate_conjunctions | 75.912 | 24.841 | 75.829 | 297 |
| rate_impersonal_pronouns | 60.449 | 29.021 | 57.878 | 297 |
| rate_intensifiers | 13.598 | 13.106 | 11.299 | 297 |
| analytic_thinking | 6.974 | 8.388 | 3.890 | 297 |
| i_we_ratio | 0.949 | 0.150 | 1.000 | 292 |
| self_other_ratio | 0.772 | 0.226 | 0.846 | 296 |
| sentence_initial_i | 0.326 | 0.214 | 0.333 | 297 |
| cohesion_adjacent_overlap | 0.038 | 0.044 | 0.026 | 297 |
| rate_connective_causal | 4.645 | 6.351 | 1.890 | 297 |
| rate_connective_adversative | 11.055 | 8.669 | 10.000 | 297 |
| rate_connective_temporal | 9.864 | 10.664 | 8.639 | 297 |
| rate_connective_additive | 2.883 | 5.513 | 0.000 | 297 |
| rate_absolutist | 12.288 | 12.510 | 10.050 | 297 |
| rate_pronoun_1st_singular | 94.350 | 41.453 | 97.744 | 297 |
| rate_pronoun_1st_plural | 3.127 | 7.731 | 0.000 | 297 |
| rate_pronoun_2nd | 9.289 | 16.554 | 0.000 | 297 |
| rate_pronoun_3rd | 16.453 | 21.149 | 9.132 | 297 |
| rate_negative_emotion | 9.745 | 12.161 | 6.431 | 297 |
| rate_positive_emotion | 8.209 | 11.317 | 4.975 | 297 |
| rate_anxiety_words | 4.085 | 7.566 | 0.000 | 297 |
| rate_anger_words | 2.662 | 6.089 | 0.000 | 297 |
| rate_sadness_words | 2.598 | 5.584 | 0.000 | 297 |
| rate_cognitive_process | 27.442 | 19.923 | 24.823 | 297 |
| rate_tentative | 6.314 | 7.964 | 3.509 | 297 |
| rate_certainty | 12.595 | 12.344 | 10.695 | 297 |
| rate_negations | 23.052 | 16.625 | 22.222 | 297 |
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

## Descriptives -- r/narcissism

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 262.303 | 270.600 | 160.000 | 277 |
| sentence_count | 16.448 | 17.855 | 10.000 | 277 |
| words_per_sentence | 16.952 | 8.528 | 15.333 | 277 |
| sd_sentence_length | 11.348 | 9.413 | 9.866 | 277 |
| avg_word_length | 4.475 | 0.481 | 4.414 | 277 |
| rate_long_words | 203.602 | 71.026 | 189.781 | 277 |
| flesch_reading_ease | 62.312 | 15.265 | 64.920 | 277 |
| fk_grade_level | 8.780 | 3.602 | 8.030 | 277 |
| gunning_fog | 12.155 | 3.949 | 11.310 | 277 |
| smog | 11.306 | 2.325 | 10.790 | 277 |
| coleman_liau | 8.453 | 2.802 | 8.180 | 277 |
| ari | 8.121 | 4.493 | 7.020 | 277 |
| type_token_ratio | 0.632 | 0.144 | 0.644 | 277 |
| mattr_50 | 0.813 | 0.039 | 0.814 | 242 |
| mtld | 89.656 | 28.929 | 85.230 | 242 |
| hdd_42 | 0.841 | 0.032 | 0.848 | 242 |
| word_entropy | 6.282 | 0.958 | 6.405 | 277 |
| norm_entropy | 0.946 | 0.029 | 0.952 | 277 |
| compression_ratio | 0.496 | 0.055 | 0.489 | 252 |
| repeated_bigram_prop | 0.065 | 0.044 | 0.065 | 276 |
| rate_exclamations | 0.507 | 2.308 | 0.000 | 277 |
| rate_questions | 12.919 | 19.749 | 6.289 | 277 |
| rate_ellipses | 1.264 | 6.226 | 0.000 | 277 |
| rate_allcaps | 11.195 | 21.212 | 2.660 | 277 |
| rate_emoji | 0.513 | 4.974 | 0.000 | 277 |
| rate_articles | 52.702 | 24.879 | 50.633 | 277 |
| rate_prepositions | 108.020 | 28.273 | 106.667 | 277 |
| rate_aux_verbs | 76.658 | 32.980 | 74.733 | 277 |
| rate_common_adverbs | 38.594 | 21.463 | 37.500 | 277 |
| rate_conjunctions | 71.304 | 21.800 | 72.527 | 277 |
| rate_impersonal_pronouns | 62.854 | 28.057 | 61.224 | 277 |
| rate_intensifiers | 9.690 | 9.935 | 7.299 | 277 |
| analytic_thinking | 9.014 | 8.970 | 6.270 | 277 |
| i_we_ratio | 0.877 | 0.304 | 1.000 | 236 |
| self_other_ratio | 0.625 | 0.373 | 0.802 | 274 |
| sentence_initial_i | 0.256 | 0.232 | 0.250 | 277 |
| cohesion_adjacent_overlap | 0.040 | 0.040 | 0.030 | 269 |
| rate_connective_causal | 3.935 | 7.856 | 0.000 | 277 |
| rate_connective_adversative | 10.070 | 8.582 | 9.600 | 277 |
| rate_connective_temporal | 10.596 | 10.262 | 9.390 | 277 |
| rate_connective_additive | 2.554 | 5.076 | 0.000 | 277 |
| rate_absolutist | 12.810 | 15.781 | 9.639 | 277 |
| rate_pronoun_1st_singular | 82.963 | 57.985 | 96.210 | 277 |
| rate_pronoun_1st_plural | 3.005 | 12.227 | 0.000 | 277 |
| rate_pronoun_2nd | 16.933 | 27.923 | 3.717 | 277 |
| rate_pronoun_3rd | 15.105 | 18.310 | 10.135 | 277 |
| rate_negative_emotion | 7.921 | 12.117 | 4.219 | 277 |
| rate_positive_emotion | 8.354 | 10.956 | 5.208 | 277 |
| rate_anxiety_words | 2.541 | 5.578 | 0.000 | 277 |
| rate_anger_words | 2.430 | 5.133 | 0.000 | 277 |
| rate_sadness_words | 2.704 | 7.074 | 0.000 | 277 |
| rate_cognitive_process | 27.123 | 16.849 | 25.000 | 277 |
| rate_tentative | 7.146 | 9.251 | 5.865 | 277 |
| rate_certainty | 13.505 | 14.085 | 12.308 | 277 |
| rate_negations | 18.735 | 12.891 | 18.018 | 277 |
| rate_social | 21.725 | 16.197 | 20.619 | 277 |
| rate_body_health | 9.539 | 19.967 | 5.376 | 277 |
| rate_death | 0.394 | 1.483 | 0.000 | 277 |
| rate_focus_past | 12.296 | 16.132 | 7.299 | 277 |
| rate_focus_present | 23.256 | 19.597 | 18.750 | 277 |
| rate_focus_future | 3.517 | 5.145 | 0.000 | 277 |
| rate_swear | 0.806 | 3.355 | 0.000 | 277 |
| rate_dx_anhedonia | 0.009 | 0.088 | 0.000 | 277 |
| rate_dx_hopelessness | 0.135 | 0.743 | 0.000 | 277 |
| rate_dx_worthlessness_guilt | 1.088 | 2.947 | 0.000 | 277 |
| rate_dx_fatigue_energy | 0.097 | 0.557 | 0.000 | 277 |
| rate_dx_sleep_disturbance | 0.009 | 0.145 | 0.000 | 277 |
| rate_dx_appetite_eating | 0.004 | 0.070 | 0.000 | 277 |
| rate_dx_concentration | 0.014 | 0.237 | 0.000 | 277 |
| rate_dx_psychomotor_restless | 0.007 | 0.117 | 0.000 | 277 |
| rate_dx_irritability | 0.130 | 1.346 | 0.000 | 277 |
| rate_dx_panic_somatic | 0.003 | 0.048 | 0.000 | 277 |
| rate_dx_worry_rumination | 0.216 | 1.430 | 0.000 | 277 |
| rate_dx_emptiness | 0.421 | 3.084 | 0.000 | 277 |
| rate_dx_identity_disturbance | 0.329 | 1.683 | 0.000 | 277 |
| rate_dx_abandonment | 0.271 | 1.248 | 0.000 | 277 |
| rate_dx_dissociation | 0.016 | 0.179 | 0.000 | 277 |
| rate_dx_emotional_dysregulation | 0.114 | 0.910 | 0.000 | 277 |
| rate_dx_impulsivity | 0.154 | 1.117 | 0.000 | 277 |
| rate_dx_self_harm | 0.173 | 1.642 | 0.000 | 277 |
| rate_dx_suicidality | 0.068 | 0.563 | 0.000 | 277 |
| rate_dx_burdensomeness | 0.055 | 0.531 | 0.000 | 277 |
| rate_dx_thwarted_belonging | 0.118 | 0.679 | 0.000 | 277 |
| rate_dx_trauma_ptsd | 2.647 | 5.246 | 0.000 | 277 |
| rate_dx_paranoia_persecution | 0.223 | 1.543 | 0.000 | 277 |
| rate_dx_obsessions_compulsions | 0.246 | 1.508 | 0.000 | 277 |
| rate_dx_mania_activation | 0.627 | 4.186 | 0.000 | 277 |
| rate_dx_substance_use | 0.329 | 1.656 | 0.000 | 277 |
| distortion_catastrophizing | 0.000 | 0.000 | 0.000 | 277 |
| distortion_dichotomous_reasoning | 0.647 | 1.972 | 0.000 | 277 |
| distortion_disqualifying_positive | 0.038 | 0.413 | 0.000 | 277 |
| distortion_emotional_reasoning | 0.000 | 0.000 | 0.000 | 277 |
| distortion_fortune_telling | 0.039 | 0.482 | 0.000 | 277 |
| distortion_labeling | 0.008 | 0.127 | 0.000 | 277 |
| distortion_magnification | 0.043 | 0.335 | 0.000 | 277 |
| distortion_mental_filtering | 0.000 | 0.000 | 0.000 | 277 |
| distortion_mindreading | 0.068 | 0.577 | 0.000 | 277 |
| distortion_overgeneralizing | 0.061 | 0.842 | 0.000 | 277 |
| distortion_personalizing | 0.048 | 0.318 | 0.000 | 277 |
| distortion_should_statements | 0.088 | 0.726 | 0.000 | 277 |
| distortions_total | 1.041 | 2.747 | 0.000 | 277 |
| rigidity_index | 19.169 | 30.095 | 14.652 | 277 |
| negativity_index | -0.433 | 15.974 | 0.000 | 277 |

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
