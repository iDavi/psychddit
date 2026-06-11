# psychddit report -- r/autism vs. r/IncelExit

Generated: 2026-06-11 04:52 UTC  
Parameters: `{"limit": 300, "sort": "new", "time": "all", "comments": 0, "min_words": 10, "unit": "post", "boot": 1000, "vader": false, "custom_lexicons": null}`  
Documents analyzed: r/autism n=297, r/IncelExit n=296

## Methods

Post title + body (comment body for comments) were concatenated; markdown, URLs, code blocks and quoted text were removed. Tokens are lowercase alphabetic strings (apostrophes preserved). All `rate_*` and `distortion_*` features are occurrences per 1,000 tokens. MTLD/HD-D/MATTR reported only for documents with >= 50 tokens. Group tests: Mann-Whitney U (two-sided, tie-corrected), Cohen's d, Hedges' g, rank-biserial r (= Cliff's delta), Benjamini-Hochberg FDR across all features. Lexicon provenance and citations: lexicons.py.

## Clinical symptom-domain profile (r/autism relative to r/IncelExit)

DSM-5/RDoC-mapped domain lexicons; bar = Cohen's d (# = 0.125 d). `*` q<.05, `**` q<.01, `***` q<.001.

| Domain | r/autism | r/IncelExit | d | q | | effect |
|---|---|---|---|---|---|---|
| fatigue_energy | 1.06 | 0.13 | +0.36 | 0.0001 | *** | `+###` |
| sleep_disturbance | 0.43 | 0.01 | +0.20 | 0.0272 | * | `+##` |
| panic_somatic | 0.24 | 0.02 | +0.18 | 0.0678 |  | `+#` |
| concentration | 0.04 | 0.00 | +0.14 | 0.2033 |  | `+#` |
| dissociation | 0.11 | 0.00 | +0.14 | 0.2249 |  | `+#` |
| emotional_dysregulation | 0.62 | 0.15 | +0.14 | 0.0246 | * | `+#` |
| paranoia_persecution | 0.09 | 0.03 | +0.11 | 0.7490 |  | `+#` |
| psychomotor_restless | 0.07 | 0.02 | +0.10 | 0.8369 |  | `+#` |
| burdensomeness | 0.12 | 0.06 | +0.08 | 0.9008 |  | `+#` |
| trauma_ptsd | 0.53 | 0.35 | +0.07 | 0.7710 |  | `+#` |
| irritability | 0.03 | 0.01 | +0.04 | 0.7831 |  | `+` |
| self_harm | 0.07 | 0.07 | +0.00 | 0.7197 |  | `+` |
| worry_rumination | 0.27 | 0.28 | -0.01 | 0.8073 |  | `-` |
| emptiness | 0.08 | 0.09 | -0.02 | 0.8073 |  | `-` |
| anhedonia | 0.04 | 0.06 | -0.03 | 0.8369 |  | `-` |
| obsessions_compulsions | 0.08 | 0.12 | -0.04 | 0.7847 |  | `-` |
| hopelessness | 0.43 | 0.54 | -0.04 | 0.0272 | * | `-` |
| impulsivity | 0.03 | 0.05 | -0.06 | 0.8369 |  | `-` |
| appetite_eating | 0.05 | 0.10 | -0.06 | 0.5504 |  | `-` |
| identity_disturbance | 0.02 | 0.05 | -0.09 | 0.1502 |  | `-#` |
| suicidality | 0.06 | 0.23 | -0.09 | 0.4074 |  | `-#` |
| mania_activation | 0.00 | 0.05 | -0.10 | 0.3353 |  | `-#` |
| substance_use | 0.21 | 0.42 | -0.11 | 0.0185 | * | `-#` |
| abandonment | 0.17 | 0.34 | -0.12 | 0.2205 |  | `-#` |
| thwarted_belonging | 0.20 | 0.38 | -0.13 | 0.5427 |  | `-#` |
| worthlessness_guilt | 0.41 | 0.78 | -0.16 | 0.0473 | * | `-#` |

## Key markers -- effect sizes with bootstrap 95% CIs

| Marker | r/autism mean | r/IncelExit mean | diff [95% CI] | g | q |
|---|---|---|---|---|---|
| rate_pronoun_1st_singular | 94.350 | 98.522 | -4.172 [-10.469, +2.697] | -0.103 | 0.4875 |
| rate_absolutist | 12.288 | 13.915 | -1.628 [-3.542, +0.317] | -0.140 | 0.0272* |
| rate_negative_emotion | 9.745 | 9.917 | -0.172 [-2.254, +1.766] | -0.013 | 0.6710 |
| rate_positive_emotion | 8.209 | 12.302 | -4.092 [-5.863, -2.251] | -0.357 | <0.0001*** |
| distortions_total | 1.144 | 1.143 | +0.001 [-0.475, +0.518] | +0.000 | 0.4323 |
| rate_dx_hopelessness | 0.430 | 0.539 | -0.110 [-0.513, +0.310] | -0.043 | 0.0272* |
| rate_dx_suicidality | 0.057 | 0.226 | -0.169 [-0.508, +0.041] | -0.093 | 0.4074 |
| rate_dx_emptiness | 0.079 | 0.088 | -0.010 [-0.111, +0.080] | -0.016 | 0.8073 |
| rate_dx_worry_rumination | 0.271 | 0.284 | -0.013 [-0.209, +0.183] | -0.010 | 0.8073 |
| analytic_thinking | 6.918 | 7.431 | -0.514 [-1.803, +0.860] | -0.064 | 0.1243 |
| mtld | 89.968 | 93.147 | -3.179 [-7.753, +0.987] | -0.121 | 0.3299 |
| negativity_index | 1.536 | -2.385 | +3.920 [+1.370, +6.488] | +0.237 | 0.0008*** |

## Full comparison (per-document distributions)

Positive d = higher in r/autism. Sorted by |d|.

| Feature | r/autism mean (SD) | r/IncelExit mean (SD) | d | g | r_rb | p | q | |
|---|---|---|---|---|---|---|---|---|
| rate_body_health | 8.772 (13.428) | 3.597 (6.782) | +0.486 | +0.486 | +0.230 | <0.0001 | <0.0001 | *** |
| word_entropy | 6.228 (0.826) | 6.567 (0.736) | -0.433 | -0.433 | -0.250 | <0.0001 | <0.0001 | *** |
| norm_entropy | 0.948 (0.024) | 0.939 (0.022) | +0.379 | +0.379 | +0.219 | <0.0001 | <0.0001 | *** |
| type_token_ratio | 0.632 (0.123) | 0.590 (0.111) | +0.363 | +0.363 | +0.194 | <0.0001 | 0.0004 | *** |
| rate_allcaps | 4.397 (12.531) | 1.089 (3.328) | +0.361 | +0.360 | +0.169 | <0.0001 | <0.0001 | *** |
| rate_positive_emotion | 8.209 (11.317) | 12.302 (11.557) | -0.358 | -0.357 | -0.276 | <0.0001 | <0.0001 | *** |
| rate_dx_fatigue_energy | 1.062 (3.578) | 0.128 (0.966) | +0.356 | +0.356 | +0.099 | <0.0001 | 0.0001 | *** |
| word_count | 220.815 (202.190) | 294.679 (225.535) | -0.345 | -0.344 | -0.244 | <0.0001 | <0.0001 | *** |
| rate_emoji | 1.258 (4.621) | 0.124 (0.965) | +0.340 | +0.339 | +0.095 | <0.0001 | <0.0001 | *** |
| rate_long_words | 172.810 (53.827) | 156.671 (40.453) | +0.339 | +0.338 | +0.165 | 0.0005 | 0.0039 | ** |
| rate_prepositions | 109.940 (31.286) | 119.980 (28.911) | -0.333 | -0.333 | -0.203 | <0.0001 | 0.0002 | *** |
| rate_questions | 13.501 (17.766) | 8.645 (11.149) | +0.327 | +0.327 | +0.128 | 0.0062 | 0.0272 | * |
| compression_ratio | 0.510 (0.055) | 0.495 (0.046) | +0.302 | +0.302 | +0.153 | 0.0017 | 0.0105 | * |
| avg_word_length | 4.266 (0.377) | 4.168 (0.280) | +0.295 | +0.294 | +0.151 | 0.0015 | 0.0098 | ** |
| rate_exclamations | 1.774 (5.790) | 0.590 (2.197) | +0.270 | +0.270 | +0.058 | 0.0394 | 0.1192 |  |
| sentence_count | 12.667 (11.525) | 16.139 (14.299) | -0.267 | -0.267 | -0.205 | <0.0001 | 0.0002 | *** |
| rate_negations | 22.854 (16.548) | 26.666 (14.348) | -0.246 | -0.246 | -0.156 | 0.0010 | 0.0073 | ** |
| rate_swear | 0.574 (1.755) | 1.262 (3.551) | -0.246 | -0.246 | -0.093 | 0.0027 | 0.0144 | * |
| negativity_index | 1.536 (16.567) | -2.385 (16.436) | +0.238 | +0.237 | +0.185 | <0.0001 | 0.0008 | *** |
| rate_pronoun_2nd | 9.380 (16.896) | 6.171 (10.782) | +0.226 | +0.226 | +0.044 | 0.3250 | 0.5579 |  |
| coleman_liau | 7.410 (2.194) | 6.984 (1.792) | +0.213 | +0.213 | +0.097 | 0.0406 | 0.1194 |  |
| rate_sadness_words | 2.598 (5.584) | 4.556 (11.968) | -0.210 | -0.210 | -0.133 | 0.0015 | 0.0098 | ** |
| repeated_bigram_prop | 0.062 (0.039) | 0.071 (0.042) | -0.203 | -0.203 | -0.105 | 0.0264 | 0.0848 |  |
| rate_dx_sleep_disturbance | 0.428 (2.912) | 0.013 (0.157) | +0.201 | +0.201 | +0.034 | 0.0066 | 0.0272 | * |
| rate_anxiety_words | 4.085 (7.566) | 2.784 (5.335) | +0.199 | +0.199 | +0.055 | 0.1882 | 0.3876 |  |
| cohesion_adjacent_overlap | 0.038 (0.045) | 0.031 (0.029) | +0.189 | +0.189 | +0.029 | 0.5464 | 0.7710 |  |
| rate_dx_panic_somatic | 0.242 (1.689) | 0.025 (0.317) | +0.178 | +0.178 | +0.027 | 0.0198 | 0.0678 |  |
| rate_conjunctions | 76.291 (25.431) | 72.141 (22.087) | +0.174 | +0.174 | +0.115 | 0.0153 | 0.0542 |  |
| rate_connective_additive | 2.883 (5.513) | 2.078 (3.622) | +0.173 | +0.172 | +0.004 | 0.9266 | 0.9942 |  |
| self_other_ratio | 0.772 (0.226) | 0.808 (0.209) | -0.164 | -0.163 | -0.095 | 0.0457 | 0.1271 |  |
| rate_focus_future | 3.574 (6.655) | 4.696 (7.318) | -0.160 | -0.160 | -0.134 | 0.0023 | 0.0133 | * |
| rate_impersonal_pronouns | 60.540 (29.058) | 56.464 (22.368) | +0.157 | +0.157 | +0.065 | 0.1685 | 0.3542 |  |
| rate_dx_worthlessness_guilt | 0.410 (2.177) | 0.779 (2.531) | -0.156 | -0.156 | -0.065 | 0.0129 | 0.0473 | * |
| rate_intensifiers | 13.598 (13.106) | 11.888 (9.022) | +0.152 | +0.152 | +0.034 | 0.4773 | 0.7197 |  |
| rate_certainty | 12.595 (12.344) | 14.264 (10.670) | -0.145 | -0.144 | -0.122 | 0.0098 | 0.0375 | * |
| rate_ellipses | 1.382 (5.343) | 0.727 (3.659) | +0.143 | +0.143 | +0.029 | 0.2959 | 0.5427 |  |
| rate_absolutist | 12.288 (12.510) | 13.915 (10.616) | -0.140 | -0.140 | -0.130 | 0.0061 | 0.0272 | * |
| rate_dx_concentration | 0.038 (0.391) | 0.000 (0.000) | +0.137 | +0.137 | +0.010 | 0.0833 | 0.2033 |  |
| rate_dx_dissociation | 0.112 (1.108) | 0.005 (0.081) | +0.136 | +0.136 | +0.014 | 0.1005 | 0.2249 |  |
| rate_dx_emotional_dysregulation | 0.624 (4.604) | 0.151 (1.727) | +0.136 | +0.136 | +0.047 | 0.0050 | 0.0246 | * |
| rate_dx_thwarted_belonging | 0.202 (1.047) | 0.378 (1.637) | -0.128 | -0.128 | -0.022 | 0.2921 | 0.5427 |  |
| i_we_ratio | 0.949 (0.150) | 0.966 (0.105) | -0.127 | -0.127 | -0.001 | 0.9729 | 1.0000 |  |
| hdd_42 | 0.838 (0.034) | 0.842 (0.030) | -0.126 | -0.125 | -0.083 | 0.0919 | 0.2152 |  |
| rate_connective_temporal | 9.955 (11.183) | 8.707 (8.937) | +0.123 | +0.123 | +0.032 | 0.4912 | 0.7228 |  |
| mtld | 89.968 (26.097) | 93.147 (26.224) | -0.122 | -0.121 | -0.071 | 0.1505 | 0.3299 |  |
| rate_dx_abandonment | 0.172 (1.040) | 0.344 (1.736) | -0.121 | -0.121 | -0.030 | 0.0963 | 0.2205 |  |
| rate_articles | 45.544 (23.220) | 47.979 (20.307) | -0.112 | -0.111 | -0.094 | 0.0482 | 0.1307 |  |
| rate_dx_paranoia_persecution | 0.094 (0.804) | 0.029 (0.265) | +0.110 | +0.110 | +0.007 | 0.5163 | 0.7490 |  |
| rate_pronoun_3rd | 16.453 (21.149) | 14.401 (16.641) | +0.108 | +0.108 | -0.015 | 0.7413 | 0.8579 |  |
| distortion_disqualifying_positive | 0.013 (0.174) | 0.049 (0.445) | -0.107 | -0.107 | -0.007 | 0.4052 | 0.6624 |  |
| rigidity_index | 18.568 (25.119) | 21.110 (22.447) | -0.107 | -0.107 | -0.109 | 0.0213 | 0.0709 |  |
| rate_dx_substance_use | 0.212 (2.095) | 0.419 (1.795) | -0.106 | -0.106 | -0.054 | 0.0036 | 0.0185 | * |
| rate_pronoun_1st_plural | 3.127 (7.731) | 2.383 (6.392) | +0.105 | +0.105 | +0.006 | 0.8777 | 0.9516 |  |
| rate_dx_psychomotor_restless | 0.069 (0.679) | 0.017 (0.176) | +0.105 | +0.105 | +0.003 | 0.6960 | 0.8369 |  |
| rate_pronoun_1st_singular | 94.350 (41.453) | 98.522 (39.163) | -0.103 | -0.103 | -0.054 | 0.2508 | 0.4875 |  |
| rate_dx_mania_activation | 0.000 (0.000) | 0.046 (0.644) | -0.101 | -0.101 | -0.007 | 0.1563 | 0.3353 |  |
| rate_anger_words | 2.662 (6.089) | 2.109 (4.871) | +0.100 | +0.100 | -0.008 | 0.8262 | 0.9053 |  |
| words_per_sentence | 18.994 (14.415) | 20.211 (10.114) | -0.098 | -0.098 | -0.125 | 0.0084 | 0.0332 | * |
| rate_tentative | 6.314 (7.964) | 7.069 (7.615) | -0.097 | -0.097 | -0.099 | 0.0318 | 0.0992 |  |
| rate_dx_identity_disturbance | 0.022 (0.285) | 0.051 (0.329) | -0.093 | -0.093 | -0.020 | 0.0571 | 0.1502 |  |
| rate_dx_suicidality | 0.057 (0.590) | 0.226 (2.507) | -0.093 | -0.093 | -0.014 | 0.2017 | 0.4074 |  |
| rate_social | 24.755 (22.613) | 26.713 (20.208) | -0.091 | -0.091 | -0.090 | 0.0583 | 0.1502 |  |
| rate_dx_burdensomeness | 0.124 (0.983) | 0.062 (0.406) | +0.083 | +0.082 | -0.003 | 0.8133 | 0.9008 |  |
| distortion_fortune_telling | 0.033 (0.346) | 0.073 (0.630) | -0.077 | -0.077 | -0.007 | 0.4702 | 0.7197 |  |
| mattr_50 | 0.811 (0.040) | 0.814 (0.036) | -0.073 | -0.072 | -0.052 | 0.2954 | 0.5427 |  |
| rate_dx_trauma_ptsd | 0.528 (3.114) | 0.349 (1.630) | +0.072 | +0.072 | +0.013 | 0.5454 | 0.7710 |  |
| flesch_reading_ease | 65.890 (16.933) | 66.881 (12.761) | -0.066 | -0.066 | -0.017 | 0.7260 | 0.8498 |  |
| analytic_thinking | 6.918 (8.369) | 7.431 (7.652) | -0.064 | -0.064 | -0.095 | 0.0434 | 0.1243 |  |
| rate_death | 0.447 (2.742) | 0.305 (1.560) | +0.064 | +0.064 | -0.006 | 0.7588 | 0.8672 |  |
| distortion_labeling | 0.012 (0.203) | 0.031 (0.403) | -0.061 | -0.061 | -0.007 | 0.3153 | 0.5504 |  |
| distortion_mindreading | 0.035 (0.434) | 0.015 (0.204) | +0.059 | +0.059 | +0.000 | 0.9973 | 1.0000 |  |
| rate_dx_appetite_eating | 0.050 (0.610) | 0.103 (1.143) | -0.058 | -0.058 | -0.010 | 0.3138 | 0.5504 |  |
| distortion_catastrophizing | 0.003 (0.056) | 0.012 (0.203) | -0.058 | -0.058 | -0.000 | 0.9962 | 1.0000 |  |
| rate_dx_impulsivity | 0.027 (0.317) | 0.055 (0.609) | -0.057 | -0.057 | -0.003 | 0.6988 | 0.8369 |  |
| rate_common_adverbs | 46.254 (25.714) | 47.429 (19.749) | -0.051 | -0.051 | -0.041 | 0.3858 | 0.6515 |  |
| rate_focus_present | 21.805 (16.799) | 22.679 (17.663) | -0.051 | -0.051 | -0.025 | 0.5942 | 0.7847 |  |
| rate_dx_hopelessness | 0.430 (2.904) | 0.539 (2.128) | -0.043 | -0.043 | -0.060 | 0.0064 | 0.0272 | * |
| rate_dx_irritability | 0.026 (0.406) | 0.013 (0.220) | +0.041 | +0.041 | +0.003 | 0.5650 | 0.7831 |  |
| rate_dx_obsessions_compulsions | 0.085 (0.702) | 0.116 (0.952) | -0.038 | -0.038 | -0.007 | 0.5895 | 0.7847 |  |
| sentence_initial_i | 0.326 (0.214) | 0.333 (0.207) | -0.035 | -0.035 | -0.027 | 0.5702 | 0.7831 |  |
| fk_grade_level | 8.788 (5.620) | 8.952 (4.045) | -0.034 | -0.033 | -0.049 | 0.3003 | 0.5427 |  |
| smog | 10.644 (2.233) | 10.572 (1.991) | +0.034 | +0.034 | +0.017 | 0.7150 | 0.8465 |  |
| distortion_dichotomous_reasoning | 0.510 (2.213) | 0.449 (1.498) | +0.033 | +0.033 | -0.020 | 0.4416 | 0.6998 |  |
| rate_connective_causal | 4.645 (6.351) | 4.454 (5.698) | +0.032 | +0.032 | -0.021 | 0.6426 | 0.8171 |  |
| rate_dx_anhedonia | 0.044 (0.575) | 0.060 (0.553) | -0.029 | -0.029 | -0.003 | 0.6969 | 0.8369 |  |
| rate_aux_verbs | 80.544 (30.130) | 81.253 (26.458) | -0.025 | -0.025 | +0.000 | 0.9985 | 1.0000 |  |
| ari | 8.160 (7.149) | 8.307 (5.193) | -0.024 | -0.024 | -0.035 | 0.4646 | 0.7197 |  |
| distortion_overgeneralizing | 0.184 (1.024) | 0.162 (1.009) | +0.022 | +0.022 | +0.007 | 0.6754 | 0.8369 |  |
| rate_focus_past | 13.496 (16.327) | 13.805 (12.319) | -0.021 | -0.021 | -0.083 | 0.0772 | 0.1940 |  |
| distortion_magnification | 0.071 (0.587) | 0.062 (0.460) | +0.017 | +0.017 | -0.003 | 0.7662 | 0.8672 |  |
| rate_dx_emptiness | 0.079 (0.571) | 0.088 (0.623) | -0.016 | -0.016 | -0.007 | 0.6216 | 0.8073 |  |
| distortion_should_statements | 0.175 (1.377) | 0.192 (0.966) | -0.014 | -0.014 | -0.014 | 0.3945 | 0.6553 |  |
| rate_negative_emotion | 9.745 (12.161) | 9.917 (13.879) | -0.013 | -0.013 | -0.038 | 0.4169 | 0.6710 |  |
| rate_cognitive_process | 27.142 (19.219) | 27.334 (17.128) | -0.011 | -0.011 | -0.025 | 0.5941 | 0.7847 |  |
| sd_sentence_length | 13.178 (19.911) | 13.018 (10.762) | +0.010 | +0.010 | -0.082 | 0.0849 | 0.2033 |  |
| rate_connective_adversative | 11.055 (8.669) | 11.133 (7.643) | -0.010 | -0.010 | -0.021 | 0.6625 | 0.8322 |  |
| rate_dx_worry_rumination | 0.271 (1.302) | 0.284 (1.235) | -0.010 | -0.010 | -0.010 | 0.6270 | 0.8073 |  |
| distortion_emotional_reasoning | 0.064 (0.816) | 0.057 (0.563) | +0.010 | +0.010 | -0.000 | 0.9923 | 1.0000 |  |
| rate_dx_self_harm | 0.075 (0.789) | 0.072 (0.613) | +0.004 | +0.004 | -0.007 | 0.4821 | 0.7197 |  |
| distortion_personalizing | 0.043 (0.410) | 0.042 (0.429) | +0.002 | +0.002 | -0.000 | 0.9962 | 1.0000 |  |
| gunning_fog | 11.726 (5.834) | 11.732 (4.151) | -0.001 | -0.001 | -0.012 | 0.7946 | 0.8896 |  |
| distortion_mental_filtering | 0.000 (0.000) | 0.000 (0.000) | +0.000 | +0.000 | +0.000 | 1.0000 | 1.0000 |  |
| distortions_total | 1.144 (3.308) | 1.143 (2.767) | +0.000 | +0.000 | -0.043 | 0.2182 | 0.4323 |  |

## Distinctive vocabulary (data-driven; Monroe et al. 2008 weighted log-odds)

Rates are per 10,000 tokens. Hypothesis-generating: candidate markers not covered by the predefined lexicons.

### Unigrams -- over-represented in r/autism

| term | z | r/autism /10k | r/IncelExit /10k |
|---|---|---|---|
| autistic | +10.57 | 27.29 | 2.52 |
| autism | +10.39 | 26.38 | 2.87 |
| diagnosed | +6.47 | 10.37 | 0.80 |
| anyone | +6.07 | 21.65 | 9.29 |
| he | +6.06 | 28.21 | 13.87 |
| mom | +6.06 | 9.00 | 1.03 |
| adhd | +6.05 | 9.61 | 1.61 |
| else | +5.75 | 17.08 | 6.76 |
| study | +5.53 | 7.47 | 0.69 |
| does | +5.13 | 13.27 | 5.16 |
| sensory | +4.84 | 7.17 | 0.23 |
| understand | +4.84 | 11.44 | 4.36 |
| kids | +4.79 | 6.40 | 1.26 |
| handle | +4.60 | 5.18 | 0.57 |
| he's | +4.54 | 6.71 | 1.72 |
| him | +4.42 | 14.79 | 7.22 |
| we | +4.32 | 22.41 | 13.07 |
| special | +4.22 | 4.42 | 0.57 |
| et | +4.21 | 5.03 | 1.03 |
| brain | +4.14 | 5.49 | 1.38 |
| his | +4.11 | 11.89 | 5.62 |
| o | +4.09 | 4.12 | 0.34 |
| diagnosis | +4.04 | 6.10 | 0.11 |
| que | +3.88 | 5.34 | 0.11 |
| different | +3.87 | 9.15 | 4.01 |

### Unigrams -- over-represented in r/IncelExit

| term | z | r/autism /10k | r/IncelExit /10k |
|---|---|---|---|
| women | -10.50 | 1.37 | 42.99 |
| dating | -6.52 | 0.30 | 22.59 |
| relationship | -6.47 | 3.51 | 15.13 |
| a | -6.46 | 195.18 | 244.20 |
| men | -5.92 | 0.61 | 11.92 |
| friends | -5.81 | 14.64 | 29.35 |
| relationships | -5.71 | 2.74 | 11.81 |
| woman | -5.57 | 0.61 | 10.20 |
| girl | -5.43 | 1.98 | 9.97 |
| date | -5.37 | 0.61 | 9.29 |
| incel | -5.23 | 0.15 | 16.85 |
| good | -5.16 | 9.30 | 20.06 |
| guy | -5.02 | 1.07 | 7.80 |
| myself | -4.85 | 20.13 | 33.48 |
| girlfriend | -4.80 | 0.91 | 7.11 |
| sex | -4.80 | 0.15 | 12.84 |
| never | -4.78 | 16.62 | 28.78 |
| of | -4.64 | 141.20 | 171.05 |
| m | -4.51 | 2.59 | 8.71 |
| romantic | -4.45 | 0.61 | 6.08 |
| ugly | -4.30 | 0.30 | 6.42 |
| attractive | -4.21 | 0.30 | 6.08 |
| better | -4.12 | 6.71 | 13.87 |
| looks | -4.11 | 1.07 | 5.62 |
| even | -4.08 | 25.62 | 37.72 |

### Bigrams -- over-represented in r/autism

| term | z | r/autism /10k | r/IncelExit /10k |
|---|---|---|---|
| anyone else | +6.25 | 9.65 | 1.15 |
| my mom | +5.80 | 8.27 | 0.92 |
| diagnosed with | +4.60 | 5.21 | 0.58 |
| autistic people | +4.42 | 5.51 | 0.23 |
| with autism | +4.06 | 4.29 | 0.69 |
| does anyone | +3.89 | 5.36 | 0.12 |
| to understand | +3.76 | 3.52 | 0.46 |
| my autism | +3.62 | 3.22 | 0.35 |
| i love | +3.53 | 3.68 | 0.81 |
| at me | +3.51 | 5.51 | 1.96 |
| a kid | +3.33 | 2.76 | 0.35 |
| and i | +3.27 | 42.74 | 32.44 |
| it's so | +3.25 | 2.60 | 0.23 |
| struggle with | +3.24 | 2.76 | 0.46 |
| i cannot | +3.20 | 3.06 | 0.69 |
| autism and | +3.16 | 2.45 | 0.23 |
| and he | +3.10 | 2.76 | 0.58 |
| my sister | +3.06 | 2.30 | 0.23 |
| mad at | +3.06 | 2.30 | 0.23 |
| you have | +3.05 | 3.83 | 1.27 |
| autistic and | +2.99 | 2.45 | 0.46 |
| an autistic | +2.96 | 2.14 | 0.23 |
| got diagnosed | +2.96 | 2.14 | 0.23 |
| i hate | +2.95 | 4.60 | 1.84 |
| do you | +2.94 | 6.59 | 3.22 |

### Bigrams -- over-represented in r/IncelExit

| term | z | r/autism /10k | r/IncelExit /10k |
|---|---|---|---|
| a relationship | -5.24 | 0.77 | 8.51 |
| in a | -4.98 | 8.12 | 17.95 |
| a girl | -4.31 | 0.77 | 5.75 |
| never had | -4.14 | 0.92 | 5.52 |
| i've never | -3.81 | 1.38 | 5.52 |
| a woman | -3.78 | 0.15 | 6.10 |
| my age | -3.72 | 0.46 | 4.26 |
| a good | -3.67 | 2.14 | 6.44 |
| had a | -3.63 | 3.83 | 8.86 |
| should i | -3.48 | 1.07 | 4.49 |
| do i | -3.33 | 4.14 | 8.74 |
| with women | -3.28 | 0.31 | 3.34 |
| i'm a | -3.27 | 2.91 | 6.90 |
| with a | -3.15 | 4.29 | 8.63 |
| of women | -3.12 | 0.15 | 3.45 |
| women and | -3.12 | 0.15 | 3.45 |
| how can | -3.11 | 0.92 | 3.68 |
| can i | -3.11 | 1.38 | 4.37 |
| get a | -3.03 | 1.38 | 4.26 |
| who i | -3.00 | 0.46 | 2.88 |
| attracted to | -3.00 | 0.46 | 2.88 |
| to find | -2.96 | 2.30 | 5.52 |
| in me | -2.95 | 0.61 | 2.99 |
| and be | -2.85 | 0.46 | 2.65 |
| of this | -2.85 | 3.06 | 6.44 |

## Circadian posting profile (UTC)

Night = 22:00-05:59 UTC. Between-group comparison only (poster timezones unknown).

- r/autism night-posting share: **40.1%** (n=297)
- r/IncelExit night-posting share: **29.4%** (n=296)
- Two-proportion test: p = 0.0063

## Author-level robustness check

Post-level significant features re-tested with the *author* (mean of their documents) as the unit of analysis. Effects that survive here are not driven by a few prolific posters.

| Feature | d (author level) | r_rb | p | n authors |
|---|---|---|---|---|
| rate_body_health | +0.488 | +0.225 | <0.0001 | 281 vs 173 |
| word_entropy | -0.475 | -0.274 | <0.0001 | 281 vs 173 |
| norm_entropy | +0.383 | +0.229 | <0.0001 | 281 vs 173 |
| type_token_ratio | +0.325 | +0.175 | 0.0018 | 281 vs 173 |
| rate_allcaps | +0.321 | +0.127 | 0.0060 | 281 vs 173 |
| rate_positive_emotion | -0.456 | -0.331 | <0.0001 | 281 vs 173 |
| rate_dx_fatigue_energy | +0.310 | +0.086 | 0.0034 | 281 vs 173 |
| word_count | -0.384 | -0.278 | <0.0001 | 281 vs 173 |
| rate_emoji | +0.307 | +0.087 | 0.0019 | 281 vs 173 |
| rate_long_words | +0.271 | +0.139 | 0.0126 | 281 vs 173 |
| rate_prepositions | -0.223 | -0.145 | 0.0093 | 281 vs 173 |
| rate_questions | +0.301 | +0.110 | 0.0474 | 281 vs 173 |
| compression_ratio | +0.276 | +0.141 | 0.0133 | 264 vs 169 |
| avg_word_length | +0.205 | +0.099 | 0.0775 | 281 vs 173 |
| sentence_count | -0.328 | -0.261 | <0.0001 | 281 vs 173 |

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

## Descriptives -- r/IncelExit

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 294.679 | 225.535 | 227.500 | 296 |
| sentence_count | 16.139 | 14.299 | 12.000 | 296 |
| words_per_sentence | 20.211 | 10.114 | 17.500 | 296 |
| sd_sentence_length | 13.018 | 10.762 | 10.232 | 296 |
| avg_word_length | 4.168 | 0.280 | 4.150 | 296 |
| rate_long_words | 156.671 | 40.453 | 156.194 | 296 |
| flesch_reading_ease | 66.881 | 12.761 | 68.470 | 296 |
| fk_grade_level | 8.952 | 4.045 | 8.085 | 296 |
| gunning_fog | 11.732 | 4.151 | 10.845 | 296 |
| smog | 10.572 | 1.991 | 10.375 | 296 |
| coleman_liau | 6.984 | 1.792 | 7.075 | 296 |
| ari | 8.307 | 5.193 | 7.235 | 296 |
| type_token_ratio | 0.590 | 0.111 | 0.588 | 296 |
| mattr_50 | 0.814 | 0.036 | 0.817 | 283 |
| mtld | 93.147 | 26.224 | 90.260 | 283 |
| hdd_42 | 0.842 | 0.030 | 0.846 | 283 |
| word_entropy | 6.567 | 0.736 | 6.660 | 296 |
| norm_entropy | 0.939 | 0.022 | 0.939 | 296 |
| compression_ratio | 0.495 | 0.046 | 0.491 | 286 |
| repeated_bigram_prop | 0.071 | 0.042 | 0.068 | 296 |
| rate_exclamations | 0.590 | 2.197 | 0.000 | 296 |
| rate_questions | 8.645 | 11.149 | 5.327 | 296 |
| rate_ellipses | 0.727 | 3.659 | 0.000 | 296 |
| rate_allcaps | 1.089 | 3.328 | 0.000 | 296 |
| rate_emoji | 0.124 | 0.965 | 0.000 | 296 |
| rate_articles | 47.979 | 20.307 | 47.531 | 296 |
| rate_prepositions | 119.980 | 28.911 | 120.843 | 296 |
| rate_aux_verbs | 81.253 | 26.458 | 81.165 | 296 |
| rate_common_adverbs | 47.429 | 19.749 | 46.643 | 296 |
| rate_conjunctions | 72.141 | 22.087 | 72.183 | 296 |
| rate_impersonal_pronouns | 56.464 | 22.368 | 55.967 | 296 |
| rate_intensifiers | 11.888 | 9.022 | 10.704 | 296 |
| analytic_thinking | 7.431 | 7.652 | 5.440 | 296 |
| i_we_ratio | 0.966 | 0.105 | 1.000 | 289 |
| self_other_ratio | 0.808 | 0.209 | 0.875 | 292 |
| sentence_initial_i | 0.333 | 0.207 | 0.333 | 296 |
| cohesion_adjacent_overlap | 0.031 | 0.029 | 0.023 | 294 |
| rate_connective_causal | 4.454 | 5.698 | 3.111 | 296 |
| rate_connective_adversative | 11.133 | 7.643 | 11.070 | 296 |
| rate_connective_temporal | 8.707 | 8.937 | 7.255 | 296 |
| rate_connective_additive | 2.078 | 3.622 | 0.000 | 296 |
| rate_absolutist | 13.915 | 10.616 | 12.632 | 296 |
| rate_pronoun_1st_singular | 98.522 | 39.163 | 101.687 | 296 |
| rate_pronoun_1st_plural | 2.383 | 6.392 | 0.000 | 296 |
| rate_pronoun_2nd | 6.171 | 10.782 | 1.348 | 296 |
| rate_pronoun_3rd | 14.401 | 16.641 | 9.216 | 296 |
| rate_negative_emotion | 9.917 | 13.879 | 6.933 | 296 |
| rate_positive_emotion | 12.302 | 11.557 | 10.000 | 296 |
| rate_anxiety_words | 2.784 | 5.335 | 0.000 | 296 |
| rate_anger_words | 2.109 | 4.871 | 0.000 | 296 |
| rate_sadness_words | 4.556 | 11.968 | 0.000 | 296 |
| rate_cognitive_process | 27.334 | 17.128 | 24.805 | 296 |
| rate_tentative | 7.069 | 7.615 | 5.051 | 296 |
| rate_certainty | 14.264 | 10.670 | 12.773 | 296 |
| rate_negations | 26.666 | 14.348 | 25.941 | 296 |
| rate_social | 26.713 | 20.208 | 23.678 | 296 |
| rate_body_health | 3.597 | 6.782 | 0.000 | 296 |
| rate_death | 0.305 | 1.560 | 0.000 | 296 |
| rate_focus_past | 13.805 | 12.319 | 11.507 | 296 |
| rate_focus_present | 22.679 | 17.663 | 20.256 | 296 |
| rate_focus_future | 4.696 | 7.318 | 2.143 | 296 |
| rate_swear | 1.262 | 3.551 | 0.000 | 296 |
| rate_dx_anhedonia | 0.060 | 0.553 | 0.000 | 296 |
| rate_dx_hopelessness | 0.539 | 2.128 | 0.000 | 296 |
| rate_dx_worthlessness_guilt | 0.779 | 2.531 | 0.000 | 296 |
| rate_dx_fatigue_energy | 0.128 | 0.966 | 0.000 | 296 |
| rate_dx_sleep_disturbance | 0.013 | 0.157 | 0.000 | 296 |
| rate_dx_appetite_eating | 0.103 | 1.143 | 0.000 | 296 |
| rate_dx_concentration | 0.000 | 0.000 | 0.000 | 296 |
| rate_dx_psychomotor_restless | 0.017 | 0.176 | 0.000 | 296 |
| rate_dx_irritability | 0.013 | 0.220 | 0.000 | 296 |
| rate_dx_panic_somatic | 0.025 | 0.317 | 0.000 | 296 |
| rate_dx_worry_rumination | 0.284 | 1.235 | 0.000 | 296 |
| rate_dx_emptiness | 0.088 | 0.623 | 0.000 | 296 |
| rate_dx_identity_disturbance | 0.051 | 0.329 | 0.000 | 296 |
| rate_dx_abandonment | 0.344 | 1.736 | 0.000 | 296 |
| rate_dx_dissociation | 0.005 | 0.081 | 0.000 | 296 |
| rate_dx_emotional_dysregulation | 0.151 | 1.727 | 0.000 | 296 |
| rate_dx_impulsivity | 0.055 | 0.609 | 0.000 | 296 |
| rate_dx_self_harm | 0.072 | 0.613 | 0.000 | 296 |
| rate_dx_suicidality | 0.226 | 2.507 | 0.000 | 296 |
| rate_dx_burdensomeness | 0.062 | 0.406 | 0.000 | 296 |
| rate_dx_thwarted_belonging | 0.378 | 1.637 | 0.000 | 296 |
| rate_dx_trauma_ptsd | 0.349 | 1.630 | 0.000 | 296 |
| rate_dx_paranoia_persecution | 0.029 | 0.265 | 0.000 | 296 |
| rate_dx_obsessions_compulsions | 0.116 | 0.952 | 0.000 | 296 |
| rate_dx_mania_activation | 0.046 | 0.644 | 0.000 | 296 |
| rate_dx_substance_use | 0.419 | 1.795 | 0.000 | 296 |
| distortion_catastrophizing | 0.012 | 0.203 | 0.000 | 296 |
| distortion_dichotomous_reasoning | 0.449 | 1.498 | 0.000 | 296 |
| distortion_disqualifying_positive | 0.049 | 0.445 | 0.000 | 296 |
| distortion_emotional_reasoning | 0.057 | 0.563 | 0.000 | 296 |
| distortion_fortune_telling | 0.073 | 0.630 | 0.000 | 296 |
| distortion_labeling | 0.031 | 0.403 | 0.000 | 296 |
| distortion_magnification | 0.062 | 0.460 | 0.000 | 296 |
| distortion_mental_filtering | 0.000 | 0.000 | 0.000 | 296 |
| distortion_mindreading | 0.015 | 0.204 | 0.000 | 296 |
| distortion_overgeneralizing | 0.162 | 1.009 | 0.000 | 296 |
| distortion_personalizing | 0.042 | 0.429 | 0.000 | 296 |
| distortion_should_statements | 0.192 | 0.966 | 0.000 | 296 |
| distortions_total | 1.143 | 2.767 | 0.000 | 296 |
| rigidity_index | 21.110 | 22.447 | 19.058 | 296 |
| negativity_index | -2.385 | 16.436 | 0.000 | 296 |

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
