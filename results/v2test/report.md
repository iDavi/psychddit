# psychddit report -- r/BPD vs. r/CasualConversation

Generated: 2026-06-11 04:43 UTC  
Parameters: `{"limit": 100, "sort": "new,top", "time": "all", "comments": 100, "min_words": 10, "unit": "post", "boot": 1000, "vader": false, "custom_lexicons": null}`  
Documents analyzed: r/BPD n=284, r/CasualConversation n=278

## Methods

Post title + body (comment body for comments) were concatenated; markdown, URLs, code blocks and quoted text were removed. Tokens are lowercase alphabetic strings (apostrophes preserved). All `rate_*` and `distortion_*` features are occurrences per 1,000 tokens. MTLD/HD-D/MATTR reported only for documents with >= 50 tokens. Group tests: Mann-Whitney U (two-sided, tie-corrected), Cohen's d, Hedges' g, rank-biserial r (= Cliff's delta), Benjamini-Hochberg FDR across all features. Lexicon provenance and citations: lexicons.py.

## Clinical symptom-domain profile (r/BPD relative to r/CasualConversation)

DSM-5/RDoC-mapped domain lexicons; bar = Cohen's d (# = 0.125 d). `*` q<.05, `**` q<.01, `***` q<.001.

| Domain | r/BPD | r/CasualConversation | d | q | | effect |
|---|---|---|---|---|---|---|
| trauma_ptsd | 2.16 | 0.03 | +0.46 | <0.0001 | *** | `+####` |
| abandonment | 1.13 | 0.01 | +0.35 | <0.0001 | *** | `+###` |
| impulsivity | 0.51 | 0.00 | +0.27 | 0.0002 | *** | `+##` |
| self_harm | 0.44 | 0.01 | +0.25 | 0.0004 | *** | `+##` |
| emptiness | 0.56 | 0.05 | +0.25 | 0.0003 | *** | `+##` |
| worry_rumination | 0.40 | 0.11 | +0.23 | 0.0034 | ** | `+##` |
| suicidality | 0.85 | 0.14 | +0.22 | <0.0001 | *** | `+##` |
| fatigue_energy | 0.63 | 0.14 | +0.22 | 0.0020 | ** | `+##` |
| mania_activation | 0.13 | 0.00 | +0.21 | 0.0208 | * | `+##` |
| paranoia_persecution | 0.35 | 0.04 | +0.20 | 0.0197 | * | `+##` |
| identity_disturbance | 0.26 | 0.07 | +0.17 | 0.0546 |  | `+#` |
| psychomotor_restless | 0.11 | 0.00 | +0.17 | 0.0342 | * | `+#` |
| irritability | 0.04 | 0.00 | +0.15 | 0.0918 |  | `+#` |
| emotional_dysregulation | 0.70 | 0.13 | +0.15 | 0.1177 |  | `+#` |
| thwarted_belonging | 0.23 | 0.09 | +0.15 | 0.0130 | * | `+#` |
| hopelessness | 0.46 | 0.11 | +0.14 | 0.0088 | ** | `+#` |
| worthlessness_guilt | 0.87 | 0.42 | +0.14 | 0.0003 | *** | `+#` |
| dissociation | 0.23 | 0.08 | +0.14 | 0.1242 |  | `+#` |
| obsessions_compulsions | 0.26 | 0.06 | +0.13 | 0.1024 |  | `+#` |
| anhedonia | 0.02 | 0.00 | +0.12 | 0.1407 |  | `+#` |
| burdensomeness | 0.04 | 0.01 | +0.10 | 0.2676 |  | `+#` |
| panic_somatic | 0.03 | 0.00 | +0.09 | 0.2375 |  | `+#` |
| concentration | 0.05 | 0.01 | +0.07 | 0.6263 |  | `+#` |
| appetite_eating | 0.25 | 0.17 | +0.04 | 0.4274 |  | `+` |
| substance_use | 1.06 | 1.43 | -0.05 | 0.6263 |  | `-` |
| sleep_disturbance | 0.06 | 0.19 | -0.07 | 0.7643 |  | `-#` |

## Key markers -- effect sizes with bootstrap 95% CIs

| Marker | r/BPD mean | r/CasualConversation mean | diff [95% CI] | g | q |
|---|---|---|---|---|---|
| rate_pronoun_1st_singular | 91.017 | 73.596 | +17.421 [+10.066, +24.868] | +0.377 | <0.0001*** |
| rate_absolutist | 13.860 | 17.045 | -3.184 [-6.398, -0.220] | -0.175 | 0.5939 |
| rate_negative_emotion | 13.556 | 4.494 | +9.062 [+6.710, +11.450] | +0.626 | <0.0001*** |
| rate_positive_emotion | 11.517 | 16.503 | -4.986 [-7.791, -1.935] | -0.276 | 0.0545 |
| distortions_total | 1.312 | 1.115 | +0.198 [-0.541, +0.956] | +0.043 | 0.2560 |
| rate_dx_hopelessness | 0.465 | 0.112 | +0.353 [+0.000, +0.810] | +0.139 | 0.0088** |
| rate_dx_suicidality | 0.851 | 0.145 | +0.706 [+0.260, +1.222] | +0.223 | <0.0001*** |
| rate_dx_emptiness | 0.561 | 0.051 | +0.510 [+0.188, +0.865] | +0.247 | 0.0003*** |
| rate_dx_worry_rumination | 0.399 | 0.110 | +0.289 [+0.105, +0.518] | +0.228 | 0.0034** |
| analytic_thinking | 4.396 | 10.191 | -5.796 [-7.277, -4.397] | -0.650 | <0.0001*** |
| mtld | 86.042 | 85.549 | +0.493 [-4.855, +5.917] | +0.018 | 0.7643 |
| negativity_index | 2.040 | -12.009 | +14.048 [+9.933, +17.842] | +0.605 | <0.0001*** |

## Full comparison (per-document distributions)

Positive d = higher in r/BPD. Sorted by |d|.

| Feature | r/BPD mean (SD) | r/CasualConversation mean (SD) | d | g | r_rb | p | q | |
|---|---|---|---|---|---|---|---|---|
| rate_body_health | 10.410 (14.313) | 2.832 (6.955) | +0.671 | +0.670 | +0.377 | <0.0001 | <0.0001 | *** |
| analytic_thinking | 4.396 (6.438) | 10.191 (10.851) | -0.651 | -0.650 | -0.348 | <0.0001 | <0.0001 | *** |
| rate_negative_emotion | 13.556 (17.394) | 4.494 (10.643) | +0.627 | +0.626 | +0.398 | <0.0001 | <0.0001 | *** |
| negativity_index | 2.040 (23.352) | -12.009 (23.055) | +0.605 | +0.605 | +0.374 | <0.0001 | <0.0001 | *** |
| rate_articles | 40.307 (23.782) | 57.227 (32.583) | -0.594 | -0.593 | -0.367 | <0.0001 | <0.0001 | *** |
| rate_sadness_words | 4.803 (9.015) | 1.484 (4.315) | +0.468 | +0.467 | +0.225 | <0.0001 | <0.0001 | *** |
| rate_dx_trauma_ptsd | 2.159 (6.475) | 0.026 (0.266) | +0.463 | +0.462 | +0.195 | <0.0001 | <0.0001 | *** |
| rate_anger_words | 3.693 (8.014) | 1.050 (3.281) | +0.430 | +0.429 | +0.233 | <0.0001 | <0.0001 | *** |
| rate_anxiety_words | 3.319 (7.085) | 1.096 (3.683) | +0.393 | +0.392 | +0.184 | <0.0001 | <0.0001 | *** |
| rate_connective_causal | 4.860 (7.337) | 2.248 (6.478) | +0.377 | +0.377 | +0.268 | <0.0001 | <0.0001 | *** |
| rate_pronoun_1st_singular | 91.017 (48.533) | 73.596 (43.590) | +0.377 | +0.377 | +0.228 | <0.0001 | <0.0001 | *** |
| rate_conjunctions | 78.291 (29.244) | 67.264 (32.232) | +0.358 | +0.358 | +0.244 | <0.0001 | <0.0001 | *** |
| rate_dx_abandonment | 1.125 (4.419) | 0.014 (0.168) | +0.354 | +0.353 | +0.152 | <0.0001 | <0.0001 | *** |
| rate_cognitive_process | 25.946 (20.529) | 18.747 (20.355) | +0.352 | +0.352 | +0.243 | <0.0001 | <0.0001 | *** |
| gunning_fog | 10.521 (4.022) | 9.377 (3.219) | +0.313 | +0.313 | +0.196 | <0.0001 | 0.0003 | *** |
| rate_allcaps | 15.104 (56.165) | 2.811 (8.260) | +0.305 | +0.304 | +0.316 | <0.0001 | <0.0001 | *** |
| smog | 9.798 (2.361) | 9.096 (2.322) | +0.300 | +0.300 | +0.193 | <0.0001 | 0.0003 | *** |
| rate_negations | 26.122 (20.761) | 20.251 (20.834) | +0.282 | +0.282 | +0.214 | <0.0001 | <0.0001 | *** |
| rate_positive_emotion | 11.517 (15.275) | 16.503 (20.440) | -0.277 | -0.276 | -0.107 | 0.0249 | 0.0545 |  |
| words_per_sentence | 17.270 (9.417) | 15.016 (6.805) | +0.274 | +0.273 | +0.145 | 0.0030 | 0.0088 | ** |
| ari | 6.767 (4.883) | 5.604 (3.621) | +0.270 | +0.270 | +0.154 | 0.0016 | 0.0052 | ** |
| rate_dx_impulsivity | 0.505 (2.671) | 0.000 (0.000) | +0.266 | +0.266 | +0.060 | <0.0001 | 0.0002 | *** |
| fk_grade_level | 7.539 (3.849) | 6.640 (2.934) | +0.262 | +0.262 | +0.154 | 0.0015 | 0.0052 | ** |
| sd_sentence_length | 10.194 (10.121) | 7.812 (8.116) | +0.259 | +0.259 | +0.202 | <0.0001 | 0.0002 | *** |
| compression_ratio | 0.524 (0.070) | 0.542 (0.072) | -0.257 | -0.256 | -0.146 | 0.0063 | 0.0170 | * |
| rate_dx_self_harm | 0.442 (2.360) | 0.013 (0.221) | +0.254 | +0.254 | +0.060 | <0.0001 | 0.0004 | *** |
| rate_dx_emptiness | 0.561 (2.794) | 0.051 (0.792) | +0.247 | +0.247 | +0.067 | <0.0001 | 0.0003 | *** |
| type_token_ratio | 0.680 (0.163) | 0.719 (0.157) | -0.243 | -0.243 | -0.129 | 0.0081 | 0.0205 | * |
| word_entropy | 5.911 (1.023) | 5.659 (1.082) | +0.240 | +0.239 | +0.147 | 0.0026 | 0.0082 | ** |
| rate_dx_worry_rumination | 0.399 (1.578) | 0.110 (0.834) | +0.228 | +0.228 | +0.063 | 0.0010 | 0.0034 | ** |
| rate_dx_suicidality | 0.851 (4.126) | 0.145 (1.709) | +0.223 | +0.223 | +0.087 | <0.0001 | <0.0001 | *** |
| rate_aux_verbs | 81.456 (31.806) | 73.686 (39.274) | +0.218 | +0.217 | +0.188 | 0.0001 | 0.0004 | *** |
| rate_dx_fatigue_energy | 0.631 (2.959) | 0.139 (1.244) | +0.216 | +0.216 | +0.067 | 0.0006 | 0.0020 | ** |
| word_count | 192.180 (243.378) | 146.478 (174.773) | +0.215 | +0.215 | +0.148 | 0.0024 | 0.0078 | ** |
| rate_focus_past | 13.684 (16.864) | 17.737 (21.176) | -0.212 | -0.212 | -0.052 | 0.2732 | 0.3752 |  |
| rate_dx_mania_activation | 0.131 (0.890) | 0.000 (0.000) | +0.207 | +0.206 | +0.025 | 0.0085 | 0.0208 | * |
| rate_intensifiers | 15.263 (19.857) | 11.872 (14.041) | +0.197 | +0.197 | +0.091 | 0.0575 | 0.1057 |  |
| rate_dx_paranoia_persecution | 0.348 (2.183) | 0.037 (0.463) | +0.196 | +0.196 | +0.035 | 0.0076 | 0.0197 | * |
| flesch_reading_ease | 71.773 (13.439) | 74.205 (12.037) | -0.190 | -0.190 | -0.127 | 0.0094 | 0.0225 | * |
| repeated_bigram_prop | 0.057 (0.074) | 0.044 (0.065) | +0.178 | +0.178 | +0.130 | 0.0077 | 0.0197 | * |
| rate_absolutist | 13.860 (13.774) | 17.045 (21.776) | -0.175 | -0.175 | -0.033 | 0.4901 | 0.5939 |  |
| rate_dx_identity_disturbance | 0.256 (1.351) | 0.071 (0.652) | +0.174 | +0.174 | +0.035 | 0.0254 | 0.0546 |  |
| rate_dx_psychomotor_restless | 0.115 (0.979) | 0.000 (0.000) | +0.165 | +0.164 | +0.021 | 0.0149 | 0.0342 | * |
| rate_prepositions | 105.174 (34.351) | 111.272 (42.099) | -0.159 | -0.159 | -0.090 | 0.0656 | 0.1177 |  |
| rigidity_index | 21.754 (28.144) | 27.613 (44.239) | -0.158 | -0.158 | -0.030 | 0.5359 | 0.6263 |  |
| rate_dx_irritability | 0.036 (0.340) | 0.000 (0.000) | +0.151 | +0.150 | +0.014 | 0.0472 | 0.0918 |  |
| rate_dx_emotional_dysregulation | 0.699 (5.242) | 0.128 (0.848) | +0.151 | +0.151 | +0.035 | 0.0663 | 0.1177 |  |
| rate_ellipses | 1.225 (5.181) | 2.300 (8.822) | -0.149 | -0.149 | -0.028 | 0.3134 | 0.4192 |  |
| rate_dx_thwarted_belonging | 0.234 (1.050) | 0.086 (0.953) | +0.148 | +0.147 | +0.045 | 0.0045 | 0.0130 | * |
| rate_pronoun_2nd | 21.461 (32.949) | 17.045 (27.325) | +0.146 | +0.146 | +0.029 | 0.5367 | 0.6263 |  |
| rate_impersonal_pronouns | 63.159 (31.452) | 58.367 (35.596) | +0.143 | +0.143 | +0.114 | 0.0189 | 0.0423 | * |
| rate_certainty | 13.773 (14.737) | 16.391 (21.651) | -0.142 | -0.141 | -0.018 | 0.7005 | 0.7595 |  |
| rate_dx_hopelessness | 0.465 (3.388) | 0.112 (1.126) | +0.139 | +0.139 | +0.049 | 0.0029 | 0.0088 | ** |
| norm_entropy | 0.951 (0.064) | 0.959 (0.052) | -0.138 | -0.138 | -0.135 | 0.0057 | 0.0159 | * |
| rate_dx_worthlessness_guilt | 0.874 (3.376) | 0.418 (3.336) | +0.136 | +0.136 | +0.090 | <0.0001 | 0.0003 | *** |
| rate_dx_dissociation | 0.225 (1.288) | 0.083 (0.732) | +0.136 | +0.136 | +0.024 | 0.0731 | 0.1242 |  |
| sentence_count | 12.384 (18.094) | 10.331 (12.658) | +0.131 | +0.131 | +0.094 | 0.0533 | 0.1017 |  |
| distortion_disqualifying_positive | 0.014 (0.154) | 0.000 (0.000) | +0.131 | +0.131 | +0.011 | 0.0860 | 0.1407 |  |
| rate_swear | 6.333 (59.671) | 0.793 (3.229) | +0.130 | +0.130 | +0.137 | <0.0001 | <0.0001 | *** |
| rate_dx_obsessions_compulsions | 0.263 (2.109) | 0.059 (0.616) | +0.130 | +0.130 | +0.024 | 0.0547 | 0.1024 |  |
| rate_exclamations | 4.778 (21.505) | 7.763 (26.636) | -0.123 | -0.123 | -0.132 | 0.0002 | 0.0007 | *** |
| rate_death | 1.126 (5.774) | 0.561 (2.915) | +0.123 | +0.123 | +0.034 | 0.1208 | 0.1857 |  |
| coleman_liau | 6.521 (2.239) | 6.252 (2.241) | +0.120 | +0.120 | +0.089 | 0.0682 | 0.1190 |  |
| rate_dx_anhedonia | 0.025 (0.291) | 0.000 (0.000) | +0.119 | +0.119 | +0.011 | 0.0860 | 0.1407 |  |
| distortion_overgeneralizing | 0.039 (0.409) | 0.163 (1.449) | -0.117 | -0.117 | -0.001 | 0.9596 | 0.9786 |  |
| distortion_personalizing | 0.079 (0.610) | 0.022 (0.372) | +0.111 | +0.111 | +0.021 | 0.0357 | 0.0750 |  |
| distortion_should_statements | 0.333 (2.912) | 0.102 (0.949) | +0.106 | +0.106 | +0.021 | 0.1401 | 0.2123 |  |
| sentence_initial_i | 0.297 (0.256) | 0.271 (0.234) | +0.105 | +0.105 | +0.055 | 0.2523 | 0.3511 |  |
| distortion_fortune_telling | 0.030 (0.404) | 0.000 (0.000) | +0.105 | +0.105 | +0.007 | 0.1614 | 0.2375 |  |
| rate_connective_additive | 2.329 (6.059) | 1.734 (5.553) | +0.102 | +0.102 | +0.072 | 0.0396 | 0.0816 |  |
| rate_dx_burdensomeness | 0.044 (0.398) | 0.012 (0.206) | +0.099 | +0.099 | +0.010 | 0.1871 | 0.2676 |  |
| rate_connective_temporal | 10.692 (13.302) | 9.407 (13.351) | +0.096 | +0.096 | +0.084 | 0.0736 | 0.1242 |  |
| rate_dx_panic_somatic | 0.027 (0.402) | 0.000 (0.000) | +0.094 | +0.094 | +0.007 | 0.1614 | 0.2375 |  |
| rate_connective_adversative | 10.724 (11.972) | 9.649 (13.555) | +0.084 | +0.084 | +0.119 | 0.0125 | 0.0292 | * |
| rate_focus_present | 24.410 (20.550) | 22.552 (24.129) | +0.083 | +0.083 | +0.099 | 0.0424 | 0.0856 |  |
| distortion_labeling | 0.012 (0.203) | 0.000 (0.000) | +0.083 | +0.083 | +0.004 | 0.3225 | 0.4258 |  |
| rate_questions | 7.724 (20.976) | 9.320 (18.512) | -0.081 | -0.081 | -0.052 | 0.2314 | 0.3265 |  |
| hdd_42 | 0.835 (0.040) | 0.831 (0.065) | +0.079 | +0.079 | +0.011 | 0.8474 | 0.8728 |  |
| i_we_ratio | 0.939 (0.142) | 0.926 (0.182) | +0.079 | +0.079 | -0.025 | 0.5494 | 0.6263 |  |
| rate_pronoun_1st_plural | 4.758 (11.559) | 5.859 (17.468) | -0.075 | -0.074 | +0.039 | 0.3101 | 0.4192 |  |
| rate_pronoun_3rd | 21.881 (27.072) | 19.917 (28.266) | +0.071 | +0.071 | +0.078 | 0.0955 | 0.1536 |  |
| distortion_magnification | 0.229 (2.052) | 0.117 (1.034) | +0.069 | +0.069 | +0.014 | 0.3319 | 0.4274 |  |
| rate_dx_concentration | 0.049 (0.824) | 0.009 (0.109) | +0.068 | +0.067 | -0.004 | 0.5533 | 0.6263 |  |
| rate_social | 22.298 (21.273) | 20.728 (25.647) | +0.067 | +0.067 | +0.097 | 0.0449 | 0.0890 |  |
| rate_dx_sleep_disturbance | 0.055 (0.532) | 0.192 (2.866) | -0.067 | -0.067 | +0.003 | 0.7272 | 0.7643 |  |
| rate_emoji | 2.516 (10.686) | 3.084 (10.917) | -0.053 | -0.052 | -0.044 | 0.1204 | 0.1857 |  |
| rate_dx_substance_use | 1.059 (5.780) | 1.430 (8.617) | -0.051 | -0.051 | +0.012 | 0.5465 | 0.6263 |  |
| self_other_ratio | 0.674 (0.288) | 0.661 (0.279) | +0.047 | +0.046 | +0.044 | 0.3775 | 0.4801 |  |
| distortions_total | 1.312 (5.159) | 1.115 (4.027) | +0.043 | +0.043 | +0.042 | 0.1764 | 0.2560 |  |
| cohesion_adjacent_overlap | 0.035 (0.070) | 0.032 (0.039) | +0.040 | +0.040 | +0.022 | 0.6628 | 0.7340 |  |
| rate_dx_appetite_eating | 0.250 (2.527) | 0.166 (1.824) | +0.038 | +0.038 | +0.010 | 0.3320 | 0.4274 |  |
| distortion_mindreading | 0.062 (0.608) | 0.099 (1.444) | -0.034 | -0.034 | +0.007 | 0.4306 | 0.5344 |  |
| distortion_dichotomous_reasoning | 0.386 (3.599) | 0.476 (2.829) | -0.028 | -0.028 | -0.016 | 0.3937 | 0.4945 |  |
| avg_word_length | 4.153 (0.343) | 4.146 (0.345) | +0.022 | +0.022 | +0.025 | 0.6102 | 0.6832 |  |
| rate_focus_future | 5.499 (11.792) | 5.247 (10.610) | +0.022 | +0.022 | +0.029 | 0.5029 | 0.6023 |  |
| mtld | 86.042 (26.751) | 85.549 (28.566) | +0.018 | +0.018 | +0.020 | 0.7264 | 0.7643 |  |
| mattr_50 | 0.804 (0.046) | 0.803 (0.074) | +0.016 | +0.016 | -0.041 | 0.4705 | 0.5769 |  |
| rate_common_adverbs | 49.384 (30.110) | 48.890 (33.029) | +0.016 | +0.016 | +0.011 | 0.8197 | 0.8528 |  |
| distortion_emotional_reasoning | 0.071 (0.708) | 0.084 (1.014) | -0.015 | -0.015 | +0.003 | 0.6779 | 0.7428 |  |
| distortion_catastrophizing | 0.057 (0.540) | 0.052 (0.653) | +0.009 | +0.009 | +0.003 | 0.7251 | 0.7643 |  |
| rate_tentative | 5.879 (8.530) | 5.823 (10.164) | +0.006 | +0.006 | +0.071 | 0.1130 | 0.1790 |  |
| rate_long_words | 152.206 (55.147) | 152.387 (55.896) | -0.003 | -0.003 | +0.001 | 0.9886 | 0.9983 |  |
| distortion_mental_filtering | 0.000 (0.000) | 0.000 (0.000) | +0.000 | +0.000 | +0.000 | 1.0000 | 1.0000 |  |

## Distinctive vocabulary (data-driven; Monroe et al. 2008 weighted log-odds)

Rates are per 10,000 tokens. Hypothesis-generating: candidate markers not covered by the predefined lexicons.

### Unigrams -- over-represented in r/BPD

| term | z | r/BPD /10k | r/CasualConversation /10k |
|---|---|---|---|
| feel | +7.94 | 58.26 | 22.84 |
| me | +7.71 | 139.98 | 85.21 |
| want | +6.69 | 37.38 | 13.51 |
| bpd | +6.68 | 63.39 | 0.00 |
| because | +6.32 | 48.92 | 22.84 |
| myself | +5.61 | 29.68 | 11.79 |
| person | +5.48 | 21.80 | 6.88 |
| im | +5.39 | 16.12 | 0.74 |
| why | +5.38 | 23.64 | 8.35 |
| not | +5.35 | 65.04 | 39.05 |
| with | +5.26 | 93.63 | 62.62 |
| know | +5.24 | 46.35 | 25.05 |
| self | +5.12 | 13.19 | 1.96 |
| if | +5.08 | 53.87 | 31.43 |
| is | +4.96 | 116.35 | 83.50 |
| relationship | +4.93 | 13.01 | 2.46 |
| fuck | +4.83 | 11.73 | 1.72 |
| i | +4.82 | 513.75 | 447.19 |
| partner | +4.46 | 10.26 | 1.72 |
| or | +4.42 | 68.52 | 46.17 |
| help | +4.42 | 14.47 | 4.67 |
| feeling | +4.36 | 17.96 | 7.12 |
| can | +4.30 | 34.26 | 19.15 |
| fucking | +4.20 | 9.34 | 1.72 |
| do | +4.19 | 52.03 | 33.64 |

### Unigrams -- over-represented in r/CasualConversation

| term | z | r/BPD /10k | r/CasualConversation /10k |
|---|---|---|---|
| the | -9.50 | 211.44 | 308.93 |
| pop | -7.90 | 0.37 | 51.57 |
| a | -7.53 | 170.21 | 239.19 |
| edit | -6.58 | 5.50 | 22.10 |
| first | -5.69 | 6.78 | 20.87 |
| today | -5.41 | 4.95 | 16.94 |
| thank | -5.29 | 4.58 | 15.96 |
| was | -4.85 | 71.09 | 100.19 |
| school | -4.74 | 1.83 | 9.82 |
| little | -4.68 | 3.30 | 12.03 |
| thanks | -4.37 | 2.02 | 9.09 |
| few | -4.35 | 4.95 | 13.75 |
| in | -4.29 | 94.54 | 123.52 |
| year | -4.24 | 5.13 | 13.75 |
| wife | -4.10 | 0.37 | 7.12 |
| years | -3.94 | 12.46 | 23.33 |
| ago | -3.88 | 5.13 | 12.77 |
| comments | -3.86 | 2.20 | 8.10 |
| after | -3.79 | 11.36 | 21.36 |
| face | -3.78 | 1.10 | 6.14 |
| kids | -3.57 | 0.73 | 5.16 |
| his | -3.56 | 9.16 | 17.68 |
| got | -3.48 | 12.83 | 22.35 |
| day | -3.48 | 12.28 | 21.61 |
| guy | -3.46 | 2.75 | 8.10 |

### Bigrams -- over-represented in r/BPD

| term | z | r/BPD /10k | r/CasualConversation /10k |
|---|---|---|---|
| i feel | +6.05 | 28.18 | 9.40 |
| want to | +6.01 | 27.26 | 8.90 |
| feel like | +4.77 | 20.26 | 7.67 |
| with me | +4.03 | 8.84 | 1.73 |
| me and | +3.83 | 13.81 | 5.44 |
| i know | +3.78 | 18.60 | 8.90 |
| of this | +3.78 | 7.37 | 0.49 |
| is not | +3.61 | 6.63 | 0.49 |
| to be | +3.60 | 26.52 | 15.33 |
| don't want | +3.53 | 7.00 | 1.48 |
| do i | +3.52 | 6.63 | 1.24 |
| no one | +3.52 | 8.84 | 2.72 |
| i don't | +3.50 | 28.36 | 17.06 |
| with bpd | +3.48 | 17.31 | 0.00 |
| because of | +3.38 | 6.26 | 1.24 |
| if i | +3.33 | 12.71 | 5.69 |
| feel so | +3.30 | 5.71 | 0.99 |
| that i | +3.30 | 23.21 | 13.60 |
| do not | +3.22 | 5.16 | 0.49 |
| i do | +3.10 | 10.68 | 4.70 |
| why i | +3.09 | 5.16 | 0.99 |
| i want | +3.07 | 12.71 | 6.18 |
| a relationship | +2.99 | 4.42 | 0.49 |
| because i | +2.96 | 13.08 | 6.68 |
| just want | +2.92 | 4.24 | 0.49 |

### Bigrams -- over-represented in r/CasualConversation

| term | z | r/BPD /10k | r/CasualConversation /10k |
|---|---|---|---|
| pop pop | -5.78 | 0.00 | 51.18 |
| for the | -5.12 | 7.92 | 20.77 |
| thank you | -4.68 | 4.24 | 13.60 |
| a few | -4.62 | 3.13 | 11.62 |
| first time | -3.88 | 1.11 | 6.43 |
| my wife | -3.81 | 0.37 | 5.93 |
| one of | -3.78 | 3.87 | 10.63 |
| the first | -3.69 | 2.76 | 8.65 |
| years ago | -3.67 | 1.11 | 5.93 |
| a little | -3.53 | 2.21 | 7.42 |
| my mom | -3.36 | 0.37 | 4.45 |
| for all | -3.33 | 1.11 | 5.19 |
| today i | -3.22 | 1.84 | 6.18 |
| out there | -3.13 | 0.55 | 3.96 |
| day i | -3.11 | 0.92 | 4.45 |
| with the | -3.08 | 3.13 | 7.91 |
| decided to | -3.02 | 1.47 | 5.19 |
| my first | -2.98 | 0.92 | 4.20 |
| had no | -2.97 | 0.37 | 3.46 |
| edit i | -2.95 | 1.11 | 4.45 |
| my favorite | -2.85 | 0.37 | 3.21 |
| of you | -2.80 | 2.03 | 5.69 |
| i decided | -2.80 | 1.11 | 4.20 |
| i hope | -2.80 | 1.11 | 4.20 |
| for it | -2.77 | 1.29 | 4.45 |

## Circadian posting profile (UTC)

Night = 22:00-05:59 UTC. Between-group comparison only (poster timezones unknown).

- r/BPD night-posting share: **54.9%** (n=284)
- r/CasualConversation night-posting share: **48.9%** (n=278)
- Two-proportion test: p = 0.1539

## Author-level robustness check

Post-level significant features re-tested with the *author* (mean of their documents) as the unit of analysis. Effects that survive here are not driven by a few prolific posters.

| Feature | d (author level) | r_rb | p | n authors |
|---|---|---|---|---|
| rate_body_health | +0.764 | +0.431 | <0.0001 | 218 vs 226 |
| analytic_thinking | -0.717 | -0.412 | <0.0001 | 218 vs 226 |
| rate_negative_emotion | +0.681 | +0.459 | <0.0001 | 218 vs 226 |
| negativity_index | +0.594 | +0.368 | <0.0001 | 218 vs 226 |
| rate_articles | -0.685 | -0.418 | <0.0001 | 218 vs 226 |
| rate_sadness_words | +0.510 | +0.268 | <0.0001 | 218 vs 226 |
| rate_dx_trauma_ptsd | +0.454 | +0.218 | <0.0001 | 218 vs 226 |
| rate_anger_words | +0.491 | +0.276 | <0.0001 | 218 vs 226 |
| rate_anxiety_words | +0.449 | +0.235 | <0.0001 | 218 vs 226 |
| rate_connective_causal | +0.381 | +0.283 | <0.0001 | 218 vs 226 |
| rate_pronoun_1st_singular | +0.506 | +0.294 | <0.0001 | 218 vs 226 |
| rate_conjunctions | +0.406 | +0.259 | <0.0001 | 218 vs 226 |
| rate_dx_abandonment | +0.518 | +0.184 | <0.0001 | 218 vs 226 |
| rate_cognitive_process | +0.379 | +0.258 | <0.0001 | 218 vs 226 |
| gunning_fog | +0.327 | +0.194 | 0.0004 | 218 vs 226 |

## Inter-marker Spearman correlations (r/BPD)

Convergent/discriminant validity of the markers within the target community.

| pair | rho |
|---|---|
| rate_pronoun_1st_singular ~ analytic_thinking | -0.314 |
| rate_pronoun_1st_singular ~ mtld | -0.298 |
| rate_pronoun_1st_singular ~ rate_absolutist | +0.237 |
| analytic_thinking ~ mtld | +0.219 |
| rate_pronoun_1st_singular ~ rate_dx_hopelessness | +0.197 |
| rate_absolutist ~ distortions_total | +0.189 |
| rate_negative_emotion ~ rate_dx_emptiness | +0.178 |
| rate_dx_emptiness ~ rate_dx_suicidality | +0.172 |
| rate_negative_emotion ~ distortions_total | +0.168 |
| distortions_total ~ rate_dx_hopelessness | +0.167 |
| distortions_total ~ rate_dx_emptiness | +0.166 |
| rate_absolutist ~ rate_negative_emotion | +0.165 |
| distortions_total ~ rate_dx_worry_rumination | +0.165 |
| rate_pronoun_1st_singular ~ rate_negative_emotion | +0.161 |
| rate_negative_emotion ~ analytic_thinking | -0.157 |
| rate_dx_hopelessness ~ analytic_thinking | -0.154 |
| rate_dx_worry_rumination ~ rate_dx_emptiness | +0.149 |
| rate_pronoun_1st_singular ~ rate_dx_worry_rumination | +0.134 |
| rate_absolutist ~ rate_dx_worry_rumination | +0.127 |
| rate_absolutist ~ analytic_thinking | -0.122 |
| rate_negative_emotion ~ rate_dx_hopelessness | +0.119 |
| rate_absolutist ~ rate_dx_hopelessness | +0.109 |
| rate_negative_emotion ~ rate_dx_worry_rumination | +0.106 |
| rate_dx_worry_rumination ~ analytic_thinking | -0.093 |
| distortions_total ~ rate_dx_suicidality | +0.091 |
| rate_dx_hopelessness ~ rate_dx_emptiness | +0.090 |
| rate_dx_emptiness ~ mtld | -0.084 |
| rate_absolutist ~ rate_dx_emptiness | +0.078 |
| rate_dx_hopelessness ~ rate_dx_worry_rumination | +0.076 |
| rate_dx_hopelessness ~ mtld | -0.070 |
| rate_dx_suicidality ~ analytic_thinking | +0.068 |
| rate_absolutist ~ rate_dx_suicidality | +0.059 |
| rate_dx_worry_rumination ~ rate_dx_suicidality | +0.051 |
| rate_negative_emotion ~ rate_dx_suicidality | +0.047 |
| rate_pronoun_1st_singular ~ rate_dx_suicidality | -0.046 |
| rate_dx_suicidality ~ mtld | +0.044 |
| rate_pronoun_1st_singular ~ distortions_total | +0.039 |
| distortions_total ~ analytic_thinking | +0.032 |
| rate_negative_emotion ~ mtld | -0.024 |
| rate_dx_worry_rumination ~ mtld | -0.017 |
| rate_dx_hopelessness ~ rate_dx_suicidality | +0.011 |
| rate_pronoun_1st_singular ~ rate_dx_emptiness | +0.010 |
| rate_absolutist ~ mtld | +0.005 |
| rate_dx_emptiness ~ analytic_thinking | +0.005 |
| distortions_total ~ mtld | -0.001 |

## Descriptives -- r/BPD

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 192.180 | 243.378 | 115.000 | 284 |
| sentence_count | 12.384 | 18.094 | 7.000 | 284 |
| words_per_sentence | 17.270 | 9.417 | 15.500 | 284 |
| sd_sentence_length | 10.194 | 10.121 | 8.535 | 284 |
| avg_word_length | 4.153 | 0.343 | 4.133 | 284 |
| rate_long_words | 152.206 | 55.147 | 153.846 | 284 |
| flesch_reading_ease | 71.773 | 13.439 | 71.305 | 284 |
| fk_grade_level | 7.539 | 3.849 | 7.190 | 284 |
| gunning_fog | 10.521 | 4.022 | 10.235 | 284 |
| smog | 9.798 | 2.361 | 9.890 | 284 |
| coleman_liau | 6.521 | 2.239 | 6.605 | 284 |
| ari | 6.767 | 4.883 | 6.385 | 284 |
| type_token_ratio | 0.680 | 0.163 | 0.676 | 284 |
| mattr_50 | 0.804 | 0.046 | 0.803 | 225 |
| mtld | 86.042 | 26.751 | 82.970 | 225 |
| hdd_42 | 0.835 | 0.040 | 0.840 | 225 |
| word_entropy | 5.911 | 1.023 | 5.997 | 284 |
| norm_entropy | 0.951 | 0.064 | 0.955 | 284 |
| compression_ratio | 0.524 | 0.070 | 0.525 | 244 |
| repeated_bigram_prop | 0.057 | 0.074 | 0.042 | 282 |
| rate_exclamations | 4.778 | 21.505 | 0.000 | 284 |
| rate_questions | 7.724 | 20.976 | 0.000 | 284 |
| rate_ellipses | 1.225 | 5.181 | 0.000 | 284 |
| rate_allcaps | 15.104 | 56.165 | 0.000 | 284 |
| rate_emoji | 2.516 | 10.686 | 0.000 | 284 |
| rate_articles | 40.307 | 23.782 | 37.408 | 284 |
| rate_prepositions | 105.174 | 34.351 | 105.972 | 284 |
| rate_aux_verbs | 81.456 | 31.806 | 81.840 | 284 |
| rate_common_adverbs | 49.384 | 30.110 | 47.532 | 284 |
| rate_conjunctions | 78.291 | 29.244 | 76.923 | 284 |
| rate_impersonal_pronouns | 63.159 | 31.452 | 61.072 | 284 |
| rate_intensifiers | 15.263 | 19.857 | 10.499 | 284 |
| analytic_thinking | 4.396 | 6.438 | 1.400 | 284 |
| i_we_ratio | 0.939 | 0.142 | 1.000 | 268 |
| self_other_ratio | 0.674 | 0.288 | 0.750 | 280 |
| sentence_initial_i | 0.297 | 0.256 | 0.258 | 284 |
| cohesion_adjacent_overlap | 0.035 | 0.070 | 0.023 | 266 |
| rate_connective_causal | 4.860 | 7.337 | 0.000 | 284 |
| rate_connective_adversative | 10.724 | 11.972 | 8.535 | 284 |
| rate_connective_temporal | 10.692 | 13.302 | 7.216 | 284 |
| rate_connective_additive | 2.329 | 6.059 | 0.000 | 284 |
| rate_absolutist | 13.860 | 13.774 | 11.220 | 284 |
| rate_pronoun_1st_singular | 91.017 | 48.533 | 94.582 | 284 |
| rate_pronoun_1st_plural | 4.758 | 11.559 | 0.000 | 284 |
| rate_pronoun_2nd | 21.461 | 32.949 | 5.473 | 284 |
| rate_pronoun_3rd | 21.881 | 27.072 | 13.245 | 284 |
| rate_negative_emotion | 13.556 | 17.394 | 10.170 | 284 |
| rate_positive_emotion | 11.517 | 15.275 | 8.230 | 284 |
| rate_anxiety_words | 3.319 | 7.085 | 0.000 | 284 |
| rate_anger_words | 3.693 | 8.014 | 0.000 | 284 |
| rate_sadness_words | 4.803 | 9.015 | 0.000 | 284 |
| rate_cognitive_process | 25.946 | 20.529 | 23.166 | 284 |
| rate_tentative | 5.879 | 8.530 | 2.284 | 284 |
| rate_certainty | 13.773 | 14.737 | 11.021 | 284 |
| rate_negations | 26.122 | 20.761 | 24.153 | 284 |
| rate_social | 22.298 | 21.273 | 19.790 | 284 |
| rate_body_health | 10.410 | 14.313 | 6.135 | 284 |
| rate_death | 1.126 | 5.774 | 0.000 | 284 |
| rate_focus_past | 13.684 | 16.864 | 8.399 | 284 |
| rate_focus_present | 24.410 | 20.550 | 20.913 | 284 |
| rate_focus_future | 5.499 | 11.792 | 0.000 | 284 |
| rate_swear | 6.333 | 59.671 | 0.000 | 284 |
| rate_dx_anhedonia | 0.025 | 0.291 | 0.000 | 284 |
| rate_dx_hopelessness | 0.465 | 3.388 | 0.000 | 284 |
| rate_dx_worthlessness_guilt | 0.874 | 3.376 | 0.000 | 284 |
| rate_dx_fatigue_energy | 0.631 | 2.959 | 0.000 | 284 |
| rate_dx_sleep_disturbance | 0.055 | 0.532 | 0.000 | 284 |
| rate_dx_appetite_eating | 0.250 | 2.527 | 0.000 | 284 |
| rate_dx_concentration | 0.049 | 0.824 | 0.000 | 284 |
| rate_dx_psychomotor_restless | 0.115 | 0.979 | 0.000 | 284 |
| rate_dx_irritability | 0.036 | 0.340 | 0.000 | 284 |
| rate_dx_panic_somatic | 0.027 | 0.402 | 0.000 | 284 |
| rate_dx_worry_rumination | 0.399 | 1.578 | 0.000 | 284 |
| rate_dx_emptiness | 0.561 | 2.794 | 0.000 | 284 |
| rate_dx_identity_disturbance | 0.256 | 1.351 | 0.000 | 284 |
| rate_dx_abandonment | 1.125 | 4.419 | 0.000 | 284 |
| rate_dx_dissociation | 0.225 | 1.288 | 0.000 | 284 |
| rate_dx_emotional_dysregulation | 0.699 | 5.242 | 0.000 | 284 |
| rate_dx_impulsivity | 0.505 | 2.671 | 0.000 | 284 |
| rate_dx_self_harm | 0.442 | 2.360 | 0.000 | 284 |
| rate_dx_suicidality | 0.851 | 4.126 | 0.000 | 284 |
| rate_dx_burdensomeness | 0.044 | 0.398 | 0.000 | 284 |
| rate_dx_thwarted_belonging | 0.234 | 1.050 | 0.000 | 284 |
| rate_dx_trauma_ptsd | 2.159 | 6.475 | 0.000 | 284 |
| rate_dx_paranoia_persecution | 0.348 | 2.183 | 0.000 | 284 |
| rate_dx_obsessions_compulsions | 0.263 | 2.109 | 0.000 | 284 |
| rate_dx_mania_activation | 0.131 | 0.890 | 0.000 | 284 |
| rate_dx_substance_use | 1.059 | 5.780 | 0.000 | 284 |
| distortion_catastrophizing | 0.057 | 0.540 | 0.000 | 284 |
| distortion_dichotomous_reasoning | 0.386 | 3.599 | 0.000 | 284 |
| distortion_disqualifying_positive | 0.014 | 0.154 | 0.000 | 284 |
| distortion_emotional_reasoning | 0.071 | 0.708 | 0.000 | 284 |
| distortion_fortune_telling | 0.030 | 0.404 | 0.000 | 284 |
| distortion_labeling | 0.012 | 0.203 | 0.000 | 284 |
| distortion_magnification | 0.229 | 2.052 | 0.000 | 284 |
| distortion_mental_filtering | 0.000 | 0.000 | 0.000 | 284 |
| distortion_mindreading | 0.062 | 0.608 | 0.000 | 284 |
| distortion_overgeneralizing | 0.039 | 0.409 | 0.000 | 284 |
| distortion_personalizing | 0.079 | 0.610 | 0.000 | 284 |
| distortion_should_statements | 0.333 | 2.912 | 0.000 | 284 |
| distortions_total | 1.312 | 5.159 | 0.000 | 284 |
| rigidity_index | 21.754 | 28.144 | 16.737 | 284 |
| negativity_index | 2.040 | 23.352 | 0.000 | 284 |

## Descriptives -- r/CasualConversation

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 146.478 | 174.773 | 89.000 | 278 |
| sentence_count | 10.331 | 12.658 | 6.000 | 278 |
| words_per_sentence | 15.016 | 6.805 | 14.000 | 278 |
| sd_sentence_length | 7.812 | 8.116 | 7.042 | 278 |
| avg_word_length | 4.146 | 0.345 | 4.098 | 278 |
| rate_long_words | 152.387 | 55.896 | 150.000 | 278 |
| flesch_reading_ease | 74.205 | 12.037 | 75.415 | 278 |
| fk_grade_level | 6.640 | 2.934 | 6.310 | 278 |
| gunning_fog | 9.377 | 3.219 | 9.050 | 278 |
| smog | 9.096 | 2.322 | 9.090 | 278 |
| coleman_liau | 6.252 | 2.241 | 6.240 | 278 |
| ari | 5.604 | 3.621 | 5.265 | 278 |
| type_token_ratio | 0.719 | 0.157 | 0.709 | 278 |
| mattr_50 | 0.803 | 0.074 | 0.806 | 198 |
| mtld | 85.549 | 28.566 | 81.540 | 198 |
| hdd_42 | 0.831 | 0.065 | 0.839 | 198 |
| word_entropy | 5.659 | 1.082 | 5.760 | 278 |
| norm_entropy | 0.959 | 0.052 | 0.964 | 278 |
| compression_ratio | 0.542 | 0.072 | 0.533 | 226 |
| repeated_bigram_prop | 0.044 | 0.065 | 0.034 | 276 |
| rate_exclamations | 7.763 | 26.636 | 0.000 | 278 |
| rate_questions | 9.320 | 18.512 | 0.000 | 278 |
| rate_ellipses | 2.300 | 8.822 | 0.000 | 278 |
| rate_allcaps | 2.811 | 8.260 | 0.000 | 278 |
| rate_emoji | 3.084 | 10.917 | 0.000 | 278 |
| rate_articles | 57.227 | 32.583 | 53.694 | 278 |
| rate_prepositions | 111.272 | 42.099 | 111.974 | 278 |
| rate_aux_verbs | 73.686 | 39.274 | 70.279 | 278 |
| rate_common_adverbs | 48.890 | 33.029 | 46.837 | 278 |
| rate_conjunctions | 67.264 | 32.232 | 65.913 | 278 |
| rate_impersonal_pronouns | 58.367 | 35.596 | 54.795 | 278 |
| rate_intensifiers | 11.872 | 14.041 | 9.091 | 278 |
| analytic_thinking | 10.191 | 10.851 | 7.390 | 278 |
| i_we_ratio | 0.926 | 0.182 | 1.000 | 250 |
| self_other_ratio | 0.661 | 0.279 | 0.711 | 263 |
| sentence_initial_i | 0.271 | 0.234 | 0.250 | 278 |
| cohesion_adjacent_overlap | 0.032 | 0.039 | 0.022 | 253 |
| rate_connective_causal | 2.248 | 6.478 | 0.000 | 278 |
| rate_connective_adversative | 9.649 | 13.555 | 5.865 | 278 |
| rate_connective_temporal | 9.407 | 13.351 | 4.687 | 278 |
| rate_connective_additive | 1.734 | 5.553 | 0.000 | 278 |
| rate_absolutist | 17.045 | 21.776 | 12.384 | 278 |
| rate_pronoun_1st_singular | 73.596 | 43.590 | 75.974 | 278 |
| rate_pronoun_1st_plural | 5.859 | 17.468 | 0.000 | 278 |
| rate_pronoun_2nd | 17.045 | 27.325 | 6.173 | 278 |
| rate_pronoun_3rd | 19.917 | 28.266 | 7.478 | 278 |
| rate_negative_emotion | 4.494 | 10.643 | 0.000 | 278 |
| rate_positive_emotion | 16.503 | 20.440 | 10.309 | 278 |
| rate_anxiety_words | 1.096 | 3.683 | 0.000 | 278 |
| rate_anger_words | 1.050 | 3.281 | 0.000 | 278 |
| rate_sadness_words | 1.484 | 4.315 | 0.000 | 278 |
| rate_cognitive_process | 18.747 | 20.355 | 14.286 | 278 |
| rate_tentative | 5.823 | 10.164 | 0.000 | 278 |
| rate_certainty | 16.391 | 21.651 | 12.027 | 278 |
| rate_negations | 20.251 | 20.834 | 16.543 | 278 |
| rate_social | 20.728 | 25.647 | 15.709 | 278 |
| rate_body_health | 2.832 | 6.955 | 0.000 | 278 |
| rate_death | 0.561 | 2.915 | 0.000 | 278 |
| rate_focus_past | 17.737 | 21.176 | 11.461 | 278 |
| rate_focus_present | 22.552 | 24.129 | 18.258 | 278 |
| rate_focus_future | 5.247 | 10.610 | 0.000 | 278 |
| rate_swear | 0.793 | 3.229 | 0.000 | 278 |
| rate_dx_anhedonia | 0.000 | 0.000 | 0.000 | 278 |
| rate_dx_hopelessness | 0.112 | 1.126 | 0.000 | 278 |
| rate_dx_worthlessness_guilt | 0.418 | 3.336 | 0.000 | 278 |
| rate_dx_fatigue_energy | 0.139 | 1.244 | 0.000 | 278 |
| rate_dx_sleep_disturbance | 0.192 | 2.866 | 0.000 | 278 |
| rate_dx_appetite_eating | 0.166 | 1.824 | 0.000 | 278 |
| rate_dx_concentration | 0.009 | 0.109 | 0.000 | 278 |
| rate_dx_psychomotor_restless | 0.000 | 0.000 | 0.000 | 278 |
| rate_dx_irritability | 0.000 | 0.000 | 0.000 | 278 |
| rate_dx_panic_somatic | 0.000 | 0.000 | 0.000 | 278 |
| rate_dx_worry_rumination | 0.110 | 0.834 | 0.000 | 278 |
| rate_dx_emptiness | 0.051 | 0.792 | 0.000 | 278 |
| rate_dx_identity_disturbance | 0.071 | 0.652 | 0.000 | 278 |
| rate_dx_abandonment | 0.014 | 0.168 | 0.000 | 278 |
| rate_dx_dissociation | 0.083 | 0.732 | 0.000 | 278 |
| rate_dx_emotional_dysregulation | 0.128 | 0.848 | 0.000 | 278 |
| rate_dx_impulsivity | 0.000 | 0.000 | 0.000 | 278 |
| rate_dx_self_harm | 0.013 | 0.221 | 0.000 | 278 |
| rate_dx_suicidality | 0.145 | 1.709 | 0.000 | 278 |
| rate_dx_burdensomeness | 0.012 | 0.206 | 0.000 | 278 |
| rate_dx_thwarted_belonging | 0.086 | 0.953 | 0.000 | 278 |
| rate_dx_trauma_ptsd | 0.026 | 0.266 | 0.000 | 278 |
| rate_dx_paranoia_persecution | 0.037 | 0.463 | 0.000 | 278 |
| rate_dx_obsessions_compulsions | 0.059 | 0.616 | 0.000 | 278 |
| rate_dx_mania_activation | 0.000 | 0.000 | 0.000 | 278 |
| rate_dx_substance_use | 1.430 | 8.617 | 0.000 | 278 |
| distortion_catastrophizing | 0.052 | 0.653 | 0.000 | 278 |
| distortion_dichotomous_reasoning | 0.476 | 2.829 | 0.000 | 278 |
| distortion_disqualifying_positive | 0.000 | 0.000 | 0.000 | 278 |
| distortion_emotional_reasoning | 0.084 | 1.014 | 0.000 | 278 |
| distortion_fortune_telling | 0.000 | 0.000 | 0.000 | 278 |
| distortion_labeling | 0.000 | 0.000 | 0.000 | 278 |
| distortion_magnification | 0.117 | 1.034 | 0.000 | 278 |
| distortion_mental_filtering | 0.000 | 0.000 | 0.000 | 278 |
| distortion_mindreading | 0.099 | 1.444 | 0.000 | 278 |
| distortion_overgeneralizing | 0.163 | 1.449 | 0.000 | 278 |
| distortion_personalizing | 0.022 | 0.372 | 0.000 | 278 |
| distortion_should_statements | 0.102 | 0.949 | 0.000 | 278 |
| distortions_total | 1.115 | 4.027 | 0.000 | 278 |
| rigidity_index | 27.613 | 44.239 | 17.781 | 278 |
| negativity_index | -12.009 | 23.055 | -4.751 | 278 |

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
