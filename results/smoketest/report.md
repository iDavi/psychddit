# psychddit report -- r/BPD vs. r/CasualConversation

Generated: 2026-06-11 04:41 UTC  
Parameters: `{"limit": 150, "sort": "new", "time": "all", "comments": 150, "min_words": 10, "unit": "post", "boot": 1000, "vader": false, "custom_lexicons": null}`  
Documents analyzed: r/BPD n=279, r/CasualConversation n=270

## Methods

Post title + body (comment body for comments) were concatenated; markdown, URLs, code blocks and quoted text were removed. Tokens are lowercase alphabetic strings (apostrophes preserved). All `rate_*` and `distortion_*` features are occurrences per 1,000 tokens. MTLD/HD-D/MATTR reported only for documents with >= 50 tokens. Group tests: Mann-Whitney U (two-sided, tie-corrected), Cohen's d, Hedges' g, rank-biserial r (= Cliff's delta), Benjamini-Hochberg FDR across all features. Lexicon provenance and citations: lexicons.py.

## Clinical symptom-domain profile (r/BPD relative to r/CasualConversation)

DSM-5/RDoC-mapped domain lexicons; bar = Cohen's d (# = 0.125 d). `*` q<.05, `**` q<.01, `***` q<.001.

| Domain | r/BPD | r/CasualConversation | d | q | | effect |
|---|---|---|---|---|---|---|
| trauma_ptsd | 2.30 | 0.01 | +0.52 | <0.0001 | *** | `+####` |
| suicidality | 0.41 | 0.00 | +0.31 | <0.0001 | *** | `+##` |
| abandonment | 0.63 | 0.07 | +0.29 | <0.0001 | *** | `+##` |
| self_harm | 0.34 | 0.00 | +0.28 | <0.0001 | *** | `+##` |
| fatigue_energy | 0.43 | 0.00 | +0.23 | 0.0003 | *** | `+##` |
| paranoia_persecution | 0.36 | 0.00 | +0.23 | 0.0028 | ** | `+##` |
| emptiness | 0.66 | 0.00 | +0.22 | 0.0014 | ** | `+##` |
| impulsivity | 0.38 | 0.02 | +0.21 | 0.0037 | ** | `+##` |
| thwarted_belonging | 0.29 | 0.08 | +0.19 | 0.0013 | ** | `+##` |
| emotional_dysregulation | 0.52 | 0.03 | +0.19 | 0.0024 | ** | `+##` |
| worry_rumination | 0.31 | 0.11 | +0.18 | 0.0164 | * | `+#` |
| mania_activation | 0.08 | 0.00 | +0.17 | 0.0528 |  | `+#` |
| worthlessness_guilt | 0.91 | 0.35 | +0.16 | <0.0001 | *** | `+#` |
| psychomotor_restless | 0.04 | 0.00 | +0.14 | 0.1350 |  | `+#` |
| irritability | 0.02 | 0.00 | +0.12 | 0.2249 |  | `+#` |
| identity_disturbance | 0.11 | 0.03 | +0.12 | 0.1520 |  | `+#` |
| panic_somatic | 0.01 | 0.00 | +0.11 | 0.2249 |  | `+#` |
| anhedonia | 0.02 | 0.00 | +0.08 | 0.4241 |  | `+#` |
| obsessions_compulsions | 0.11 | 0.05 | +0.08 | 0.1520 |  | `+#` |
| dissociation | 0.11 | 0.05 | +0.07 | 0.4284 |  | `+#` |
| burdensomeness | 0.03 | 0.01 | +0.07 | 0.6631 |  | `+#` |
| hopelessness | 0.56 | 0.34 | +0.05 | 0.0032 | ** | `+` |
| appetite_eating | 0.22 | 0.17 | +0.03 | 0.8078 |  | `+` |
| concentration | 0.00 | 0.00 | +0.00 | 1.0000 |  | `+` |
| substance_use | 1.15 | 1.42 | -0.04 | 0.0399 | * | `-` |
| sleep_disturbance | 0.06 | 0.26 | -0.09 | 0.8078 |  | `-#` |

## Key markers -- effect sizes with bootstrap 95% CIs

| Marker | r/BPD mean | r/CasualConversation mean | diff [95% CI] | g | q |
|---|---|---|---|---|---|
| rate_pronoun_1st_singular | 90.344 | 68.315 | +22.029 [+13.879, +29.920] | +0.446 | <0.0001*** |
| rate_absolutist | 13.018 | 15.896 | -2.878 [-5.974, +0.341] | -0.152 | 0.9819 |
| rate_negative_emotion | 13.039 | 3.978 | +9.061 [+6.772, +11.522] | +0.625 | <0.0001*** |
| rate_positive_emotion | 13.511 | 14.578 | -1.066 [-4.598, +2.489] | -0.050 | 0.5552 |
| distortions_total | 1.501 | 0.444 | +1.057 [+0.418, +1.792] | +0.252 | <0.0001*** |
| rate_dx_hopelessness | 0.560 | 0.340 | +0.221 [-0.564, +0.848] | +0.053 | 0.0032** |
| rate_dx_suicidality | 0.408 | 0.000 | +0.408 [+0.212, +0.643] | +0.306 | <0.0001*** |
| rate_dx_emptiness | 0.664 | 0.004 | +0.660 [+0.238, +1.214] | +0.215 | 0.0014** |
| rate_dx_worry_rumination | 0.313 | 0.107 | +0.206 [+0.025, +0.397] | +0.178 | 0.0164* |
| analytic_thinking | 4.677 | 10.645 | -5.968 [-7.622, -4.511] | -0.607 | <0.0001*** |
| mtld | 85.709 | 88.887 | -3.177 [-10.300, +3.354] | -0.100 | 0.8532 |
| negativity_index | -0.472 | -10.600 | +10.127 [+5.751, +14.413] | +0.383 | <0.0001*** |

## Full comparison (per-document distributions)

Positive d = higher in r/BPD. Sorted by |d|.

| Feature | r/BPD mean (SD) | r/CasualConversation mean (SD) | d | g | r_rb | p | q | |
|---|---|---|---|---|---|---|---|---|
| rate_negative_emotion | 13.039 (16.537) | 3.978 (12.006) | +0.625 | +0.625 | +0.434 | <0.0001 | <0.0001 | *** |
| analytic_thinking | 4.677 (7.287) | 10.645 (11.870) | -0.608 | -0.607 | -0.321 | <0.0001 | <0.0001 | *** |
| compression_ratio | 0.527 (0.063) | 0.566 (0.064) | -0.600 | -0.599 | -0.337 | <0.0001 | <0.0001 | *** |
| norm_entropy | 0.957 (0.029) | 0.971 (0.021) | -0.586 | -0.585 | -0.305 | <0.0001 | <0.0001 | *** |
| word_count | 168.118 (179.704) | 86.278 (102.787) | +0.557 | +0.556 | +0.328 | <0.0001 | <0.0001 | *** |
| word_entropy | 5.798 (1.023) | 5.250 (0.969) | +0.549 | +0.548 | +0.322 | <0.0001 | <0.0001 | *** |
| type_token_ratio | 0.697 (0.162) | 0.779 (0.137) | -0.546 | -0.545 | -0.295 | <0.0001 | <0.0001 | *** |
| rate_articles | 39.158 (25.019) | 55.622 (35.462) | -0.538 | -0.537 | -0.337 | <0.0001 | <0.0001 | *** |
| rate_dx_trauma_ptsd | 2.305 (6.250) | 0.010 (0.168) | +0.515 | +0.514 | +0.215 | <0.0001 | <0.0001 | *** |
| rate_body_health | 10.076 (16.372) | 3.358 (10.790) | +0.483 | +0.482 | +0.367 | <0.0001 | <0.0001 | *** |
| sentence_count | 9.896 (9.990) | 5.959 (6.702) | +0.461 | +0.461 | +0.285 | <0.0001 | <0.0001 | *** |
| rate_anger_words | 3.181 (7.832) | 0.555 (2.211) | +0.453 | +0.453 | +0.218 | <0.0001 | <0.0001 | *** |
| rate_sadness_words | 4.633 (8.843) | 1.365 (5.174) | +0.449 | +0.449 | +0.264 | <0.0001 | <0.0001 | *** |
| rate_pronoun_1st_singular | 90.344 (51.054) | 68.315 (47.465) | +0.447 | +0.446 | +0.267 | <0.0001 | <0.0001 | *** |
| rate_anxiety_words | 3.669 (7.203) | 0.877 (5.121) | +0.445 | +0.445 | +0.280 | <0.0001 | <0.0001 | *** |
| rate_conjunctions | 80.887 (34.227) | 67.059 (36.243) | +0.392 | +0.392 | +0.253 | <0.0001 | <0.0001 | *** |
| negativity_index | -0.472 (27.973) | -10.600 (24.672) | +0.384 | +0.383 | +0.299 | <0.0001 | <0.0001 | *** |
| rate_pronoun_3rd | 23.941 (30.563) | 13.739 (23.802) | +0.372 | +0.371 | +0.249 | <0.0001 | <0.0001 | *** |
| rate_allcaps | 8.511 (18.349) | 3.005 (10.019) | +0.371 | +0.370 | +0.278 | <0.0001 | <0.0001 | *** |
| repeated_bigram_prop | 0.049 (0.048) | 0.033 (0.042) | +0.360 | +0.359 | +0.219 | <0.0001 | <0.0001 | *** |
| rate_dx_suicidality | 0.408 (1.867) | 0.000 (0.000) | +0.306 | +0.306 | +0.068 | <0.0001 | <0.0001 | *** |
| rate_swear | 2.659 (8.174) | 0.674 (4.119) | +0.305 | +0.305 | +0.154 | <0.0001 | <0.0001 | *** |
| rate_dx_abandonment | 0.626 (2.360) | 0.074 (1.217) | +0.293 | +0.292 | +0.107 | <0.0001 | <0.0001 | *** |
| rate_dx_self_harm | 0.343 (1.688) | 0.000 (0.000) | +0.285 | +0.284 | +0.065 | <0.0001 | <0.0001 | *** |
| words_per_sentence | 17.777 (12.882) | 15.020 (6.325) | +0.270 | +0.270 | +0.156 | 0.0015 | 0.0037 | ** |
| cohesion_adjacent_overlap | 0.028 (0.029) | 0.038 (0.048) | -0.267 | -0.267 | -0.053 | 0.3039 | 0.4012 |  |
| distortions_total | 1.501 (5.451) | 0.444 (2.261) | +0.252 | +0.252 | +0.122 | <0.0001 | <0.0001 | *** |
| rate_intensifiers | 16.422 (27.274) | 10.917 (15.395) | +0.248 | +0.247 | +0.150 | 0.0015 | 0.0037 | ** |
| sd_sentence_length | 10.219 (15.907) | 7.393 (6.038) | +0.233 | +0.233 | +0.196 | <0.0001 | 0.0002 | *** |
| rate_dx_fatigue_energy | 0.433 (2.629) | 0.004 (0.069) | +0.229 | +0.229 | +0.061 | <0.0001 | 0.0003 | *** |
| rate_dx_paranoia_persecution | 0.361 (2.228) | 0.000 (0.000) | +0.227 | +0.227 | +0.039 | 0.0010 | 0.0028 | ** |
| rate_cognitive_process | 24.174 (19.570) | 19.461 (22.138) | +0.226 | +0.225 | +0.182 | 0.0002 | 0.0006 | *** |
| rate_connective_causal | 4.085 (6.852) | 2.458 (7.861) | +0.221 | +0.221 | +0.250 | <0.0001 | <0.0001 | *** |
| rate_dx_emptiness | 0.664 (4.288) | 0.004 (0.069) | +0.216 | +0.215 | +0.050 | 0.0005 | 0.0014 | ** |
| rate_dx_impulsivity | 0.377 (2.330) | 0.018 (0.288) | +0.215 | +0.215 | +0.043 | 0.0015 | 0.0037 | ** |
| gunning_fog | 10.579 (5.431) | 9.639 (3.233) | +0.209 | +0.209 | +0.109 | 0.0277 | 0.0528 |  |
| sentence_initial_i | 0.314 (0.272) | 0.257 (0.274) | +0.208 | +0.208 | +0.145 | 0.0029 | 0.0068 | ** |
| fk_grade_level | 7.642 (5.194) | 6.768 (2.949) | +0.206 | +0.206 | +0.101 | 0.0412 | 0.0745 |  |
| ari | 6.889 (6.597) | 5.817 (3.570) | +0.201 | +0.201 | +0.097 | 0.0483 | 0.0829 |  |
| rate_negations | 25.527 (19.368) | 21.165 (24.390) | +0.198 | +0.198 | +0.203 | <0.0001 | 0.0001 | *** |
| rate_dx_thwarted_belonging | 0.288 (1.159) | 0.083 (0.963) | +0.193 | +0.193 | +0.060 | 0.0004 | 0.0013 | ** |
| rate_dx_emotional_dysregulation | 0.518 (3.497) | 0.034 (0.558) | +0.192 | +0.192 | +0.046 | 0.0009 | 0.0024 | ** |
| distortion_emotional_reasoning | 0.134 (1.016) | 0.000 (0.000) | +0.185 | +0.185 | +0.018 | 0.0273 | 0.0528 |  |
| distortion_personalizing | 0.071 (0.545) | 0.000 (0.000) | +0.182 | +0.182 | +0.022 | 0.0155 | 0.0326 | * |
| rate_certainty | 12.790 (15.320) | 16.347 (23.505) | -0.180 | -0.180 | -0.017 | 0.7290 | 0.8078 |  |
| rate_dx_worry_rumination | 0.313 (1.400) | 0.107 (0.827) | +0.178 | +0.178 | +0.046 | 0.0076 | 0.0164 | * |
| avg_word_length | 4.125 (0.366) | 4.190 (0.382) | -0.174 | -0.174 | -0.100 | 0.0435 | 0.0771 |  |
| rate_dx_mania_activation | 0.080 (0.656) | 0.000 (0.000) | +0.172 | +0.172 | +0.018 | 0.0273 | 0.0528 |  |
| rate_dx_worthlessness_guilt | 0.915 (3.546) | 0.354 (3.339) | +0.163 | +0.163 | +0.102 | <0.0001 | <0.0001 | *** |
| rate_pronoun_1st_plural | 3.448 (8.756) | 5.945 (20.269) | -0.161 | -0.161 | +0.076 | 0.0345 | 0.0647 |  |
| rigidity_index | 19.400 (29.313) | 25.637 (47.611) | -0.158 | -0.158 | -0.016 | 0.7451 | 0.8078 |  |
| rate_absolutist | 13.018 (14.518) | 15.896 (22.507) | -0.153 | -0.152 | +0.003 | 0.9437 | 0.9819 |  |
| rate_aux_verbs | 83.287 (33.840) | 77.574 (42.084) | +0.150 | +0.150 | +0.132 | 0.0073 | 0.0160 | * |
| distortion_dichotomous_reasoning | 0.570 (3.800) | 0.154 (1.308) | +0.146 | +0.145 | +0.049 | 0.0066 | 0.0149 | * |
| rate_questions | 8.612 (22.561) | 11.683 (19.802) | -0.145 | -0.144 | -0.090 | 0.0442 | 0.0771 |  |
| smog | 9.645 (2.755) | 9.266 (2.580) | +0.142 | +0.142 | +0.096 | 0.0525 | 0.0886 |  |
| rate_dx_psychomotor_restless | 0.038 (0.373) | 0.000 (0.000) | +0.142 | +0.142 | +0.011 | 0.0878 | 0.1350 |  |
| i_we_ratio | 0.949 (0.143) | 0.924 (0.201) | +0.141 | +0.141 | -0.068 | 0.0838 | 0.1328 |  |
| distortion_should_statements | 0.312 (2.911) | 0.026 (0.324) | +0.137 | +0.137 | +0.028 | 0.0227 | 0.0459 | * |
| rate_focus_future | 5.676 (12.132) | 4.144 (11.417) | +0.130 | +0.130 | +0.166 | <0.0001 | 0.0002 | *** |
| distortion_fortune_telling | 0.073 (0.835) | 0.000 (0.000) | +0.123 | +0.123 | +0.011 | 0.0878 | 0.1350 |  |
| distortion_mindreading | 0.000 (0.000) | 0.131 (1.542) | -0.121 | -0.121 | -0.011 | 0.0777 | 0.1271 |  |
| distortion_disqualifying_positive | 0.013 (0.153) | 0.000 (0.000) | +0.119 | +0.119 | +0.007 | 0.1638 | 0.2249 |  |
| rate_dx_irritability | 0.019 (0.229) | 0.000 (0.000) | +0.118 | +0.118 | +0.007 | 0.1638 | 0.2249 |  |
| rate_connective_temporal | 10.775 (13.839) | 9.102 (14.838) | +0.117 | +0.116 | +0.150 | 0.0012 | 0.0032 | ** |
| rate_connective_additive | 2.738 (6.365) | 1.933 (7.518) | +0.116 | +0.116 | +0.152 | <0.0001 | <0.0001 | *** |
| rate_dx_identity_disturbance | 0.111 (0.837) | 0.033 (0.451) | +0.115 | +0.115 | +0.018 | 0.1037 | 0.1520 |  |
| rate_impersonal_pronouns | 63.873 (31.854) | 59.777 (40.505) | +0.113 | +0.112 | +0.086 | 0.0810 | 0.1304 |  |
| distortion_magnification | 0.230 (2.071) | 0.057 (0.584) | +0.113 | +0.113 | +0.021 | 0.0916 | 0.1387 |  |
| rate_dx_panic_somatic | 0.011 (0.146) | 0.000 (0.000) | +0.110 | +0.109 | +0.007 | 0.1638 | 0.2249 |  |
| mtld | 85.709 (25.108) | 88.887 (38.758) | -0.100 | -0.100 | -0.016 | 0.7953 | 0.8532 |  |
| rate_long_words | 149.596 (56.574) | 155.233 (63.436) | -0.094 | -0.094 | -0.062 | 0.2115 | 0.2867 |  |
| rate_social | 20.915 (20.184) | 18.706 (26.950) | +0.093 | +0.093 | +0.154 | 0.0014 | 0.0036 | ** |
| flesch_reading_ease | 71.936 (16.614) | 73.295 (13.465) | -0.090 | -0.090 | -0.039 | 0.4237 | 0.5227 |  |
| rate_ellipses | 1.362 (5.866) | 2.044 (8.979) | -0.090 | -0.090 | +0.018 | 0.4993 | 0.5912 |  |
| rate_dx_sleep_disturbance | 0.060 (0.586) | 0.261 (3.128) | -0.090 | -0.090 | +0.003 | 0.7449 | 0.8078 |  |
| rate_exclamations | 4.809 (21.728) | 6.861 (26.701) | -0.084 | -0.084 | -0.054 | 0.0768 | 0.1271 |  |
| rate_dx_anhedonia | 0.016 (0.271) | 0.000 (0.000) | +0.084 | +0.084 | +0.004 | 0.3252 | 0.4241 |  |
| rate_connective_adversative | 11.424 (12.899) | 10.262 (15.180) | +0.083 | +0.083 | +0.134 | 0.0045 | 0.0103 | * |
| rate_dx_obsessions_compulsions | 0.115 (0.859) | 0.052 (0.609) | +0.083 | +0.083 | +0.018 | 0.1048 | 0.1520 |  |
| mattr_50 | 0.806 (0.039) | 0.810 (0.059) | -0.077 | -0.077 | -0.101 | 0.1015 | 0.1515 |  |
| rate_focus_past | 15.245 (18.538) | 16.868 (23.742) | -0.076 | -0.076 | +0.053 | 0.2600 | 0.3478 |  |
| rate_dx_dissociation | 0.107 (0.839) | 0.054 (0.547) | +0.075 | +0.075 | +0.010 | 0.3369 | 0.4284 |  |
| rate_common_adverbs | 51.164 (34.282) | 48.599 (37.141) | +0.072 | +0.072 | +0.045 | 0.3655 | 0.4591 |  |
| rate_emoji | 3.115 (15.647) | 4.309 (18.317) | -0.070 | -0.070 | -0.041 | 0.1330 | 0.1903 |  |
| rate_pronoun_2nd | 23.087 (39.399) | 20.600 (34.444) | +0.067 | +0.067 | +0.002 | 0.9686 | 0.9977 |  |
| rate_dx_burdensomeness | 0.034 (0.407) | 0.013 (0.209) | +0.067 | +0.066 | +0.003 | 0.5794 | 0.6631 |  |
| rate_dx_hopelessness | 0.560 (3.885) | 0.340 (4.454) | +0.053 | +0.053 | +0.053 | 0.0012 | 0.0032 | ** |
| hdd_42 | 0.835 (0.034) | 0.833 (0.048) | +0.051 | +0.051 | -0.014 | 0.8222 | 0.8731 |  |
| rate_positive_emotion | 13.511 (20.964) | 14.578 (21.549) | -0.050 | -0.050 | +0.035 | 0.4636 | 0.5552 |  |
| distortion_overgeneralizing | 0.063 (0.554) | 0.036 (0.505) | +0.050 | +0.050 | +0.007 | 0.4354 | 0.5276 |  |
| coleman_liau | 6.360 (2.459) | 6.469 (2.498) | -0.044 | -0.044 | -0.018 | 0.7130 | 0.8070 |  |
| rate_focus_present | 23.260 (21.358) | 24.329 (26.578) | -0.044 | -0.044 | +0.027 | 0.5786 | 0.6631 |  |
| rate_dx_substance_use | 1.147 (5.740) | 1.421 (8.636) | -0.038 | -0.038 | +0.050 | 0.0194 | 0.0399 | * |
| rate_prepositions | 107.725 (38.716) | 109.269 (50.184) | -0.035 | -0.034 | +0.004 | 0.9382 | 0.9819 |  |
| rate_dx_appetite_eating | 0.223 (2.513) | 0.169 (1.832) | +0.025 | +0.025 | +0.003 | 0.7365 | 0.8078 |  |
| rate_tentative | 6.408 (9.739) | 6.606 (12.582) | -0.018 | -0.018 | +0.093 | 0.0359 | 0.0660 |  |
| self_other_ratio | 0.657 (0.309) | 0.661 (0.321) | -0.015 | -0.015 | -0.031 | 0.5377 | 0.6293 |  |
| rate_death | 0.592 (3.948) | 0.552 (2.970) | +0.011 | +0.011 | +0.015 | 0.4263 | 0.5227 |  |
| distortion_catastrophizing | 0.034 (0.370) | 0.039 (0.634) | -0.009 | -0.009 | +0.007 | 0.3348 | 0.4284 |  |
| rate_dx_concentration | 0.000 (0.000) | 0.000 (0.000) | +0.000 | +0.000 | +0.000 | 1.0000 | 1.0000 |  |
| distortion_labeling | 0.000 (0.000) | 0.000 (0.000) | +0.000 | +0.000 | +0.000 | 1.0000 | 1.0000 |  |
| distortion_mental_filtering | 0.000 (0.000) | 0.000 (0.000) | +0.000 | +0.000 | +0.000 | 1.0000 | 1.0000 |  |

## Distinctive vocabulary (data-driven; Monroe et al. 2008 weighted log-odds)

Rates are per 10,000 tokens. Hypothesis-generating: candidate markers not covered by the predefined lexicons.

### Unigrams -- over-represented in r/BPD

| term | z | r/BPD /10k | r/CasualConversation /10k |
|---|---|---|---|
| me | +8.82 | 144.33 | 65.68 |
| i | +7.80 | 544.72 | 409.96 |
| feel | +7.54 | 65.24 | 19.75 |
| him | +6.88 | 50.31 | 13.74 |
| want | +6.04 | 39.65 | 11.16 |
| bpd | +5.35 | 47.33 | 0.00 |
| know | +5.14 | 49.89 | 22.75 |
| im | +5.11 | 21.96 | 1.72 |
| and | +5.08 | 349.22 | 277.31 |
| her | +4.93 | 31.34 | 10.73 |
| she | +4.90 | 33.05 | 12.02 |
| he | +4.63 | 55.00 | 29.19 |
| help | +4.44 | 17.27 | 3.00 |
| to | +4.11 | 330.88 | 273.88 |
| he's | +4.02 | 13.43 | 1.29 |
| relationship | +3.88 | 15.35 | 0.43 |
| with | +3.83 | 96.15 | 67.40 |
| partner | +3.80 | 12.15 | 1.72 |
| be | +3.70 | 59.48 | 37.78 |
| really | +3.67 | 33.05 | 17.17 |
| hurt | +3.39 | 10.87 | 0.43 |
| self | +3.39 | 10.02 | 1.72 |
| can | +3.38 | 32.62 | 18.03 |
| please | +3.34 | 10.45 | 0.43 |
| bad | +3.33 | 14.07 | 4.72 |

### Unigrams -- over-represented in r/CasualConversation

| term | z | r/BPD /10k | r/CasualConversation /10k |
|---|---|---|---|
| the | -9.37 | 191.88 | 304.79 |
| a | -5.96 | 175.89 | 242.54 |
| in | -4.88 | 91.25 | 131.36 |
| s | -4.67 | 1.28 | 10.73 |
| new | -4.65 | 7.46 | 21.03 |
| what's | -4.60 | 1.49 | 10.73 |
| city | -4.20 | 0.64 | 8.59 |
| today | -3.99 | 3.41 | 12.02 |
| real | -3.92 | 4.05 | 12.88 |
| many | -3.81 | 6.40 | 16.31 |
| movie | -3.72 | 0.85 | 6.87 |
| there | -3.64 | 15.78 | 29.19 |
| favorite | -3.58 | 0.85 | 6.44 |
| lol | -3.58 | 2.13 | 8.59 |
| you | -3.55 | 81.44 | 108.61 |
| learning | -3.52 | 0.64 | 6.01 |
| play | -3.52 | 0.64 | 6.01 |
| first | -3.52 | 7.89 | 17.60 |
| finally | -3.46 | 2.56 | 9.01 |
| watch | -3.43 | 0.85 | 6.01 |
| country | -3.39 | 0.43 | 5.58 |
| reading | -3.37 | 1.71 | 7.30 |
| tv | -3.28 | 0.21 | 6.01 |
| book | -3.22 | 0.64 | 5.15 |
| games | -3.13 | 0.43 | 4.72 |

### Bigrams -- over-represented in r/BPD

| term | z | r/BPD /10k | r/CasualConversation /10k |
|---|---|---|---|
| i feel | +5.01 | 31.53 | 10.42 |
| want to | +4.97 | 29.38 | 9.12 |
| to be | +4.29 | 25.95 | 9.55 |
| feel like | +3.97 | 23.59 | 9.12 |
| i know | +3.71 | 21.02 | 8.25 |
| don't want | +3.24 | 8.79 | 0.87 |
| me and | +3.11 | 13.94 | 5.21 |
| to do | +3.07 | 15.66 | 6.51 |
| me to | +3.06 | 10.51 | 3.04 |
| with bpd | +2.87 | 13.73 | 0.00 |
| no one | +2.85 | 6.86 | 0.87 |
| what to | +2.85 | 6.86 | 0.87 |
| right now | +2.75 | 6.86 | 1.30 |
| and i | +2.74 | 47.61 | 33.01 |
| i want | +2.73 | 12.44 | 5.21 |
| with him | +2.69 | 6.65 | 1.30 |
| i just | +2.69 | 21.66 | 12.16 |
| don't know | +2.67 | 12.22 | 5.21 |
| i really | +2.64 | 7.08 | 1.74 |
| my partner | +2.63 | 6.43 | 1.30 |
| him and | +2.63 | 6.43 | 1.30 |
| know what | +2.52 | 6.65 | 1.74 |
| do i | +2.45 | 7.08 | 2.17 |
| i get | +2.45 | 7.08 | 2.17 |
| because i | +2.43 | 12.01 | 5.65 |

### Bigrams -- over-represented in r/CasualConversation

| term | z | r/BPD /10k | r/CasualConversation /10k |
|---|---|---|---|
| one of | -3.65 | 2.79 | 9.99 |
| there is | -3.34 | 2.79 | 9.12 |
| in the | -3.33 | 15.66 | 27.80 |
| years ago | -3.14 | 1.07 | 5.65 |
| i love | -3.03 | 4.93 | 11.73 |
| and the | -3.01 | 6.43 | 13.90 |
| with the | -2.89 | 3.22 | 8.69 |
| my favorite | -2.77 | 0.21 | 3.91 |
| out there | -2.77 | 0.21 | 3.91 |
| do you | -2.75 | 5.15 | 11.29 |
| there are | -2.75 | 1.07 | 4.78 |
| i like | -2.75 | 1.07 | 4.78 |
| you think | -2.69 | 0.64 | 3.91 |
| i decided | -2.69 | 0.64 | 3.91 |
| a whole | -2.64 | 0.43 | 3.47 |
| would you | -2.64 | 0.21 | 3.47 |
| is a | -2.62 | 6.01 | 12.16 |
| of the | -2.62 | 11.80 | 19.98 |
| what is | -2.60 | 1.50 | 5.21 |
| a few | -2.57 | 4.29 | 9.55 |
| way to | -2.57 | 1.29 | 4.78 |
| when we | -2.54 | 1.07 | 4.34 |
| to eat | -2.49 | 0.21 | 3.04 |
| first time | -2.48 | 0.64 | 3.47 |
| are you | -2.48 | 0.64 | 3.47 |

## Circadian posting profile (UTC)

Night = 22:00-05:59 UTC. Between-group comparison only (poster timezones unknown).

- r/BPD night-posting share: **63.8%** (n=279)
- r/CasualConversation night-posting share: **60.0%** (n=270)
- Two-proportion test: p = 0.3593

## Author-level robustness check

Post-level significant features re-tested with the *author* (mean of their documents) as the unit of analysis. Effects that survive here are not driven by a few prolific posters.

| Feature | d (author level) | r_rb | p | n authors |
|---|---|---|---|---|
| rate_negative_emotion | +0.787 | +0.532 | <0.0001 | 213 vs 215 |
| analytic_thinking | -0.698 | -0.393 | <0.0001 | 213 vs 215 |
| compression_ratio | -0.624 | -0.356 | <0.0001 | 196 vs 168 |
| norm_entropy | -0.729 | -0.394 | <0.0001 | 213 vs 215 |
| word_count | +0.641 | +0.430 | <0.0001 | 213 vs 215 |
| word_entropy | +0.705 | +0.396 | <0.0001 | 213 vs 215 |
| type_token_ratio | -0.693 | -0.374 | <0.0001 | 213 vs 215 |
| rate_articles | -0.659 | -0.398 | <0.0001 | 213 vs 215 |
| rate_dx_trauma_ptsd | +0.533 | +0.263 | <0.0001 | 213 vs 215 |
| rate_body_health | +0.529 | +0.442 | <0.0001 | 213 vs 215 |
| sentence_count | +0.538 | +0.365 | <0.0001 | 213 vs 215 |
| rate_anger_words | +0.520 | +0.288 | <0.0001 | 213 vs 215 |
| rate_sadness_words | +0.545 | +0.334 | <0.0001 | 213 vs 215 |
| rate_pronoun_1st_singular | +0.644 | +0.363 | <0.0001 | 213 vs 215 |
| rate_anxiety_words | +0.647 | +0.361 | <0.0001 | 213 vs 215 |

## Inter-marker Spearman correlations (r/BPD)

Convergent/discriminant validity of the markers within the target community.

| pair | rho |
|---|---|
| rate_absolutist ~ distortions_total | +0.320 |
| rate_pronoun_1st_singular ~ analytic_thinking | -0.304 |
| rate_pronoun_1st_singular ~ mtld | -0.297 |
| rate_pronoun_1st_singular ~ rate_absolutist | +0.269 |
| analytic_thinking ~ mtld | +0.254 |
| rate_pronoun_1st_singular ~ rate_negative_emotion | +0.240 |
| rate_absolutist ~ analytic_thinking | -0.236 |
| rate_pronoun_1st_singular ~ rate_dx_hopelessness | +0.217 |
| rate_negative_emotion ~ analytic_thinking | -0.202 |
| rate_absolutist ~ rate_negative_emotion | +0.200 |
| rate_pronoun_1st_singular ~ distortions_total | +0.187 |
| distortions_total ~ rate_dx_hopelessness | +0.172 |
| rate_negative_emotion ~ distortions_total | +0.170 |
| distortions_total ~ rate_dx_worry_rumination | +0.170 |
| rate_pronoun_1st_singular ~ rate_dx_worry_rumination | +0.166 |
| distortions_total ~ rate_dx_suicidality | +0.154 |
| rate_absolutist ~ rate_dx_hopelessness | +0.151 |
| rate_negative_emotion ~ rate_dx_emptiness | +0.150 |
| rate_absolutist ~ rate_dx_worry_rumination | +0.149 |
| rate_negative_emotion ~ rate_dx_hopelessness | +0.137 |
| rate_negative_emotion ~ rate_dx_worry_rumination | +0.121 |
| rate_negative_emotion ~ rate_dx_suicidality | +0.110 |
| rate_dx_worry_rumination ~ analytic_thinking | -0.106 |
| rate_dx_hopelessness ~ analytic_thinking | -0.103 |
| rate_absolutist ~ rate_dx_suicidality | +0.096 |
| rate_absolutist ~ rate_dx_emptiness | +0.093 |
| distortions_total ~ analytic_thinking | -0.085 |
| rate_dx_emptiness ~ mtld | -0.077 |
| rate_dx_emptiness ~ rate_dx_suicidality | +0.069 |
| rate_dx_hopelessness ~ rate_dx_emptiness | +0.065 |
| rate_dx_worry_rumination ~ rate_dx_emptiness | +0.064 |
| distortions_total ~ mtld | -0.058 |
| rate_dx_hopelessness ~ mtld | -0.055 |
| rate_dx_hopelessness ~ rate_dx_worry_rumination | +0.054 |
| rate_dx_emptiness ~ analytic_thinking | -0.053 |
| rate_dx_hopelessness ~ rate_dx_suicidality | +0.051 |
| distortions_total ~ rate_dx_emptiness | +0.046 |
| rate_pronoun_1st_singular ~ rate_dx_suicidality | +0.039 |
| rate_pronoun_1st_singular ~ rate_dx_emptiness | +0.029 |
| rate_negative_emotion ~ mtld | -0.023 |
| rate_dx_worry_rumination ~ rate_dx_suicidality | -0.019 |
| rate_dx_worry_rumination ~ mtld | +0.012 |
| rate_dx_suicidality ~ analytic_thinking | -0.012 |
| rate_absolutist ~ mtld | +0.007 |
| rate_dx_suicidality ~ mtld | -0.002 |

## Descriptives -- r/BPD

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 168.118 | 179.704 | 105.000 | 279 |
| sentence_count | 9.896 | 9.990 | 7.000 | 279 |
| words_per_sentence | 17.777 | 12.882 | 16.000 | 279 |
| sd_sentence_length | 10.219 | 15.907 | 8.358 | 279 |
| avg_word_length | 4.125 | 0.366 | 4.091 | 279 |
| rate_long_words | 149.596 | 56.574 | 146.875 | 279 |
| flesch_reading_ease | 71.936 | 16.614 | 71.200 | 279 |
| fk_grade_level | 7.642 | 5.194 | 7.220 | 279 |
| gunning_fog | 10.579 | 5.431 | 10.200 | 279 |
| smog | 9.645 | 2.755 | 9.850 | 279 |
| coleman_liau | 6.360 | 2.459 | 6.380 | 279 |
| ari | 6.889 | 6.597 | 6.410 | 279 |
| type_token_ratio | 0.697 | 0.162 | 0.694 | 279 |
| mattr_50 | 0.806 | 0.039 | 0.805 | 206 |
| mtld | 85.709 | 25.108 | 82.900 | 206 |
| hdd_42 | 0.835 | 0.034 | 0.838 | 206 |
| word_entropy | 5.798 | 1.023 | 5.943 | 279 |
| norm_entropy | 0.957 | 0.029 | 0.960 | 279 |
| compression_ratio | 0.527 | 0.063 | 0.520 | 224 |
| repeated_bigram_prop | 0.049 | 0.048 | 0.038 | 276 |
| rate_exclamations | 4.809 | 21.728 | 0.000 | 279 |
| rate_questions | 8.612 | 22.561 | 0.000 | 279 |
| rate_ellipses | 1.362 | 5.866 | 0.000 | 279 |
| rate_allcaps | 8.511 | 18.349 | 0.000 | 279 |
| rate_emoji | 3.115 | 15.647 | 0.000 | 279 |
| rate_articles | 39.158 | 25.019 | 36.697 | 279 |
| rate_prepositions | 107.725 | 38.716 | 106.061 | 279 |
| rate_aux_verbs | 83.287 | 33.840 | 84.211 | 279 |
| rate_common_adverbs | 51.164 | 34.282 | 47.619 | 279 |
| rate_conjunctions | 80.887 | 34.227 | 80.000 | 279 |
| rate_impersonal_pronouns | 63.873 | 31.854 | 61.538 | 279 |
| rate_intensifiers | 16.422 | 27.274 | 10.582 | 279 |
| analytic_thinking | 4.677 | 7.287 | 0.270 | 279 |
| i_we_ratio | 0.949 | 0.143 | 1.000 | 256 |
| self_other_ratio | 0.657 | 0.309 | 0.750 | 275 |
| sentence_initial_i | 0.314 | 0.272 | 0.286 | 279 |
| cohesion_adjacent_overlap | 0.028 | 0.029 | 0.021 | 257 |
| rate_connective_causal | 4.085 | 6.852 | 0.000 | 279 |
| rate_connective_adversative | 11.424 | 12.899 | 9.425 | 279 |
| rate_connective_temporal | 10.775 | 13.839 | 6.803 | 279 |
| rate_connective_additive | 2.738 | 6.365 | 0.000 | 279 |
| rate_absolutist | 13.018 | 14.518 | 9.615 | 279 |
| rate_pronoun_1st_singular | 90.344 | 51.054 | 99.174 | 279 |
| rate_pronoun_1st_plural | 3.448 | 8.756 | 0.000 | 279 |
| rate_pronoun_2nd | 23.087 | 39.399 | 0.000 | 279 |
| rate_pronoun_3rd | 23.941 | 30.563 | 13.652 | 279 |
| rate_negative_emotion | 13.039 | 16.537 | 9.524 | 279 |
| rate_positive_emotion | 13.511 | 20.964 | 8.130 | 279 |
| rate_anxiety_words | 3.669 | 7.203 | 0.000 | 279 |
| rate_anger_words | 3.181 | 7.832 | 0.000 | 279 |
| rate_sadness_words | 4.633 | 8.843 | 0.000 | 279 |
| rate_cognitive_process | 24.174 | 19.570 | 22.573 | 279 |
| rate_tentative | 6.408 | 9.739 | 0.000 | 279 |
| rate_certainty | 12.790 | 15.320 | 9.615 | 279 |
| rate_negations | 25.527 | 19.368 | 22.989 | 279 |
| rate_social | 20.915 | 20.184 | 19.231 | 279 |
| rate_body_health | 10.076 | 16.372 | 3.135 | 279 |
| rate_death | 0.592 | 3.948 | 0.000 | 279 |
| rate_focus_past | 15.245 | 18.538 | 9.524 | 279 |
| rate_focus_present | 23.260 | 21.358 | 20.202 | 279 |
| rate_focus_future | 5.676 | 12.132 | 0.000 | 279 |
| rate_swear | 2.659 | 8.174 | 0.000 | 279 |
| rate_dx_anhedonia | 0.016 | 0.271 | 0.000 | 279 |
| rate_dx_hopelessness | 0.560 | 3.885 | 0.000 | 279 |
| rate_dx_worthlessness_guilt | 0.915 | 3.546 | 0.000 | 279 |
| rate_dx_fatigue_energy | 0.433 | 2.629 | 0.000 | 279 |
| rate_dx_sleep_disturbance | 0.060 | 0.586 | 0.000 | 279 |
| rate_dx_appetite_eating | 0.223 | 2.513 | 0.000 | 279 |
| rate_dx_concentration | 0.000 | 0.000 | 0.000 | 279 |
| rate_dx_psychomotor_restless | 0.038 | 0.373 | 0.000 | 279 |
| rate_dx_irritability | 0.019 | 0.229 | 0.000 | 279 |
| rate_dx_panic_somatic | 0.011 | 0.146 | 0.000 | 279 |
| rate_dx_worry_rumination | 0.313 | 1.400 | 0.000 | 279 |
| rate_dx_emptiness | 0.664 | 4.288 | 0.000 | 279 |
| rate_dx_identity_disturbance | 0.111 | 0.837 | 0.000 | 279 |
| rate_dx_abandonment | 0.626 | 2.360 | 0.000 | 279 |
| rate_dx_dissociation | 0.107 | 0.839 | 0.000 | 279 |
| rate_dx_emotional_dysregulation | 0.518 | 3.497 | 0.000 | 279 |
| rate_dx_impulsivity | 0.377 | 2.330 | 0.000 | 279 |
| rate_dx_self_harm | 0.343 | 1.688 | 0.000 | 279 |
| rate_dx_suicidality | 0.408 | 1.867 | 0.000 | 279 |
| rate_dx_burdensomeness | 0.034 | 0.407 | 0.000 | 279 |
| rate_dx_thwarted_belonging | 0.288 | 1.159 | 0.000 | 279 |
| rate_dx_trauma_ptsd | 2.305 | 6.250 | 0.000 | 279 |
| rate_dx_paranoia_persecution | 0.361 | 2.228 | 0.000 | 279 |
| rate_dx_obsessions_compulsions | 0.115 | 0.859 | 0.000 | 279 |
| rate_dx_mania_activation | 0.080 | 0.656 | 0.000 | 279 |
| rate_dx_substance_use | 1.147 | 5.740 | 0.000 | 279 |
| distortion_catastrophizing | 0.034 | 0.370 | 0.000 | 279 |
| distortion_dichotomous_reasoning | 0.570 | 3.800 | 0.000 | 279 |
| distortion_disqualifying_positive | 0.013 | 0.153 | 0.000 | 279 |
| distortion_emotional_reasoning | 0.134 | 1.016 | 0.000 | 279 |
| distortion_fortune_telling | 0.073 | 0.835 | 0.000 | 279 |
| distortion_labeling | 0.000 | 0.000 | 0.000 | 279 |
| distortion_magnification | 0.230 | 2.071 | 0.000 | 279 |
| distortion_mental_filtering | 0.000 | 0.000 | 0.000 | 279 |
| distortion_mindreading | 0.000 | 0.000 | 0.000 | 279 |
| distortion_overgeneralizing | 0.063 | 0.554 | 0.000 | 279 |
| distortion_personalizing | 0.071 | 0.545 | 0.000 | 279 |
| distortion_should_statements | 0.312 | 2.911 | 0.000 | 279 |
| distortions_total | 1.501 | 5.451 | 0.000 | 279 |
| rigidity_index | 19.400 | 29.313 | 12.000 | 279 |
| negativity_index | -0.472 | 27.973 | 0.000 | 279 |

## Descriptives -- r/CasualConversation

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 86.278 | 102.787 | 56.500 | 270 |
| sentence_count | 5.959 | 6.702 | 4.000 | 270 |
| words_per_sentence | 15.020 | 6.325 | 14.000 | 270 |
| sd_sentence_length | 7.393 | 6.038 | 6.604 | 270 |
| avg_word_length | 4.190 | 0.382 | 4.162 | 270 |
| rate_long_words | 155.233 | 63.436 | 153.846 | 270 |
| flesch_reading_ease | 73.295 | 13.465 | 74.325 | 270 |
| fk_grade_level | 6.768 | 2.949 | 6.545 | 270 |
| gunning_fog | 9.639 | 3.233 | 9.450 | 270 |
| smog | 9.266 | 2.580 | 9.315 | 270 |
| coleman_liau | 6.469 | 2.498 | 6.480 | 270 |
| ari | 5.817 | 3.570 | 5.725 | 270 |
| type_token_ratio | 0.779 | 0.137 | 0.787 | 270 |
| mattr_50 | 0.810 | 0.059 | 0.816 | 154 |
| mtld | 88.887 | 38.758 | 83.525 | 154 |
| hdd_42 | 0.833 | 0.048 | 0.839 | 154 |
| word_entropy | 5.250 | 0.969 | 5.327 | 270 |
| norm_entropy | 0.971 | 0.021 | 0.975 | 270 |
| compression_ratio | 0.566 | 0.064 | 0.561 | 187 |
| repeated_bigram_prop | 0.033 | 0.042 | 0.018 | 269 |
| rate_exclamations | 6.861 | 26.701 | 0.000 | 270 |
| rate_questions | 11.683 | 19.802 | 0.000 | 270 |
| rate_ellipses | 2.044 | 8.979 | 0.000 | 270 |
| rate_allcaps | 3.005 | 10.019 | 0.000 | 270 |
| rate_emoji | 4.309 | 18.317 | 0.000 | 270 |
| rate_articles | 55.622 | 35.462 | 53.300 | 270 |
| rate_prepositions | 109.269 | 50.184 | 107.305 | 270 |
| rate_aux_verbs | 77.574 | 42.084 | 76.923 | 270 |
| rate_common_adverbs | 48.599 | 37.141 | 46.694 | 270 |
| rate_conjunctions | 67.059 | 36.243 | 63.830 | 270 |
| rate_impersonal_pronouns | 59.777 | 40.505 | 55.778 | 270 |
| rate_intensifiers | 10.917 | 15.395 | 0.000 | 270 |
| analytic_thinking | 10.645 | 11.870 | 6.975 | 270 |
| i_we_ratio | 0.924 | 0.201 | 1.000 | 237 |
| self_other_ratio | 0.661 | 0.321 | 0.714 | 254 |
| sentence_initial_i | 0.257 | 0.274 | 0.200 | 270 |
| cohesion_adjacent_overlap | 0.038 | 0.048 | 0.024 | 233 |
| rate_connective_causal | 2.458 | 7.861 | 0.000 | 270 |
| rate_connective_adversative | 10.262 | 15.180 | 0.000 | 270 |
| rate_connective_temporal | 9.102 | 14.838 | 0.000 | 270 |
| rate_connective_additive | 1.933 | 7.518 | 0.000 | 270 |
| rate_absolutist | 15.896 | 22.507 | 9.805 | 270 |
| rate_pronoun_1st_singular | 68.315 | 47.465 | 67.580 | 270 |
| rate_pronoun_1st_plural | 5.945 | 20.269 | 0.000 | 270 |
| rate_pronoun_2nd | 20.600 | 34.444 | 0.000 | 270 |
| rate_pronoun_3rd | 13.739 | 23.802 | 0.000 | 270 |
| rate_negative_emotion | 3.978 | 12.006 | 0.000 | 270 |
| rate_positive_emotion | 14.578 | 21.549 | 3.331 | 270 |
| rate_anxiety_words | 0.877 | 5.121 | 0.000 | 270 |
| rate_anger_words | 0.555 | 2.211 | 0.000 | 270 |
| rate_sadness_words | 1.365 | 5.174 | 0.000 | 270 |
| rate_cognitive_process | 19.461 | 22.138 | 14.252 | 270 |
| rate_tentative | 6.606 | 12.582 | 0.000 | 270 |
| rate_certainty | 16.347 | 23.505 | 9.594 | 270 |
| rate_negations | 21.165 | 24.390 | 15.810 | 270 |
| rate_social | 18.706 | 26.950 | 10.105 | 270 |
| rate_body_health | 3.358 | 10.790 | 0.000 | 270 |
| rate_death | 0.552 | 2.970 | 0.000 | 270 |
| rate_focus_past | 16.868 | 23.742 | 0.000 | 270 |
| rate_focus_present | 24.329 | 26.578 | 20.204 | 270 |
| rate_focus_future | 4.144 | 11.417 | 0.000 | 270 |
| rate_swear | 0.674 | 4.119 | 0.000 | 270 |
| rate_dx_anhedonia | 0.000 | 0.000 | 0.000 | 270 |
| rate_dx_hopelessness | 0.340 | 4.454 | 0.000 | 270 |
| rate_dx_worthlessness_guilt | 0.354 | 3.339 | 0.000 | 270 |
| rate_dx_fatigue_energy | 0.004 | 0.069 | 0.000 | 270 |
| rate_dx_sleep_disturbance | 0.261 | 3.128 | 0.000 | 270 |
| rate_dx_appetite_eating | 0.169 | 1.832 | 0.000 | 270 |
| rate_dx_concentration | 0.000 | 0.000 | 0.000 | 270 |
| rate_dx_psychomotor_restless | 0.000 | 0.000 | 0.000 | 270 |
| rate_dx_irritability | 0.000 | 0.000 | 0.000 | 270 |
| rate_dx_panic_somatic | 0.000 | 0.000 | 0.000 | 270 |
| rate_dx_worry_rumination | 0.107 | 0.827 | 0.000 | 270 |
| rate_dx_emptiness | 0.004 | 0.069 | 0.000 | 270 |
| rate_dx_identity_disturbance | 0.033 | 0.451 | 0.000 | 270 |
| rate_dx_abandonment | 0.074 | 1.217 | 0.000 | 270 |
| rate_dx_dissociation | 0.054 | 0.547 | 0.000 | 270 |
| rate_dx_emotional_dysregulation | 0.034 | 0.558 | 0.000 | 270 |
| rate_dx_impulsivity | 0.018 | 0.288 | 0.000 | 270 |
| rate_dx_self_harm | 0.000 | 0.000 | 0.000 | 270 |
| rate_dx_suicidality | 0.000 | 0.000 | 0.000 | 270 |
| rate_dx_burdensomeness | 0.013 | 0.209 | 0.000 | 270 |
| rate_dx_thwarted_belonging | 0.083 | 0.963 | 0.000 | 270 |
| rate_dx_trauma_ptsd | 0.010 | 0.168 | 0.000 | 270 |
| rate_dx_paranoia_persecution | 0.000 | 0.000 | 0.000 | 270 |
| rate_dx_obsessions_compulsions | 0.052 | 0.609 | 0.000 | 270 |
| rate_dx_mania_activation | 0.000 | 0.000 | 0.000 | 270 |
| rate_dx_substance_use | 1.421 | 8.636 | 0.000 | 270 |
| distortion_catastrophizing | 0.039 | 0.634 | 0.000 | 270 |
| distortion_dichotomous_reasoning | 0.154 | 1.308 | 0.000 | 270 |
| distortion_disqualifying_positive | 0.000 | 0.000 | 0.000 | 270 |
| distortion_emotional_reasoning | 0.000 | 0.000 | 0.000 | 270 |
| distortion_fortune_telling | 0.000 | 0.000 | 0.000 | 270 |
| distortion_labeling | 0.000 | 0.000 | 0.000 | 270 |
| distortion_magnification | 0.057 | 0.584 | 0.000 | 270 |
| distortion_mental_filtering | 0.000 | 0.000 | 0.000 | 270 |
| distortion_mindreading | 0.131 | 1.542 | 0.000 | 270 |
| distortion_overgeneralizing | 0.036 | 0.505 | 0.000 | 270 |
| distortion_personalizing | 0.000 | 0.000 | 0.000 | 270 |
| distortion_should_statements | 0.026 | 0.324 | 0.000 | 270 |
| distortions_total | 0.444 | 2.261 | 0.000 | 270 |
| rigidity_index | 25.637 | 47.611 | 9.350 | 270 |
| negativity_index | -10.600 | 24.672 | 0.000 | 270 |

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
