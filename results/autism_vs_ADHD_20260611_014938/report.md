# psychddit report -- r/autism vs. r/ADHD

Generated: 2026-06-11 04:49 UTC  
Parameters: `{"limit": 300, "sort": "new", "time": "all", "comments": 0, "min_words": 10, "unit": "post", "boot": 1000, "vader": false, "custom_lexicons": null}`  
Documents analyzed: r/autism n=297, r/ADHD n=300

## Methods

Post title + body (comment body for comments) were concatenated; markdown, URLs, code blocks and quoted text were removed. Tokens are lowercase alphabetic strings (apostrophes preserved). All `rate_*` and `distortion_*` features are occurrences per 1,000 tokens. MTLD/HD-D/MATTR reported only for documents with >= 50 tokens. Group tests: Mann-Whitney U (two-sided, tie-corrected), Cohen's d, Hedges' g, rank-biserial r (= Cliff's delta), Benjamini-Hochberg FDR across all features. Lexicon provenance and citations: lexicons.py.

## Clinical symptom-domain profile (r/autism relative to r/ADHD)

DSM-5/RDoC-mapped domain lexicons; bar = Cohen's d (# = 0.125 d). `*` q<.05, `**` q<.01, `***` q<.001.

| Domain | r/autism | r/ADHD | d | q | | effect |
|---|---|---|---|---|---|---|
| trauma_ptsd | 0.53 | 0.12 | +0.18 | 0.0196 | * | `+#` |
| burdensomeness | 0.12 | 0.01 | +0.15 | 0.1224 |  | `+#` |
| suicidality | 0.06 | 0.00 | +0.14 | 0.2201 |  | `+#` |
| emotional_dysregulation | 0.62 | 0.18 | +0.13 | 0.1226 |  | `+#` |
| thwarted_belonging | 0.20 | 0.09 | +0.13 | 0.1279 |  | `+#` |
| self_harm | 0.07 | 0.01 | +0.10 | 0.5385 |  | `+#` |
| paranoia_persecution | 0.09 | 0.04 | +0.09 | 0.3131 |  | `+#` |
| worthlessness_guilt | 0.41 | 0.26 | +0.08 | 0.2566 |  | `+#` |
| hopelessness | 0.43 | 0.26 | +0.07 | 0.6351 |  | `+#` |
| fatigue_energy | 1.06 | 0.84 | +0.07 | 0.8156 |  | `+#` |
| panic_somatic | 0.24 | 0.15 | +0.06 | 0.8865 |  | `+#` |
| abandonment | 0.17 | 0.11 | +0.06 | 0.1911 |  | `+` |
| dissociation | 0.11 | 0.10 | +0.01 | 0.8726 |  | `+` |
| appetite_eating | 0.05 | 0.05 | +0.00 | 0.8652 |  | `+` |
| sleep_disturbance | 0.43 | 0.44 | -0.00 | 0.6868 |  | `-` |
| worry_rumination | 0.27 | 0.32 | -0.04 | 0.8726 |  | `-` |
| identity_disturbance | 0.02 | 0.06 | -0.07 | 0.8156 |  | `-#` |
| irritability | 0.03 | 0.09 | -0.09 | 0.6384 |  | `-#` |
| obsessions_compulsions | 0.08 | 0.22 | -0.11 | 0.8726 |  | `-#` |
| emptiness | 0.08 | 0.22 | -0.12 | 0.8726 |  | `-#` |
| mania_activation | 0.00 | 0.08 | -0.14 | 0.1395 |  | `-#` |
| anhedonia | 0.04 | 0.22 | -0.14 | 0.3067 |  | `-#` |
| psychomotor_restless | 0.07 | 0.22 | -0.14 | 0.3131 |  | `-#` |
| impulsivity | 0.03 | 0.10 | -0.14 | 0.3738 |  | `-#` |
| substance_use | 0.21 | 0.75 | -0.15 | 0.3067 |  | `-#` |
| concentration | 0.04 | 0.42 | -0.26 | 0.0193 | * | `-##` |

## Key markers -- effect sizes with bootstrap 95% CIs

| Marker | r/autism mean | r/ADHD mean | diff [95% CI] | g | q |
|---|---|---|---|---|---|
| rate_pronoun_1st_singular | 94.376 | 93.747 | +0.628 [-5.437, +6.719] | +0.017 | 0.6388 |
| rate_absolutist | 12.288 | 13.654 | -1.366 [-3.309, +0.650] | -0.110 | 0.2656 |
| rate_negative_emotion | 9.752 | 7.820 | +1.931 [+0.125, +3.827] | +0.166 | 0.1109 |
| rate_positive_emotion | 8.153 | 8.165 | -0.012 [-1.793, +1.677] | -0.001 | 0.6388 |
| distortions_total | 1.144 | 1.304 | -0.159 [-0.694, +0.383] | -0.047 | 0.7392 |
| rate_dx_hopelessness | 0.430 | 0.264 | +0.166 [-0.176, +0.574] | +0.070 | 0.6351 |
| rate_dx_suicidality | 0.057 | 0.000 | +0.057 [+0.000, +0.132] | +0.136 | 0.2201 |
| rate_dx_emptiness | 0.079 | 0.221 | -0.142 [-0.339, +0.020] | -0.124 | 0.8726 |
| rate_dx_worry_rumination | 0.271 | 0.324 | -0.053 [-0.280, +0.183] | -0.037 | 0.8726 |
| analytic_thinking | 6.909 | 7.928 | -1.020 [-2.341, +0.344] | -0.125 | 0.0630 |
| mtld | 89.794 | 93.669 | -3.875 [-8.002, +0.664] | -0.153 | 0.1224 |
| negativity_index | 1.598 | -0.345 | +1.943 [-0.610, +4.627] | +0.122 | 0.1225 |

## Full comparison (per-document distributions)

Positive d = higher in r/autism. Sorted by |d|.

| Feature | r/autism mean (SD) | r/ADHD mean (SD) | d | g | r_rb | p | q | |
|---|---|---|---|---|---|---|---|---|
| rate_social | 24.762 (22.611) | 12.715 (14.753) | +0.632 | +0.631 | +0.359 | <0.0001 | <0.0001 | *** |
| rate_body_health | 8.772 (13.428) | 19.433 (21.168) | -0.601 | -0.600 | -0.359 | <0.0001 | <0.0001 | *** |
| rate_pronoun_3rd | 16.390 (21.170) | 7.965 (13.514) | +0.475 | +0.474 | +0.259 | <0.0001 | <0.0001 | *** |
| word_count | 220.798 (202.204) | 162.953 (82.059) | +0.376 | +0.375 | +0.088 | 0.0624 | 0.1836 |  |
| repeated_bigram_prop | 0.062 (0.039) | 0.050 (0.033) | +0.348 | +0.347 | +0.197 | <0.0001 | 0.0004 | *** |
| rate_cognitive_process | 27.148 (19.216) | 21.240 (15.553) | +0.338 | +0.338 | +0.190 | <0.0001 | 0.0006 | *** |
| compression_ratio | 0.510 (0.055) | 0.525 (0.040) | -0.308 | -0.308 | -0.222 | <0.0001 | <0.0001 | *** |
| norm_entropy | 0.948 (0.024) | 0.954 (0.017) | -0.302 | -0.301 | -0.151 | 0.0014 | 0.0123 | * |
| self_other_ratio | 0.773 (0.226) | 0.836 (0.199) | -0.298 | -0.298 | -0.197 | <0.0001 | 0.0004 | *** |
| rate_allcaps | 4.397 (12.531) | 7.854 (11.893) | -0.283 | -0.283 | -0.236 | <0.0001 | <0.0001 | *** |
| type_token_ratio | 0.632 (0.123) | 0.662 (0.085) | -0.280 | -0.280 | -0.176 | 0.0002 | 0.0018 | ** |
| rate_dx_concentration | 0.038 (0.391) | 0.424 (2.054) | -0.260 | -0.260 | -0.044 | 0.0024 | 0.0193 | * |
| rate_pronoun_1st_plural | 3.127 (7.731) | 1.454 (5.355) | +0.252 | +0.252 | +0.137 | <0.0001 | 0.0004 | *** |
| mattr_50 | 0.810 (0.040) | 0.820 (0.039) | -0.235 | -0.234 | -0.133 | 0.0064 | 0.0364 | * |
| rate_anger_words | 2.669 (6.107) | 1.506 (4.413) | +0.219 | +0.218 | +0.103 | 0.0031 | 0.0210 | * |
| sentence_count | 12.667 (11.525) | 10.657 (6.092) | +0.218 | +0.218 | -0.008 | 0.8624 | 0.9253 |  |
| rate_prepositions | 109.903 (31.313) | 116.504 (29.664) | -0.216 | -0.216 | -0.115 | 0.0146 | 0.0686 |  |
| i_we_ratio | 0.949 (0.150) | 0.977 (0.104) | -0.211 | -0.211 | -0.141 | <0.0001 | 0.0003 | *** |
| words_per_sentence | 18.989 (14.417) | 16.684 (7.397) | +0.201 | +0.201 | +0.135 | 0.0042 | 0.0257 | * |
| rate_connective_causal | 4.651 (6.366) | 3.468 (5.358) | +0.201 | +0.201 | +0.111 | 0.0097 | 0.0502 |  |
| ari | 8.151 (7.149) | 7.033 (3.825) | +0.195 | +0.195 | +0.136 | 0.0040 | 0.0257 | * |
| fk_grade_level | 8.780 (5.619) | 7.931 (3.121) | +0.187 | +0.187 | +0.126 | 0.0077 | 0.0419 | * |
| rate_intensifiers | 13.610 (13.131) | 11.513 (10.156) | +0.179 | +0.179 | +0.066 | 0.1587 | 0.3131 |  |
| rate_dx_trauma_ptsd | 0.528 (3.114) | 0.123 (0.879) | +0.177 | +0.177 | +0.054 | 0.0027 | 0.0196 | * |
| hdd_42 | 0.838 (0.033) | 0.843 (0.030) | -0.173 | -0.173 | -0.108 | 0.0266 | 0.1141 |  |
| rate_negative_emotion | 9.752 (12.166) | 7.820 (10.995) | +0.167 | +0.166 | +0.102 | 0.0248 | 0.1109 |  |
| cohesion_adjacent_overlap | 0.038 (0.045) | 0.032 (0.030) | +0.166 | +0.166 | +0.015 | 0.7451 | 0.8726 |  |
| rate_exclamations | 1.774 (5.790) | 2.820 (7.161) | -0.161 | -0.160 | -0.064 | 0.0459 | 0.1395 |  |
| rate_dx_burdensomeness | 0.124 (0.983) | 0.013 (0.233) | +0.155 | +0.155 | +0.020 | 0.0316 | 0.1224 |  |
| rate_dx_substance_use | 0.212 (2.095) | 0.748 (4.450) | -0.154 | -0.154 | -0.024 | 0.1328 | 0.3067 |  |
| mtld | 89.794 (25.991) | 93.669 (24.661) | -0.153 | -0.153 | -0.105 | 0.0311 | 0.1224 |  |
| rate_conjunctions | 76.336 (25.537) | 72.796 (21.496) | +0.150 | +0.150 | +0.100 | 0.0342 | 0.1225 |  |
| distortion_personalizing | 0.043 (0.410) | 0.000 (0.000) | +0.148 | +0.148 | +0.013 | 0.0439 | 0.1395 |  |
| rate_dx_psychomotor_restless | 0.069 (0.679) | 0.221 (1.341) | -0.143 | -0.143 | -0.017 | 0.1611 | 0.3131 |  |
| rate_dx_impulsivity | 0.027 (0.317) | 0.104 (0.687) | -0.143 | -0.143 | -0.013 | 0.2032 | 0.3738 |  |
| rate_dx_anhedonia | 0.044 (0.575) | 0.216 (1.613) | -0.142 | -0.142 | -0.017 | 0.1296 | 0.3067 |  |
| rate_dx_mania_activation | 0.000 (0.000) | 0.083 (0.843) | -0.138 | -0.138 | -0.013 | 0.0460 | 0.1395 |  |
| flesch_reading_ease | 65.937 (16.901) | 67.922 (11.639) | -0.137 | -0.137 | -0.068 | 0.1478 | 0.3131 |  |
| rate_dx_suicidality | 0.057 (0.590) | 0.000 (0.000) | +0.137 | +0.136 | +0.010 | 0.0812 | 0.2201 |  |
| rate_dx_emotional_dysregulation | 0.624 (4.604) | 0.177 (1.120) | +0.134 | +0.134 | +0.037 | 0.0357 | 0.1226 |  |
| gunning_fog | 11.718 (5.835) | 11.105 (3.279) | +0.130 | +0.129 | +0.068 | 0.1524 | 0.3131 |  |
| rate_negations | 22.854 (16.548) | 20.889 (13.822) | +0.129 | +0.129 | +0.065 | 0.1700 | 0.3209 |  |
| analytic_thinking | 6.909 (8.373) | 7.928 (7.867) | -0.126 | -0.125 | -0.116 | 0.0128 | 0.0630 |  |
| rate_dx_thwarted_belonging | 0.202 (1.047) | 0.093 (0.625) | +0.126 | +0.126 | +0.033 | 0.0385 | 0.1279 |  |
| rate_dx_emptiness | 0.079 (0.571) | 0.221 (1.516) | -0.124 | -0.124 | -0.004 | 0.7794 | 0.8726 |  |
| rate_focus_future | 3.574 (6.655) | 4.452 (7.537) | -0.123 | -0.123 | -0.060 | 0.1578 | 0.3131 |  |
| negativity_index | 1.598 (16.526) | -0.345 (15.212) | +0.122 | +0.122 | +0.099 | 0.0345 | 0.1225 |  |
| sd_sentence_length | 13.179 (19.911) | 11.370 (9.956) | +0.115 | +0.115 | +0.082 | 0.0838 | 0.2213 |  |
| rate_emoji | 1.258 (4.621) | 0.785 (3.607) | +0.114 | +0.114 | +0.044 | 0.0687 | 0.1911 |  |
| rate_articles | 45.556 (23.216) | 43.183 (19.079) | +0.112 | +0.112 | +0.043 | 0.3591 | 0.5871 |  |
| rate_absolutist | 12.288 (12.510) | 13.654 (12.367) | -0.110 | -0.110 | -0.075 | 0.1083 | 0.2656 |  |
| rate_dx_obsessions_compulsions | 0.085 (0.702) | 0.216 (1.549) | -0.109 | -0.109 | -0.003 | 0.7747 | 0.8726 |  |
| rate_long_words | 172.618 (53.685) | 178.014 (48.808) | -0.105 | -0.105 | -0.071 | 0.1340 | 0.3067 |  |
| rate_dx_self_harm | 0.075 (0.789) | 0.014 (0.244) | +0.105 | +0.104 | +0.007 | 0.3088 | 0.5385 |  |
| rate_dx_paranoia_persecution | 0.094 (0.804) | 0.036 (0.445) | +0.091 | +0.090 | +0.013 | 0.1521 | 0.3131 |  |
| rigidity_index | 18.568 (25.119) | 20.857 (25.042) | -0.091 | -0.091 | -0.067 | 0.1555 | 0.3131 |  |
| rate_death | 0.447 (2.742) | 0.246 (1.581) | +0.090 | +0.090 | +0.036 | 0.0321 | 0.1224 |  |
| rate_dx_irritability | 0.026 (0.406) | 0.094 (0.981) | -0.090 | -0.090 | -0.007 | 0.4162 | 0.6384 |  |
| rate_connective_additive | 2.883 (5.513) | 2.464 (4.118) | +0.086 | +0.086 | +0.021 | 0.6058 | 0.7703 |  |
| rate_dx_worthlessness_guilt | 0.410 (2.177) | 0.262 (1.360) | +0.082 | +0.082 | +0.033 | 0.1021 | 0.2566 |  |
| distortion_overgeneralizing | 0.184 (1.024) | 0.295 (1.695) | -0.079 | -0.079 | +0.003 | 0.8571 | 0.9253 |  |
| rate_focus_past | 13.496 (16.327) | 14.735 (15.541) | -0.078 | -0.078 | -0.064 | 0.1713 | 0.3209 |  |
| distortion_catastrophizing | 0.003 (0.056) | 0.047 (0.813) | -0.076 | -0.076 | +0.000 | 0.9962 | 1.0000 |  |
| rate_connective_adversative | 11.061 (8.675) | 11.729 (9.359) | -0.074 | -0.074 | -0.032 | 0.4906 | 0.6828 |  |
| rate_dx_identity_disturbance | 0.022 (0.285) | 0.061 (0.695) | -0.072 | -0.072 | -0.003 | 0.6596 | 0.8156 |  |
| rate_certainty | 12.595 (12.344) | 13.456 (12.165) | -0.070 | -0.070 | -0.047 | 0.3120 | 0.5385 |  |
| rate_dx_hopelessness | 0.430 (2.904) | 0.264 (1.653) | +0.070 | +0.070 | +0.014 | 0.4008 | 0.6351 |  |
| distortion_labeling | 0.012 (0.203) | 0.045 (0.645) | -0.069 | -0.069 | -0.003 | 0.5689 | 0.7418 |  |
| rate_dx_fatigue_energy | 1.062 (3.578) | 0.840 (3.046) | +0.067 | +0.067 | +0.012 | 0.6597 | 0.8156 |  |
| sentence_initial_i | 0.326 (0.214) | 0.313 (0.183) | +0.066 | +0.066 | +0.043 | 0.3665 | 0.5898 |  |
| rate_dx_panic_somatic | 0.242 (1.689) | 0.152 (1.098) | +0.063 | +0.063 | +0.004 | 0.8004 | 0.8865 |  |
| rate_dx_abandonment | 0.172 (1.040) | 0.108 (1.079) | +0.060 | +0.060 | +0.023 | 0.0671 | 0.1911 |  |
| rate_questions | 13.507 (17.768) | 12.615 (12.207) | +0.059 | +0.059 | -0.067 | 0.1507 | 0.3131 |  |
| rate_ellipses | 1.382 (5.343) | 1.679 (4.946) | -0.058 | -0.058 | -0.022 | 0.4465 | 0.6388 |  |
| rate_aux_verbs | 80.557 (30.112) | 78.959 (26.119) | +0.057 | +0.057 | +0.044 | 0.3575 | 0.5871 |  |
| rate_swear | 0.574 (1.755) | 0.476 (1.790) | +0.055 | +0.055 | +0.042 | 0.0933 | 0.2401 |  |
| distortion_mindreading | 0.035 (0.434) | 0.069 (0.860) | -0.049 | -0.049 | +0.000 | 0.9973 | 1.0000 |  |
| coleman_liau | 7.401 (2.178) | 7.302 (1.910) | +0.048 | +0.048 | +0.020 | 0.6652 | 0.8156 |  |
| distortions_total | 1.144 (3.308) | 1.304 (3.513) | -0.047 | -0.047 | +0.019 | 0.5574 | 0.7392 |  |
| rate_pronoun_2nd | 9.380 (16.896) | 10.131 (17.366) | -0.044 | -0.044 | -0.034 | 0.4462 | 0.6388 |  |
| rate_dx_worry_rumination | 0.271 (1.302) | 0.324 (1.531) | -0.037 | -0.037 | +0.006 | 0.7479 | 0.8726 |  |
| word_entropy | 6.228 (0.827) | 6.252 (0.477) | -0.036 | -0.036 | +0.038 | 0.4214 | 0.6384 |  |
| rate_connective_temporal | 9.961 (11.188) | 10.346 (9.904) | -0.036 | -0.036 | -0.058 | 0.2112 | 0.3816 |  |
| distortion_magnification | 0.071 (0.587) | 0.099 (0.934) | -0.036 | -0.036 | +0.000 | 0.9915 | 1.0000 |  |
| rate_sadness_words | 2.598 (5.584) | 2.796 (5.936) | -0.034 | -0.034 | +0.020 | 0.6007 | 0.7703 |  |
| rate_anxiety_words | 4.085 (7.566) | 3.839 (7.443) | +0.033 | +0.033 | +0.038 | 0.3574 | 0.5871 |  |
| distortion_disqualifying_positive | 0.013 (0.174) | 0.021 (0.372) | -0.029 | -0.029 | +0.003 | 0.5598 | 0.7392 |  |
| distortion_emotional_reasoning | 0.064 (0.816) | 0.047 (0.581) | +0.023 | +0.023 | +0.007 | 0.4083 | 0.6373 |  |
| avg_word_length | 4.264 (0.374) | 4.272 (0.312) | -0.022 | -0.022 | -0.035 | 0.4529 | 0.6391 |  |
| rate_impersonal_pronouns | 60.627 (29.082) | 60.170 (25.222) | +0.017 | +0.017 | -0.000 | 0.9972 | 1.0000 |  |
| rate_pronoun_1st_singular | 94.376 (41.442) | 93.747 (34.309) | +0.017 | +0.017 | +0.037 | 0.4393 | 0.6388 |  |
| distortion_fortune_telling | 0.033 (0.346) | 0.026 (0.458) | +0.017 | +0.017 | +0.007 | 0.3137 | 0.5385 |  |
| smog | 10.639 (2.232) | 10.604 (1.964) | +0.016 | +0.016 | +0.014 | 0.7702 | 0.8726 |  |
| rate_dx_dissociation | 0.112 (1.108) | 0.096 (0.937) | +0.015 | +0.015 | +0.003 | 0.7291 | 0.8726 |  |
| distortion_dichotomous_reasoning | 0.510 (2.213) | 0.482 (1.871) | +0.014 | +0.014 | +0.015 | 0.5133 | 0.6957 |  |
| rate_focus_present | 21.805 (16.799) | 21.971 (16.047) | -0.010 | -0.010 | -0.013 | 0.7758 | 0.8726 |  |
| rate_tentative | 6.314 (7.964) | 6.252 (7.632) | +0.008 | +0.008 | +0.004 | 0.9257 | 0.9830 |  |
| rate_common_adverbs | 46.210 (25.678) | 46.048 (22.416) | +0.007 | +0.007 | +0.000 | 0.9955 | 1.0000 |  |
| rate_dx_sleep_disturbance | 0.428 (2.912) | 0.444 (3.880) | -0.004 | -0.004 | +0.010 | 0.5001 | 0.6868 |  |
| distortion_should_statements | 0.175 (1.377) | 0.171 (1.134) | +0.004 | +0.004 | +0.003 | 0.8155 | 0.8936 |  |
| rate_positive_emotion | 8.153 (11.214) | 8.165 (9.650) | -0.001 | -0.001 | -0.036 | 0.4281 | 0.6388 |  |
| rate_dx_appetite_eating | 0.050 (0.610) | 0.049 (0.436) | +0.001 | +0.001 | -0.003 | 0.7140 | 0.8652 |  |
| distortion_mental_filtering | 0.000 (0.000) | 0.000 (0.000) | +0.000 | +0.000 | +0.000 | 1.0000 | 1.0000 |  |

## Distinctive vocabulary (data-driven; Monroe et al. 2008 weighted log-odds)

Rates are per 10,000 tokens. Hypothesis-generating: candidate markers not covered by the predefined lexicons.

### Unigrams -- over-represented in r/autism

| term | z | r/autism /10k | r/ADHD /10k |
|---|---|---|---|
| autism | +7.80 | 26.38 | 1.64 |
| autistic | +7.21 | 27.30 | 0.82 |
| she | +7.08 | 29.13 | 8.80 |
| her | +6.86 | 23.18 | 5.52 |
| he | +6.65 | 28.21 | 9.41 |
| people | +5.97 | 45.60 | 23.73 |
| we | +5.64 | 22.42 | 8.18 |
| him | +5.41 | 14.79 | 3.68 |
| who | +4.74 | 22.57 | 10.43 |
| de | +4.69 | 9.00 | 1.02 |
| mom | +4.66 | 9.00 | 1.23 |
| me | +4.64 | 121.08 | 92.26 |
| friends | +4.57 | 14.64 | 5.32 |
| because | +4.50 | 46.97 | 29.87 |
| know | +4.39 | 38.58 | 23.52 |
| his | +4.36 | 11.89 | 3.89 |
| they | +4.32 | 37.51 | 22.91 |
| talk | +4.30 | 13.27 | 4.91 |
| person | +4.13 | 13.42 | 5.32 |
| them | +4.10 | 29.13 | 16.98 |
| social | +4.01 | 11.59 | 4.30 |
| he's | +3.92 | 6.71 | 0.41 |
| friend | +3.92 | 7.62 | 1.84 |
| sensory | +3.73 | 7.17 | 1.84 |
| told | +3.72 | 11.74 | 4.91 |

### Unigrams -- over-represented in r/ADHD

| term | z | r/autism /10k | r/ADHD /10k |
|---|---|---|---|
| adhd | -12.85 | 9.61 | 57.48 |
| meds | -7.87 | 1.68 | 20.25 |
| medication | -7.27 | 0.76 | 20.25 |
| taking | -6.55 | 2.74 | 15.34 |
| take | -6.43 | 5.64 | 19.64 |
| work | -6.19 | 18.30 | 37.84 |
| day | -5.88 | 12.66 | 28.64 |
| focus | -5.21 | 1.37 | 9.21 |
| tired | -4.76 | 2.13 | 9.21 |
| morning | -4.47 | 0.76 | 6.55 |
| try | -4.31 | 7.47 | 16.36 |
| effects | -4.30 | 0.30 | 6.75 |
| tasks | -4.29 | 2.29 | 8.39 |
| first | -4.25 | 7.01 | 15.55 |
| starting | -4.04 | 1.98 | 7.36 |
| on | -4.02 | 53.52 | 72.41 |
| prescribed | -3.93 | 0.30 | 5.32 |
| done | -3.92 | 3.81 | 10.02 |
| reading | -3.92 | 2.13 | 7.36 |
| tips | -3.91 | 1.52 | 6.34 |
| working | -3.91 | 3.96 | 10.23 |
| generic | -3.88 | 0.46 | 4.91 |
| helped | -3.83 | 1.37 | 5.93 |
| do | -3.82 | 52.46 | 70.16 |
| mg | -3.78 | 0.00 | 20.46 |

### Bigrams -- over-represented in r/autism

| term | z | r/autism /10k | r/ADHD /10k |
|---|---|---|---|
| my mom | +4.42 | 8.27 | 1.23 |
| to me | +3.95 | 11.80 | 4.53 |
| me and | +3.83 | 11.18 | 4.32 |
| at me | +3.39 | 5.51 | 1.23 |
| talk to | +3.31 | 6.28 | 1.85 |
| i know | +3.11 | 13.17 | 7.00 |
| told me | +3.09 | 4.90 | 1.23 |
| with autism | +3.04 | 4.29 | 0.21 |
| that they | +2.93 | 3.98 | 0.82 |
| sensory issues | +2.68 | 3.52 | 0.82 |
| of them | +2.68 | 3.52 | 0.82 |
| people in | +2.67 | 3.22 | 0.62 |
| i think | +2.62 | 9.04 | 4.73 |
| i don't | +2.61 | 35.39 | 26.55 |
| the way | +2.57 | 4.60 | 1.65 |
| she is | +2.55 | 2.76 | 0.41 |
| want to | +2.52 | 23.59 | 16.67 |
| we are | +2.49 | 2.60 | 0.21 |
| to know | +2.48 | 3.83 | 1.23 |
| to talk | +2.48 | 4.44 | 1.65 |
| me because | +2.42 | 2.45 | 0.21 |
| autistic and | +2.42 | 2.45 | 0.21 |
| tried to | +2.40 | 2.76 | 0.62 |
| a kid | +2.40 | 2.76 | 0.62 |
| autism and | +2.38 | 2.45 | 0.41 |

### Bigrams -- over-represented in r/ADHD

| term | z | r/autism /10k | r/ADHD /10k |
|---|---|---|---|
| with adhd | -5.57 | 1.69 | 10.70 |
| the day | -4.55 | 0.77 | 6.79 |
| my adhd | -4.42 | 0.61 | 6.38 |
| adhd and | -4.31 | 1.53 | 7.20 |
| do you | -4.03 | 6.59 | 14.41 |
| my meds | -3.80 | 0.31 | 4.94 |
| how do | -3.70 | 4.29 | 10.29 |
| to get | -3.57 | 9.04 | 16.67 |
| take it | -3.52 | 0.31 | 4.12 |
| have adhd | -3.47 | 0.61 | 4.12 |
| i take | -3.42 | 0.15 | 4.73 |
| adhd i | -3.35 | 0.31 | 3.70 |
| time to | -3.34 | 0.92 | 4.32 |
| my psychiatrist | -3.24 | 0.77 | 3.91 |
| try to | -3.19 | 4.29 | 9.26 |
| i've been | -3.13 | 7.05 | 12.97 |
| i took | -3.13 | 0.46 | 3.29 |
| my work | -3.13 | 0.46 | 3.29 |
| seems to | -3.08 | 0.92 | 3.91 |
| side effects | -3.08 | 0.15 | 3.50 |
| to work | -3.07 | 2.76 | 6.79 |
| a day | -3.02 | 1.23 | 4.32 |
| the morning | -3.01 | 0.15 | 3.29 |
| been on | -3.01 | 0.15 | 3.29 |
| for adhd | -3.01 | 0.46 | 3.09 |

## Circadian posting profile (UTC)

Night = 22:00-05:59 UTC. Between-group comparison only (poster timezones unknown).

- r/autism night-posting share: **40.1%** (n=297)
- r/ADHD night-posting share: **26.3%** (n=300)
- Two-proportion test: p = 0.0004

## Author-level robustness check

Post-level significant features re-tested with the *author* (mean of their documents) as the unit of analysis. Effects that survive here are not driven by a few prolific posters.

| Feature | d (author level) | r_rb | p | n authors |
|---|---|---|---|---|
| rate_social | +0.670 | +0.386 | <0.0001 | 281 vs 290 |
| rate_body_health | -0.581 | -0.348 | <0.0001 | 281 vs 290 |
| rate_pronoun_3rd | +0.493 | +0.268 | <0.0001 | 281 vs 290 |
| repeated_bigram_prop | +0.350 | +0.201 | <0.0001 | 281 vs 290 |
| rate_cognitive_process | +0.329 | +0.185 | 0.0001 | 281 vs 290 |
| compression_ratio | -0.306 | -0.225 | <0.0001 | 264 vs 290 |
| norm_entropy | -0.312 | -0.162 | 0.0008 | 281 vs 290 |
| self_other_ratio | -0.276 | -0.186 | 0.0001 | 280 vs 290 |
| rate_allcaps | -0.281 | -0.238 | <0.0001 | 281 vs 290 |
| type_token_ratio | -0.285 | -0.183 | 0.0002 | 281 vs 290 |
| rate_dx_concentration | -0.263 | -0.045 | 0.0028 | 281 vs 290 |
| rate_pronoun_1st_plural | +0.259 | +0.148 | <0.0001 | 281 vs 290 |
| mattr_50 | -0.227 | -0.130 | 0.0090 | 253 vs 290 |
| rate_anger_words | +0.218 | +0.109 | 0.0027 | 281 vs 290 |
| i_we_ratio | -0.210 | -0.151 | <0.0001 | 278 vs 290 |

## Inter-marker Spearman correlations (r/autism)

Convergent/discriminant validity of the markers within the target community.

| pair | rho |
|---|---|
| rate_pronoun_1st_singular ~ analytic_thinking | -0.500 |
| rate_pronoun_1st_singular ~ rate_negative_emotion | +0.362 |
| rate_negative_emotion ~ analytic_thinking | -0.324 |
| rate_absolutist ~ rate_negative_emotion | +0.242 |
| rate_absolutist ~ distortions_total | +0.237 |
| rate_absolutist ~ analytic_thinking | -0.213 |
| rate_dx_emptiness ~ rate_dx_suicidality | +0.208 |
| distortions_total ~ rate_dx_worry_rumination | +0.172 |
| rate_negative_emotion ~ rate_dx_emptiness | +0.166 |
| rate_pronoun_1st_singular ~ rate_absolutist | +0.162 |
| rate_absolutist ~ rate_dx_hopelessness | +0.149 |
| rate_negative_emotion ~ distortions_total | +0.143 |
| distortions_total ~ analytic_thinking | -0.140 |
| rate_dx_hopelessness ~ rate_dx_suicidality | +0.131 |
| rate_pronoun_1st_singular ~ distortions_total | +0.121 |
| rate_dx_worry_rumination ~ analytic_thinking | -0.121 |
| rate_negative_emotion ~ rate_dx_worry_rumination | +0.120 |
| rate_pronoun_1st_singular ~ rate_dx_suicidality | +0.116 |
| rate_absolutist ~ rate_dx_worry_rumination | +0.113 |
| rate_pronoun_1st_singular ~ rate_dx_worry_rumination | +0.098 |
| rate_dx_hopelessness ~ analytic_thinking | -0.073 |
| rate_dx_hopelessness ~ rate_dx_emptiness | +0.072 |
| rate_negative_emotion ~ rate_dx_suicidality | +0.070 |
| rate_dx_emptiness ~ analytic_thinking | -0.068 |
| rate_pronoun_1st_singular ~ rate_dx_hopelessness | +0.054 |
| rate_pronoun_1st_singular ~ rate_dx_emptiness | +0.051 |
| distortions_total ~ rate_dx_suicidality | -0.050 |
| rate_dx_worry_rumination ~ rate_dx_emptiness | +0.050 |
| distortions_total ~ rate_dx_hopelessness | +0.037 |
| rate_negative_emotion ~ rate_dx_hopelessness | +0.034 |
| rate_dx_worry_rumination ~ rate_dx_suicidality | -0.026 |
| rate_absolutist ~ rate_dx_emptiness | +0.022 |
| rate_dx_suicidality ~ analytic_thinking | -0.020 |
| rate_absolutist ~ rate_dx_suicidality | +0.018 |
| distortions_total ~ rate_dx_emptiness | +0.017 |
| rate_dx_hopelessness ~ rate_dx_worry_rumination | +0.004 |

## Descriptives -- r/autism

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 220.798 | 202.204 | 168.000 | 297 |
| sentence_count | 12.667 | 11.525 | 9.000 | 297 |
| words_per_sentence | 18.989 | 14.417 | 16.833 | 297 |
| sd_sentence_length | 13.179 | 19.911 | 10.090 | 297 |
| avg_word_length | 4.264 | 0.374 | 4.215 | 297 |
| rate_long_words | 172.618 | 53.685 | 166.667 | 297 |
| flesch_reading_ease | 65.937 | 16.901 | 67.930 | 297 |
| fk_grade_level | 8.780 | 5.619 | 7.970 | 297 |
| gunning_fog | 11.718 | 5.835 | 11.100 | 297 |
| smog | 10.639 | 2.232 | 10.500 | 297 |
| coleman_liau | 7.401 | 2.178 | 7.270 | 297 |
| ari | 8.151 | 7.149 | 7.250 | 297 |
| type_token_ratio | 0.632 | 0.123 | 0.621 | 297 |
| mattr_50 | 0.810 | 0.040 | 0.810 | 265 |
| mtld | 89.794 | 25.991 | 86.880 | 265 |
| hdd_42 | 0.838 | 0.033 | 0.839 | 265 |
| word_entropy | 6.228 | 0.827 | 6.323 | 297 |
| norm_entropy | 0.948 | 0.024 | 0.950 | 297 |
| compression_ratio | 0.510 | 0.055 | 0.499 | 277 |
| repeated_bigram_prop | 0.062 | 0.039 | 0.060 | 297 |
| rate_exclamations | 1.774 | 5.790 | 0.000 | 297 |
| rate_questions | 13.507 | 17.768 | 7.752 | 297 |
| rate_ellipses | 1.382 | 5.343 | 0.000 | 297 |
| rate_allcaps | 4.397 | 12.531 | 0.000 | 297 |
| rate_emoji | 1.258 | 4.621 | 0.000 | 297 |
| rate_articles | 45.556 | 23.216 | 43.011 | 297 |
| rate_prepositions | 109.903 | 31.313 | 109.756 | 297 |
| rate_aux_verbs | 80.557 | 30.112 | 80.994 | 297 |
| rate_common_adverbs | 46.210 | 25.678 | 45.643 | 297 |
| rate_conjunctions | 76.336 | 25.537 | 75.949 | 297 |
| rate_impersonal_pronouns | 60.627 | 29.082 | 57.971 | 297 |
| rate_intensifiers | 13.610 | 13.131 | 11.299 | 297 |
| analytic_thinking | 6.909 | 8.373 | 3.770 | 297 |
| i_we_ratio | 0.949 | 0.150 | 1.000 | 292 |
| self_other_ratio | 0.773 | 0.226 | 0.846 | 296 |
| sentence_initial_i | 0.326 | 0.214 | 0.333 | 297 |
| cohesion_adjacent_overlap | 0.038 | 0.045 | 0.027 | 297 |
| rate_connective_causal | 4.651 | 6.366 | 1.890 | 297 |
| rate_connective_adversative | 11.061 | 8.675 | 10.000 | 297 |
| rate_connective_temporal | 9.961 | 11.188 | 8.639 | 297 |
| rate_connective_additive | 2.883 | 5.513 | 0.000 | 297 |
| rate_absolutist | 12.288 | 12.510 | 10.050 | 297 |
| rate_pronoun_1st_singular | 94.376 | 41.442 | 97.744 | 297 |
| rate_pronoun_1st_plural | 3.127 | 7.731 | 0.000 | 297 |
| rate_pronoun_2nd | 9.380 | 16.896 | 0.000 | 297 |
| rate_pronoun_3rd | 16.390 | 21.170 | 9.091 | 297 |
| rate_negative_emotion | 9.752 | 12.166 | 6.431 | 297 |
| rate_positive_emotion | 8.153 | 11.214 | 4.975 | 297 |
| rate_anxiety_words | 4.085 | 7.566 | 0.000 | 297 |
| rate_anger_words | 2.669 | 6.107 | 0.000 | 297 |
| rate_sadness_words | 2.598 | 5.584 | 0.000 | 297 |
| rate_cognitive_process | 27.148 | 19.216 | 24.823 | 297 |
| rate_tentative | 6.314 | 7.964 | 3.509 | 297 |
| rate_certainty | 12.595 | 12.344 | 10.695 | 297 |
| rate_negations | 22.854 | 16.548 | 22.222 | 297 |
| rate_social | 24.762 | 22.611 | 20.833 | 297 |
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
| negativity_index | 1.598 | 16.526 | 0.000 | 297 |

## Descriptives -- r/ADHD

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 162.953 | 82.059 | 140.000 | 300 |
| sentence_count | 10.657 | 6.092 | 9.000 | 300 |
| words_per_sentence | 16.684 | 7.397 | 15.230 | 300 |
| sd_sentence_length | 11.370 | 9.956 | 9.152 | 300 |
| avg_word_length | 4.272 | 0.312 | 4.245 | 300 |
| rate_long_words | 178.014 | 48.808 | 172.261 | 300 |
| flesch_reading_ease | 67.922 | 11.639 | 69.280 | 300 |
| fk_grade_level | 7.931 | 3.121 | 7.550 | 300 |
| gunning_fog | 11.105 | 3.279 | 10.630 | 300 |
| smog | 10.604 | 1.964 | 10.375 | 300 |
| coleman_liau | 7.302 | 1.910 | 7.140 | 300 |
| ari | 7.033 | 3.825 | 6.520 | 300 |
| type_token_ratio | 0.662 | 0.085 | 0.660 | 300 |
| mattr_50 | 0.820 | 0.039 | 0.824 | 300 |
| mtld | 93.669 | 24.661 | 92.950 | 300 |
| hdd_42 | 0.843 | 0.030 | 0.850 | 300 |
| word_entropy | 6.252 | 0.477 | 6.226 | 300 |
| norm_entropy | 0.954 | 0.017 | 0.956 | 300 |
| compression_ratio | 0.525 | 0.040 | 0.521 | 300 |
| repeated_bigram_prop | 0.050 | 0.033 | 0.045 | 300 |
| rate_exclamations | 2.820 | 7.161 | 0.000 | 300 |
| rate_questions | 12.615 | 12.207 | 10.256 | 300 |
| rate_ellipses | 1.679 | 4.946 | 0.000 | 300 |
| rate_allcaps | 7.854 | 11.893 | 3.617 | 300 |
| rate_emoji | 0.785 | 3.607 | 0.000 | 300 |
| rate_articles | 43.183 | 19.079 | 41.667 | 300 |
| rate_prepositions | 116.504 | 29.664 | 115.746 | 300 |
| rate_aux_verbs | 78.959 | 26.119 | 77.773 | 300 |
| rate_common_adverbs | 46.048 | 22.416 | 45.947 | 300 |
| rate_conjunctions | 72.796 | 21.496 | 72.144 | 300 |
| rate_impersonal_pronouns | 60.170 | 25.222 | 58.086 | 300 |
| rate_intensifiers | 11.513 | 10.156 | 10.870 | 300 |
| analytic_thinking | 7.928 | 7.867 | 6.470 | 300 |
| i_we_ratio | 0.977 | 0.104 | 1.000 | 300 |
| self_other_ratio | 0.836 | 0.199 | 0.909 | 300 |
| sentence_initial_i | 0.313 | 0.183 | 0.300 | 300 |
| cohesion_adjacent_overlap | 0.032 | 0.030 | 0.024 | 300 |
| rate_connective_causal | 3.468 | 5.358 | 0.000 | 300 |
| rate_connective_adversative | 11.729 | 9.359 | 11.236 | 300 |
| rate_connective_temporal | 10.346 | 9.904 | 9.280 | 300 |
| rate_connective_additive | 2.464 | 4.118 | 0.000 | 300 |
| rate_absolutist | 13.654 | 12.367 | 11.315 | 300 |
| rate_pronoun_1st_singular | 93.747 | 34.309 | 95.441 | 300 |
| rate_pronoun_1st_plural | 1.454 | 5.355 | 0.000 | 300 |
| rate_pronoun_2nd | 10.131 | 17.366 | 2.759 | 300 |
| rate_pronoun_3rd | 7.965 | 13.514 | 0.000 | 300 |
| rate_negative_emotion | 7.820 | 10.995 | 3.739 | 300 |
| rate_positive_emotion | 8.165 | 9.650 | 6.400 | 300 |
| rate_anxiety_words | 3.839 | 7.443 | 0.000 | 300 |
| rate_anger_words | 1.506 | 4.413 | 0.000 | 300 |
| rate_sadness_words | 2.796 | 5.936 | 0.000 | 300 |
| rate_cognitive_process | 21.240 | 15.553 | 19.351 | 300 |
| rate_tentative | 6.252 | 7.632 | 3.704 | 300 |
| rate_certainty | 13.456 | 12.165 | 11.450 | 300 |
| rate_negations | 20.889 | 13.822 | 20.602 | 300 |
| rate_social | 12.715 | 14.753 | 8.811 | 300 |
| rate_body_health | 19.433 | 21.168 | 14.223 | 300 |
| rate_death | 0.246 | 1.581 | 0.000 | 300 |
| rate_focus_past | 14.735 | 15.541 | 11.091 | 300 |
| rate_focus_present | 21.971 | 16.047 | 19.512 | 300 |
| rate_focus_future | 4.452 | 7.537 | 0.000 | 300 |
| rate_swear | 0.476 | 1.790 | 0.000 | 300 |
| rate_dx_anhedonia | 0.216 | 1.613 | 0.000 | 300 |
| rate_dx_hopelessness | 0.264 | 1.653 | 0.000 | 300 |
| rate_dx_worthlessness_guilt | 0.262 | 1.360 | 0.000 | 300 |
| rate_dx_fatigue_energy | 0.840 | 3.046 | 0.000 | 300 |
| rate_dx_sleep_disturbance | 0.444 | 3.880 | 0.000 | 300 |
| rate_dx_appetite_eating | 0.049 | 0.436 | 0.000 | 300 |
| rate_dx_concentration | 0.424 | 2.054 | 0.000 | 300 |
| rate_dx_psychomotor_restless | 0.221 | 1.341 | 0.000 | 300 |
| rate_dx_irritability | 0.094 | 0.981 | 0.000 | 300 |
| rate_dx_panic_somatic | 0.152 | 1.098 | 0.000 | 300 |
| rate_dx_worry_rumination | 0.324 | 1.531 | 0.000 | 300 |
| rate_dx_emptiness | 0.221 | 1.516 | 0.000 | 300 |
| rate_dx_identity_disturbance | 0.061 | 0.695 | 0.000 | 300 |
| rate_dx_abandonment | 0.108 | 1.079 | 0.000 | 300 |
| rate_dx_dissociation | 0.096 | 0.937 | 0.000 | 300 |
| rate_dx_emotional_dysregulation | 0.177 | 1.120 | 0.000 | 300 |
| rate_dx_impulsivity | 0.104 | 0.687 | 0.000 | 300 |
| rate_dx_self_harm | 0.014 | 0.244 | 0.000 | 300 |
| rate_dx_suicidality | 0.000 | 0.000 | 0.000 | 300 |
| rate_dx_burdensomeness | 0.013 | 0.233 | 0.000 | 300 |
| rate_dx_thwarted_belonging | 0.093 | 0.625 | 0.000 | 300 |
| rate_dx_trauma_ptsd | 0.123 | 0.879 | 0.000 | 300 |
| rate_dx_paranoia_persecution | 0.036 | 0.445 | 0.000 | 300 |
| rate_dx_obsessions_compulsions | 0.216 | 1.549 | 0.000 | 300 |
| rate_dx_mania_activation | 0.083 | 0.843 | 0.000 | 300 |
| rate_dx_substance_use | 0.748 | 4.450 | 0.000 | 300 |
| distortion_catastrophizing | 0.047 | 0.813 | 0.000 | 300 |
| distortion_dichotomous_reasoning | 0.482 | 1.871 | 0.000 | 300 |
| distortion_disqualifying_positive | 0.021 | 0.372 | 0.000 | 300 |
| distortion_emotional_reasoning | 0.047 | 0.581 | 0.000 | 300 |
| distortion_fortune_telling | 0.026 | 0.458 | 0.000 | 300 |
| distortion_labeling | 0.045 | 0.645 | 0.000 | 300 |
| distortion_magnification | 0.099 | 0.934 | 0.000 | 300 |
| distortion_mental_filtering | 0.000 | 0.000 | 0.000 | 300 |
| distortion_mindreading | 0.069 | 0.860 | 0.000 | 300 |
| distortion_overgeneralizing | 0.295 | 1.695 | 0.000 | 300 |
| distortion_personalizing | 0.000 | 0.000 | 0.000 | 300 |
| distortion_should_statements | 0.171 | 1.134 | 0.000 | 300 |
| distortions_total | 1.304 | 3.513 | 0.000 | 300 |
| rigidity_index | 20.857 | 25.042 | 17.242 | 300 |
| negativity_index | -0.345 | 15.212 | 0.000 | 300 |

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
