# psychddit report -- r/autism vs. r/AutismInWomen

Generated: 2026-06-11 04:48 UTC  
Parameters: `{"limit": 300, "sort": "new", "time": "all", "comments": 0, "min_words": 10, "unit": "post", "boot": 1000, "vader": false, "custom_lexicons": null}`  
Documents analyzed: r/autism n=297, r/AutismInWomen n=298

## Methods

Post title + body (comment body for comments) were concatenated; markdown, URLs, code blocks and quoted text were removed. Tokens are lowercase alphabetic strings (apostrophes preserved). All `rate_*` and `distortion_*` features are occurrences per 1,000 tokens. MTLD/HD-D/MATTR reported only for documents with >= 50 tokens. Group tests: Mann-Whitney U (two-sided, tie-corrected), Cohen's d, Hedges' g, rank-biserial r (= Cliff's delta), Benjamini-Hochberg FDR across all features. Lexicon provenance and citations: lexicons.py.

## Clinical symptom-domain profile (r/autism relative to r/AutismInWomen)

DSM-5/RDoC-mapped domain lexicons; bar = Cohen's d (# = 0.125 d). `*` q<.05, `**` q<.01, `***` q<.001.

| Domain | r/autism | r/AutismInWomen | d | q | | effect |
|---|---|---|---|---|---|---|
| burdensomeness | 0.12 | 0.05 | +0.10 | 0.7654 |  | `+#` |
| abandonment | 0.17 | 0.10 | +0.08 | 0.9688 |  | `+#` |
| emptiness | 0.08 | 0.05 | +0.05 | 0.9688 |  | `+` |
| irritability | 0.03 | 0.01 | +0.04 | 0.9688 |  | `+` |
| hopelessness | 0.43 | 0.36 | +0.03 | 1.0000 |  | `+` |
| panic_somatic | 0.24 | 0.22 | +0.01 | 0.9688 |  | `+` |
| paranoia_persecution | 0.09 | 0.09 | +0.01 | 1.0000 |  | `+` |
| substance_use | 0.21 | 0.21 | -0.00 | 0.9297 |  | `-` |
| obsessions_compulsions | 0.08 | 0.09 | -0.01 | 0.9688 |  | `-` |
| sleep_disturbance | 0.43 | 0.49 | -0.02 | 0.9688 |  | `-` |
| impulsivity | 0.03 | 0.03 | -0.02 | 1.0000 |  | `-` |
| dissociation | 0.11 | 0.16 | -0.04 | 0.9688 |  | `-` |
| emotional_dysregulation | 0.62 | 0.87 | -0.04 | 0.7869 |  | `-` |
| self_harm | 0.07 | 0.11 | -0.04 | 0.7869 |  | `-` |
| anhedonia | 0.04 | 0.10 | -0.05 | 1.0000 |  | `-` |
| psychomotor_restless | 0.07 | 0.12 | -0.06 | 0.9821 |  | `-` |
| worthlessness_guilt | 0.41 | 0.60 | -0.07 | 1.0000 |  | `-#` |
| trauma_ptsd | 0.53 | 0.84 | -0.07 | 0.8044 |  | `-#` |
| concentration | 0.04 | 0.10 | -0.08 | 0.9688 |  | `-#` |
| fatigue_energy | 1.08 | 1.52 | -0.08 | 0.8044 |  | `-#` |
| appetite_eating | 0.05 | 0.17 | -0.08 | 0.9688 |  | `-#` |
| mania_activation | 0.00 | 0.02 | -0.08 | 0.7869 |  | `-#` |
| suicidality | 0.06 | 0.12 | -0.08 | 0.7869 |  | `-#` |
| worry_rumination | 0.27 | 0.51 | -0.12 | 1.0000 |  | `-#` |
| identity_disturbance | 0.02 | 0.09 | -0.13 | 0.4974 |  | `-#` |
| thwarted_belonging | 0.20 | 0.46 | -0.15 | 0.8044 |  | `-#` |

## Key markers -- effect sizes with bootstrap 95% CIs

| Marker | r/autism mean | r/AutismInWomen mean | diff [95% CI] | g | q |
|---|---|---|---|---|---|
| rate_pronoun_1st_singular | 94.532 | 98.707 | -4.175 [-9.922, +2.435] | -0.106 | 0.8222 |
| rate_absolutist | 12.331 | 13.144 | -0.813 [-2.651, +1.096] | -0.068 | 0.7457 |
| rate_negative_emotion | 9.683 | 10.082 | -0.399 [-2.487, +1.917] | -0.030 | 1.0000 |
| rate_positive_emotion | 8.085 | 9.805 | -1.720 [-3.489, +0.194] | -0.143 | 0.3002 |
| distortions_total | 1.159 | 1.296 | -0.138 [-0.896, +0.560] | -0.030 | 0.9297 |
| rate_dx_hopelessness | 0.430 | 0.356 | +0.074 [-0.306, +0.487] | +0.029 | 1.0000 |
| rate_dx_suicidality | 0.057 | 0.124 | -0.067 [-0.201, +0.052] | -0.082 | 0.7869 |
| rate_dx_emptiness | 0.079 | 0.052 | +0.027 [-0.054, +0.110] | +0.051 | 0.9688 |
| rate_dx_worry_rumination | 0.271 | 0.508 | -0.237 [-0.563, +0.086] | -0.116 | 1.0000 |
| analytic_thinking | 6.904 | 5.816 | +1.088 [-0.198, +2.294] | +0.144 | 0.9688 |
| mtld | 89.719 | 89.936 | -0.217 [-4.567, +4.271] | -0.008 | 1.0000 |
| negativity_index | 1.598 | 0.278 | +1.320 [-1.409, +4.296] | +0.073 | 0.5391 |

## Full comparison (per-document distributions)

Positive d = higher in r/autism. Sorted by |d|.

| Feature | r/autism mean (SD) | r/AutismInWomen mean (SD) | d | g | r_rb | p | q | |
|---|---|---|---|---|---|---|---|---|
| flesch_reading_ease | 65.977 (16.905) | 70.198 (10.455) | -0.300 | -0.300 | -0.157 | 0.0009 | 0.0238 | * |
| fk_grade_level | 8.786 (5.619) | 7.503 (2.587) | +0.293 | +0.293 | +0.189 | <0.0001 | 0.0069 | ** |
| smog | 10.637 (2.233) | 10.055 (1.859) | +0.283 | +0.283 | +0.144 | 0.0024 | 0.0411 | * |
| ari | 8.158 (7.149) | 6.604 (3.269) | +0.280 | +0.279 | +0.180 | 0.0001 | 0.0073 | ** |
| gunning_fog | 11.726 (5.834) | 10.457 (2.734) | +0.279 | +0.278 | +0.170 | 0.0003 | 0.0112 | * |
| words_per_sentence | 19.035 (14.417) | 16.240 (6.075) | +0.253 | +0.252 | +0.154 | 0.0012 | 0.0242 | * |
| cohesion_adjacent_overlap | 0.038 (0.045) | 0.030 (0.032) | +0.226 | +0.225 | +0.084 | 0.0773 | 0.4974 |  |
| rate_exclamations | 1.774 (5.790) | 3.690 (11.641) | -0.208 | -0.208 | -0.079 | 0.0159 | 0.2338 |  |
| sd_sentence_length | 13.197 (19.909) | 10.435 (5.628) | +0.189 | +0.189 | +0.057 | 0.2320 | 0.7869 |  |
| coleman_liau | 7.386 (2.179) | 6.994 (1.969) | +0.189 | +0.188 | +0.084 | 0.0765 | 0.4974 |  |
| rate_tentative | 6.343 (7.957) | 5.005 (6.759) | +0.181 | +0.181 | +0.085 | 0.0586 | 0.4974 |  |
| sentence_initial_i | 0.326 (0.214) | 0.361 (0.197) | -0.171 | -0.171 | -0.105 | 0.0265 | 0.3002 |  |
| rate_dx_thwarted_belonging | 0.202 (1.047) | 0.463 (2.152) | -0.155 | -0.154 | -0.018 | 0.3628 | 0.8044 |  |
| rate_intensifiers | 13.516 (13.035) | 15.531 (14.562) | -0.146 | -0.146 | -0.084 | 0.0730 | 0.4974 |  |
| analytic_thinking | 6.904 (8.377) | 5.816 (6.601) | +0.144 | +0.144 | +0.026 | 0.5699 | 0.9688 |  |
| rate_positive_emotion | 8.085 (11.201) | 9.805 (12.695) | -0.144 | -0.143 | -0.101 | 0.0291 | 0.3002 |  |
| repeated_bigram_prop | 0.063 (0.039) | 0.057 (0.045) | +0.139 | +0.139 | +0.107 | 0.0246 | 0.3002 |  |
| rate_common_adverbs | 46.220 (25.684) | 49.541 (23.390) | -0.135 | -0.135 | -0.080 | 0.0901 | 0.5155 |  |
| word_count | 221.421 (201.958) | 198.037 (142.620) | +0.134 | +0.134 | +0.020 | 0.6770 | 0.9688 |  |
| rate_dx_identity_disturbance | 0.022 (0.285) | 0.094 (0.737) | -0.127 | -0.127 | -0.020 | 0.0573 | 0.4974 |  |
| rate_emoji | 1.258 (4.621) | 2.327 (11.454) | -0.122 | -0.122 | -0.037 | 0.1893 | 0.7654 |  |
| i_we_ratio | 0.949 (0.150) | 0.964 (0.086) | -0.121 | -0.120 | +0.020 | 0.5973 | 0.9688 |  |
| type_token_ratio | 0.631 (0.122) | 0.646 (0.130) | -0.116 | -0.116 | -0.050 | 0.2930 | 0.7869 |  |
| rate_dx_worry_rumination | 0.271 (1.302) | 0.508 (2.573) | -0.116 | -0.116 | -0.001 | 0.9475 | 1.0000 |  |
| norm_entropy | 0.948 (0.024) | 0.950 (0.023) | -0.115 | -0.115 | -0.050 | 0.2950 | 0.7869 |  |
| distortion_mindreading | 0.035 (0.434) | 0.000 (0.000) | +0.115 | +0.115 | +0.007 | 0.1563 | 0.7457 |  |
| rate_focus_past | 13.496 (16.327) | 15.267 (16.407) | -0.108 | -0.108 | -0.071 | 0.1309 | 0.6739 |  |
| rate_pronoun_1st_singular | 94.532 (41.482) | 98.707 (37.012) | -0.106 | -0.106 | -0.041 | 0.3831 | 0.8222 |  |
| rate_focus_future | 3.618 (6.673) | 4.355 (7.400) | -0.105 | -0.105 | -0.040 | 0.3528 | 0.8044 |  |
| compression_ratio | 0.510 (0.054) | 0.515 (0.052) | -0.098 | -0.098 | -0.068 | 0.1665 | 0.7457 |  |
| rate_allcaps | 4.426 (12.530) | 3.433 (7.258) | +0.097 | +0.097 | +0.008 | 0.8484 | 1.0000 |  |
| rate_anger_words | 2.615 (6.020) | 2.044 (5.761) | +0.097 | +0.097 | +0.040 | 0.2726 | 0.7869 |  |
| distortion_disqualifying_positive | 0.013 (0.174) | 0.055 (0.590) | -0.097 | -0.097 | -0.003 | 0.6520 | 0.9688 |  |
| avg_word_length | 4.261 (0.374) | 4.228 (0.317) | +0.096 | +0.096 | +0.033 | 0.4813 | 0.9297 |  |
| rate_dx_burdensomeness | 0.124 (0.983) | 0.048 (0.560) | +0.095 | +0.095 | +0.014 | 0.1995 | 0.7654 |  |
| rigidity_index | 18.626 (25.096) | 20.791 (22.271) | -0.091 | -0.091 | -0.086 | 0.0699 | 0.4974 |  |
| rate_sadness_words | 2.598 (5.584) | 3.153 (6.647) | -0.090 | -0.090 | -0.017 | 0.6710 | 0.9688 |  |
| rate_long_words | 172.359 (53.817) | 167.808 (48.489) | +0.089 | +0.089 | +0.022 | 0.6387 | 0.9688 |  |
| distortion_should_statements | 0.175 (1.377) | 0.081 (0.619) | +0.089 | +0.089 | +0.013 | 0.3112 | 0.7869 |  |
| rate_prepositions | 109.960 (31.277) | 112.588 (28.440) | -0.088 | -0.088 | -0.050 | 0.2917 | 0.7869 |  |
| rate_swear | 0.574 (1.755) | 0.824 (3.616) | -0.088 | -0.088 | +0.019 | 0.4617 | 0.9297 |  |
| distortion_magnification | 0.085 (0.636) | 0.383 (4.894) | -0.085 | -0.085 | -0.003 | 0.7797 | 1.0000 |  |
| rate_dx_suicidality | 0.057 (0.590) | 0.124 (0.987) | -0.083 | -0.082 | -0.010 | 0.3176 | 0.7869 |  |
| rate_dx_appetite_eating | 0.050 (0.610) | 0.173 (2.028) | -0.082 | -0.082 | -0.003 | 0.7036 | 0.9688 |  |
| rate_dx_mania_activation | 0.000 (0.000) | 0.021 (0.369) | -0.082 | -0.082 | -0.003 | 0.3181 | 0.7869 |  |
| distortion_catastrophizing | 0.003 (0.056) | 0.000 (0.000) | +0.082 | +0.082 | +0.003 | 0.3165 | 0.7869 |  |
| rate_impersonal_pronouns | 60.597 (29.065) | 58.282 (27.817) | +0.081 | +0.081 | +0.053 | 0.2627 | 0.7869 |  |
| rate_connective_additive | 2.912 (5.520) | 2.503 (4.625) | +0.080 | +0.080 | +0.041 | 0.3061 | 0.7869 |  |
| rate_dx_fatigue_energy | 1.076 (3.583) | 1.524 (7.011) | -0.080 | -0.080 | -0.026 | 0.3670 | 0.8044 |  |
| rate_dx_concentration | 0.038 (0.391) | 0.098 (1.001) | -0.079 | -0.079 | -0.003 | 0.7055 | 0.9688 |  |
| rate_dx_abandonment | 0.172 (1.040) | 0.104 (0.628) | +0.079 | +0.079 | +0.007 | 0.6304 | 0.9688 |  |
| rate_pronoun_2nd | 9.423 (16.888) | 10.954 (22.444) | -0.077 | -0.077 | -0.012 | 0.7868 | 1.0000 |  |
| rate_questions | 13.438 (17.781) | 12.118 (17.927) | +0.074 | +0.074 | +0.044 | 0.3460 | 0.8044 |  |
| rate_dx_trauma_ptsd | 0.528 (3.114) | 0.839 (5.091) | -0.074 | -0.074 | -0.021 | 0.3613 | 0.8044 |  |
| negativity_index | 1.598 (16.526) | 0.278 (19.376) | +0.073 | +0.073 | +0.077 | 0.0994 | 0.5391 |  |
| rate_death | 0.447 (2.742) | 0.271 (2.099) | +0.072 | +0.072 | +0.030 | 0.0886 | 0.5155 |  |
| rate_dx_worthlessness_guilt | 0.410 (2.177) | 0.600 (3.157) | -0.070 | -0.070 | -0.001 | 0.9702 | 1.0000 |  |
| distortion_labeling | 0.012 (0.203) | 0.029 (0.295) | -0.070 | -0.070 | -0.007 | 0.3202 | 0.7869 |  |
| rate_absolutist | 12.331 (12.489) | 13.144 (11.447) | -0.068 | -0.068 | -0.066 | 0.1635 | 0.7457 |  |
| self_other_ratio | 0.772 (0.226) | 0.786 (0.214) | -0.064 | -0.064 | -0.025 | 0.5910 | 0.9688 |  |
| rate_ellipses | 1.382 (5.343) | 1.699 (5.335) | -0.059 | -0.059 | -0.031 | 0.3003 | 0.7869 |  |
| rate_connective_temporal | 9.921 (11.172) | 9.333 (9.624) | +0.056 | +0.056 | +0.008 | 0.8708 | 1.0000 |  |
| rate_dx_psychomotor_restless | 0.069 (0.679) | 0.116 (0.971) | -0.055 | -0.055 | -0.003 | 0.7342 | 0.9821 |  |
| rate_connective_adversative | 11.079 (8.700) | 11.561 (9.727) | -0.052 | -0.052 | -0.010 | 0.8382 | 1.0000 |  |
| rate_dx_anhedonia | 0.044 (0.575) | 0.101 (1.447) | -0.052 | -0.052 | +0.000 | 1.0000 | 1.0000 |  |
| rate_anxiety_words | 4.085 (7.566) | 4.521 (9.293) | -0.051 | -0.051 | -0.014 | 0.7336 | 0.9821 |  |
| rate_dx_emptiness | 0.079 (0.571) | 0.052 (0.461) | +0.051 | +0.051 | +0.007 | 0.5515 | 0.9688 |  |
| rate_pronoun_1st_plural | 3.142 (7.729) | 3.525 (9.195) | -0.045 | -0.045 | -0.023 | 0.5420 | 0.9688 |  |
| rate_dx_emotional_dysregulation | 0.624 (4.604) | 0.866 (6.153) | -0.044 | -0.044 | -0.024 | 0.2725 | 0.7869 |  |
| rate_dx_self_harm | 0.075 (0.789) | 0.114 (0.991) | -0.044 | -0.044 | -0.010 | 0.3209 | 0.7869 |  |
| sentence_count | 12.684 (11.516) | 12.255 (8.331) | +0.043 | +0.043 | -0.061 | 0.2006 | 0.7654 |  |
| rate_dx_dissociation | 0.112 (1.108) | 0.165 (1.474) | -0.041 | -0.041 | -0.007 | 0.5634 | 0.9688 |  |
| rate_cognitive_process | 27.152 (19.215) | 26.464 (16.966) | +0.038 | +0.038 | -0.004 | 0.9409 | 1.0000 |  |
| hdd_42 | 0.838 (0.033) | 0.839 (0.032) | -0.037 | -0.037 | -0.013 | 0.7926 | 1.0000 |  |
| rate_dx_irritability | 0.026 (0.406) | 0.014 (0.249) | +0.035 | +0.035 | +0.003 | 0.5611 | 0.9688 |  |
| rate_conjunctions | 76.186 (25.274) | 77.017 (25.244) | -0.033 | -0.033 | +0.003 | 0.9468 | 1.0000 |  |
| rate_social | 24.779 (22.610) | 24.084 (19.859) | +0.033 | +0.033 | -0.006 | 0.9030 | 1.0000 |  |
| rate_negative_emotion | 9.683 (12.164) | 10.082 (13.948) | -0.031 | -0.030 | -0.005 | 0.9170 | 1.0000 |  |
| distortion_emotional_reasoning | 0.064 (0.816) | 0.040 (0.698) | +0.031 | +0.031 | +0.010 | 0.1780 | 0.7639 |  |
| distortions_total | 1.159 (3.313) | 1.296 (5.540) | -0.030 | -0.030 | +0.023 | 0.4722 | 0.9297 |  |
| rate_dx_hopelessness | 0.430 (2.904) | 0.356 (2.088) | +0.029 | +0.029 | +0.003 | 0.8515 | 1.0000 |  |
| distortion_personalizing | 0.043 (0.410) | 0.033 (0.346) | +0.027 | +0.027 | +0.003 | 0.7026 | 0.9688 |  |
| word_entropy | 6.231 (0.825) | 6.212 (0.782) | +0.025 | +0.024 | +0.009 | 0.8571 | 1.0000 |  |
| rate_articles | 45.534 (23.224) | 44.959 (23.629) | +0.025 | +0.024 | +0.008 | 0.8599 | 1.0000 |  |
| rate_connective_causal | 4.626 (6.318) | 4.787 (6.425) | -0.025 | -0.025 | -0.017 | 0.7048 | 0.9688 |  |
| rate_body_health | 8.772 (13.428) | 9.087 (13.851) | -0.023 | -0.023 | +0.006 | 0.8983 | 1.0000 |  |
| rate_focus_present | 21.834 (16.768) | 21.456 (17.965) | +0.022 | +0.022 | +0.033 | 0.4874 | 0.9297 |  |
| rate_dx_impulsivity | 0.027 (0.317) | 0.035 (0.367) | -0.021 | -0.021 | +0.000 | 0.9978 | 1.0000 |  |
| distortion_dichotomous_reasoning | 0.510 (2.213) | 0.466 (2.202) | +0.020 | +0.020 | +0.016 | 0.4810 | 0.9297 |  |
| rate_dx_sleep_disturbance | 0.428 (2.912) | 0.494 (5.059) | -0.016 | -0.016 | +0.007 | 0.6553 | 0.9688 |  |
| rate_negations | 23.027 (16.576) | 22.791 (15.969) | +0.015 | +0.014 | +0.002 | 0.9638 | 1.0000 |  |
| rate_dx_panic_somatic | 0.242 (1.689) | 0.216 (1.782) | +0.015 | +0.015 | +0.007 | 0.6388 | 0.9688 |  |
| distortion_fortune_telling | 0.033 (0.346) | 0.038 (0.414) | -0.013 | -0.013 | +0.000 | 0.9978 | 1.0000 |  |
| distortion_overgeneralizing | 0.184 (1.024) | 0.171 (1.026) | +0.013 | +0.013 | +0.007 | 0.6701 | 0.9688 |  |
| rate_dx_obsessions_compulsions | 0.085 (0.702) | 0.095 (0.880) | -0.012 | -0.012 | +0.007 | 0.5274 | 0.9688 |  |
| mattr_50 | 0.810 (0.040) | 0.811 (0.040) | -0.011 | -0.011 | -0.002 | 0.9659 | 1.0000 |  |
| rate_dx_paranoia_persecution | 0.094 (0.804) | 0.087 (0.700) | +0.010 | +0.010 | +0.000 | 0.9937 | 1.0000 |  |
| mtld | 89.719 (25.972) | 89.936 (30.646) | -0.008 | -0.008 | +0.007 | 0.8899 | 1.0000 |  |
| rate_aux_verbs | 80.664 (30.027) | 80.538 (28.263) | +0.004 | +0.004 | +0.011 | 0.8132 | 1.0000 |  |
| rate_pronoun_3rd | 16.520 (21.187) | 16.461 (20.802) | +0.003 | +0.003 | -0.011 | 0.8114 | 1.0000 |  |
| rate_certainty | 12.638 (12.322) | 12.652 (11.087) | -0.001 | -0.001 | -0.023 | 0.6253 | 0.9688 |  |
| rate_dx_substance_use | 0.212 (2.095) | 0.215 (1.340) | -0.001 | -0.001 | -0.010 | 0.4835 | 0.9297 |  |
| distortion_mental_filtering | 0.000 (0.000) | 0.000 (0.000) | +0.000 | +0.000 | +0.000 | 1.0000 | 1.0000 |  |

## Distinctive vocabulary (data-driven; Monroe et al. 2008 weighted log-odds)

Rates are per 10,000 tokens. Hypothesis-generating: candidate markers not covered by the predefined lexicons.

### Unigrams -- over-represented in r/autism

| term | z | r/autism /10k | r/AutismInWomen /10k |
|---|---|---|---|
| study | +4.55 | 7.45 | 1.19 |
| e | +3.91 | 5.32 | 0.68 |
| dont | +3.48 | 7.15 | 2.54 |
| doesn't | +3.40 | 11.40 | 5.59 |
| his | +3.29 | 11.86 | 6.10 |
| mom | +3.26 | 8.97 | 4.07 |
| d | +3.19 | 4.11 | 0.17 |
| o | +3.19 | 4.11 | 0.17 |
| body | +3.16 | 5.02 | 1.53 |
| shower | +2.98 | 3.19 | 0.51 |
| mad | +2.87 | 3.50 | 0.85 |
| can | +2.82 | 34.82 | 25.93 |
| whether | +2.82 | 3.95 | 1.19 |
| start | +2.82 | 7.91 | 3.90 |
| rather | +2.79 | 3.65 | 1.02 |
| sleep | +2.75 | 4.11 | 1.36 |
| talk | +2.70 | 13.23 | 8.13 |
| struggles | +2.63 | 2.89 | 0.68 |
| individual | +2.63 | 2.43 | 0.34 |
| de | +2.63 | 8.97 | 0.00 |
| whenever | +2.58 | 3.35 | 1.02 |
| or | +2.57 | 72.38 | 60.49 |
| link | +2.54 | 2.28 | 0.17 |
| others | +2.52 | 8.52 | 4.74 |
| understand | +2.51 | 11.56 | 7.12 |

### Unigrams -- over-represented in r/AutismInWomen

| term | z | r/autism /10k | r/AutismInWomen /10k |
|---|---|---|---|
| i'm | -5.50 | 78.77 | 108.79 |
| was | -4.41 | 53.37 | 73.20 |
| tired | -3.43 | 2.13 | 6.27 |
| had | -3.19 | 23.27 | 32.87 |
| woman | -3.13 | 0.61 | 3.39 |
| new | -3.12 | 5.32 | 10.34 |
| diagnosis | -3.03 | 6.08 | 11.18 |
| took | -2.99 | 1.82 | 5.08 |
| accommodations | -2.82 | 0.15 | 2.71 |
| felt | -2.81 | 4.26 | 8.30 |
| women | -2.78 | 1.37 | 4.07 |
| to | -2.66 | 301.24 | 327.20 |
| said | -2.64 | 8.82 | 13.89 |
| partner | -2.56 | 2.13 | 4.91 |
| i | -2.56 | 501.35 | 532.75 |
| working | -2.56 | 3.95 | 7.46 |
| work | -2.52 | 18.25 | 24.91 |
| seriously | -2.49 | 0.30 | 2.03 |
| follow | -2.49 | 0.30 | 2.03 |
| dating | -2.49 | 0.30 | 2.03 |
| tips | -2.48 | 1.52 | 3.90 |
| goes | -2.48 | 0.76 | 2.71 |
| even | -2.44 | 25.70 | 33.21 |
| realized | -2.41 | 0.91 | 2.88 |
| coworker | -2.41 | 0.15 | 1.86 |

### Bigrams -- over-represented in r/autism

| term | z | r/autism /10k | r/AutismInWomen /10k |
|---|---|---|---|
| my mom | +3.37 | 8.25 | 3.41 |
| it is | +2.95 | 7.94 | 3.75 |
| to understand | +2.87 | 3.51 | 0.85 |
| i dont | +2.83 | 5.04 | 1.87 |
| have no | +2.57 | 4.89 | 2.04 |
| me so | +2.53 | 2.29 | 0.34 |
| can be | +2.50 | 3.51 | 1.19 |
| at me | +2.49 | 5.50 | 2.55 |
| a person | +2.46 | 2.14 | 0.17 |
| i love | +2.42 | 3.67 | 1.36 |
| what are | +2.38 | 1.99 | 0.17 |
| mad at | +2.37 | 2.29 | 0.51 |
| to know | +2.34 | 3.82 | 1.53 |
| and other | +2.32 | 1.99 | 0.34 |
| problem is | +2.32 | 1.99 | 0.34 |
| sensory issues | +2.30 | 3.51 | 1.36 |
| other than | +2.29 | 1.83 | 0.17 |
| my parents | +2.27 | 3.97 | 1.70 |
| do with | +2.25 | 2.14 | 0.51 |
| high functioning | +2.20 | 1.83 | 0.34 |
| social cues | +2.20 | 1.68 | 0.17 |
| my ears | +2.11 | 1.99 | 0.51 |
| no matter | +2.11 | 1.99 | 0.51 |
| like they're | +2.10 | 1.53 | 0.17 |
| long time | +2.10 | 1.53 | 0.17 |

### Bigrams -- over-represented in r/AutismInWomen

| term | z | r/autism /10k | r/AutismInWomen /10k |
|---|---|---|---|
| but i'm | -2.93 | 4.12 | 8.35 |
| my partner | -2.91 | 0.61 | 3.07 |
| a new | -2.80 | 2.14 | 5.28 |
| of you | -2.76 | 1.07 | 3.58 |
| with my | -2.70 | 5.96 | 10.39 |
| my diagnosis | -2.69 | 0.92 | 3.24 |
| we were | -2.67 | 0.61 | 2.72 |
| know how | -2.64 | 4.12 | 7.83 |
| he was | -2.63 | 1.07 | 3.41 |
| in a | -2.61 | 8.10 | 12.94 |
| who i | -2.59 | 0.46 | 2.38 |
| at work | -2.58 | 1.22 | 3.58 |
| don't know | -2.54 | 10.85 | 16.18 |
| i will | -2.49 | 2.44 | 5.28 |
| think about | -2.48 | 0.76 | 2.72 |
| we had | -2.45 | 0.46 | 2.21 |
| so so | -2.40 | 0.61 | 2.38 |
| for me | -2.38 | 7.94 | 12.26 |
| having to | -2.36 | 1.07 | 3.07 |
| someone else | -2.36 | 0.31 | 1.87 |
| months ago | -2.36 | 0.31 | 1.87 |
| the day | -2.33 | 0.76 | 2.55 |
| and was | -2.33 | 0.76 | 2.55 |
| i took | -2.31 | 0.46 | 2.04 |
| it's been | -2.31 | 0.46 | 2.04 |

## Circadian posting profile (UTC)

Night = 22:00-05:59 UTC. Between-group comparison only (poster timezones unknown).

- r/autism night-posting share: **40.1%** (n=297)
- r/AutismInWomen night-posting share: **29.2%** (n=298)
- Two-proportion test: p = 0.0053

## Author-level robustness check

Post-level significant features re-tested with the *author* (mean of their documents) as the unit of analysis. Effects that survive here are not driven by a few prolific posters.

| Feature | d (author level) | r_rb | p | n authors |
|---|---|---|---|---|
| flesch_reading_ease | -0.319 | -0.162 | 0.0009 | 281 vs 284 |
| fk_grade_level | +0.316 | +0.197 | <0.0001 | 281 vs 284 |
| smog | +0.292 | +0.153 | 0.0016 | 281 vs 284 |
| ari | +0.302 | +0.191 | <0.0001 | 281 vs 284 |
| gunning_fog | +0.298 | +0.178 | 0.0002 | 281 vs 284 |
| words_per_sentence | +0.275 | +0.166 | 0.0006 | 281 vs 284 |

## Inter-marker Spearman correlations (r/autism)

Convergent/discriminant validity of the markers within the target community.

| pair | rho |
|---|---|
| rate_pronoun_1st_singular ~ analytic_thinking | -0.503 |
| rate_pronoun_1st_singular ~ rate_negative_emotion | +0.361 |
| rate_pronoun_1st_singular ~ mtld | -0.334 |
| rate_negative_emotion ~ analytic_thinking | -0.318 |
| rate_absolutist ~ rate_negative_emotion | +0.247 |
| analytic_thinking ~ mtld | +0.245 |
| rate_absolutist ~ distortions_total | +0.236 |
| rate_absolutist ~ analytic_thinking | -0.216 |
| rate_dx_emptiness ~ rate_dx_suicidality | +0.208 |
| distortions_total ~ rate_dx_worry_rumination | +0.169 |
| rate_negative_emotion ~ rate_dx_emptiness | +0.167 |
| rate_pronoun_1st_singular ~ rate_absolutist | +0.160 |
| rate_absolutist ~ rate_dx_hopelessness | +0.148 |
| distortions_total ~ analytic_thinking | -0.146 |
| rate_negative_emotion ~ distortions_total | +0.138 |
| rate_dx_hopelessness ~ rate_dx_suicidality | +0.131 |
| rate_pronoun_1st_singular ~ distortions_total | +0.125 |
| rate_negative_emotion ~ rate_dx_worry_rumination | +0.122 |
| rate_dx_worry_rumination ~ analytic_thinking | -0.120 |
| rate_pronoun_1st_singular ~ rate_dx_suicidality | +0.115 |
| rate_absolutist ~ rate_dx_worry_rumination | +0.112 |
| rate_pronoun_1st_singular ~ rate_dx_worry_rumination | +0.096 |
| rate_negative_emotion ~ mtld | -0.092 |
| rate_absolutist ~ mtld | -0.073 |
| rate_dx_hopelessness ~ rate_dx_emptiness | +0.072 |
| rate_dx_hopelessness ~ analytic_thinking | -0.072 |
| rate_negative_emotion ~ rate_dx_suicidality | +0.071 |
| rate_dx_emptiness ~ analytic_thinking | -0.067 |
| rate_dx_emptiness ~ mtld | +0.065 |
| rate_pronoun_1st_singular ~ rate_dx_hopelessness | +0.053 |
| distortions_total ~ rate_dx_suicidality | -0.051 |
| rate_pronoun_1st_singular ~ rate_dx_emptiness | +0.050 |
| rate_dx_worry_rumination ~ rate_dx_emptiness | +0.050 |
| rate_dx_worry_rumination ~ mtld | +0.043 |
| rate_negative_emotion ~ rate_dx_hopelessness | +0.036 |
| distortions_total ~ mtld | -0.036 |
| distortions_total ~ rate_dx_hopelessness | +0.035 |
| rate_dx_worry_rumination ~ rate_dx_suicidality | -0.026 |
| rate_absolutist ~ rate_dx_emptiness | +0.021 |
| rate_dx_suicidality ~ analytic_thinking | -0.020 |
| rate_dx_hopelessness ~ mtld | +0.019 |
| rate_absolutist ~ rate_dx_suicidality | +0.017 |
| distortions_total ~ rate_dx_emptiness | +0.016 |
| rate_dx_hopelessness ~ rate_dx_worry_rumination | +0.004 |
| rate_dx_suicidality ~ mtld | -0.004 |

## Descriptives -- r/autism

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 221.421 | 201.958 | 169.000 | 297 |
| sentence_count | 12.684 | 11.516 | 9.000 | 297 |
| words_per_sentence | 19.035 | 14.417 | 17.000 | 297 |
| sd_sentence_length | 13.197 | 19.909 | 10.116 | 297 |
| avg_word_length | 4.261 | 0.374 | 4.215 | 297 |
| rate_long_words | 172.359 | 53.817 | 165.289 | 297 |
| flesch_reading_ease | 65.977 | 16.905 | 67.950 | 297 |
| fk_grade_level | 8.786 | 5.619 | 7.990 | 297 |
| gunning_fog | 11.726 | 5.834 | 11.100 | 297 |
| smog | 10.637 | 2.233 | 10.500 | 297 |
| coleman_liau | 7.386 | 2.179 | 7.270 | 297 |
| ari | 8.158 | 7.149 | 7.300 | 297 |
| type_token_ratio | 0.631 | 0.122 | 0.618 | 297 |
| mattr_50 | 0.810 | 0.040 | 0.810 | 266 |
| mtld | 89.719 | 25.972 | 86.780 | 266 |
| hdd_42 | 0.838 | 0.033 | 0.839 | 266 |
| word_entropy | 6.231 | 0.825 | 6.325 | 297 |
| norm_entropy | 0.948 | 0.024 | 0.950 | 297 |
| compression_ratio | 0.510 | 0.054 | 0.499 | 277 |
| repeated_bigram_prop | 0.063 | 0.039 | 0.061 | 297 |
| rate_exclamations | 1.774 | 5.790 | 0.000 | 297 |
| rate_questions | 13.438 | 17.781 | 7.519 | 297 |
| rate_ellipses | 1.382 | 5.343 | 0.000 | 297 |
| rate_allcaps | 4.426 | 12.530 | 0.000 | 297 |
| rate_emoji | 1.258 | 4.621 | 0.000 | 297 |
| rate_articles | 45.534 | 23.224 | 43.011 | 297 |
| rate_prepositions | 109.960 | 31.277 | 109.756 | 297 |
| rate_aux_verbs | 80.664 | 30.027 | 80.994 | 297 |
| rate_common_adverbs | 46.220 | 25.684 | 45.643 | 297 |
| rate_conjunctions | 76.186 | 25.274 | 75.949 | 297 |
| rate_impersonal_pronouns | 60.597 | 29.065 | 57.971 | 297 |
| rate_intensifiers | 13.516 | 13.035 | 11.299 | 297 |
| analytic_thinking | 6.904 | 8.377 | 3.770 | 297 |
| i_we_ratio | 0.949 | 0.150 | 1.000 | 292 |
| self_other_ratio | 0.772 | 0.226 | 0.846 | 296 |
| sentence_initial_i | 0.326 | 0.214 | 0.333 | 297 |
| cohesion_adjacent_overlap | 0.038 | 0.045 | 0.027 | 297 |
| rate_connective_causal | 4.626 | 6.318 | 1.890 | 297 |
| rate_connective_adversative | 11.079 | 8.700 | 10.000 | 297 |
| rate_connective_temporal | 9.921 | 11.172 | 8.547 | 297 |
| rate_connective_additive | 2.912 | 5.520 | 0.000 | 297 |
| rate_absolutist | 12.331 | 12.489 | 10.101 | 297 |
| rate_pronoun_1st_singular | 94.532 | 41.482 | 97.778 | 297 |
| rate_pronoun_1st_plural | 3.142 | 7.729 | 0.000 | 297 |
| rate_pronoun_2nd | 9.423 | 16.888 | 0.000 | 297 |
| rate_pronoun_3rd | 16.520 | 21.187 | 9.132 | 297 |
| rate_negative_emotion | 9.683 | 12.164 | 5.952 | 297 |
| rate_positive_emotion | 8.085 | 11.201 | 4.926 | 297 |
| rate_anxiety_words | 4.085 | 7.566 | 0.000 | 297 |
| rate_anger_words | 2.615 | 6.020 | 0.000 | 297 |
| rate_sadness_words | 2.598 | 5.584 | 0.000 | 297 |
| rate_cognitive_process | 27.152 | 19.215 | 24.823 | 297 |
| rate_tentative | 6.343 | 7.957 | 3.571 | 297 |
| rate_certainty | 12.638 | 12.322 | 10.695 | 297 |
| rate_negations | 23.027 | 16.576 | 22.222 | 297 |
| rate_social | 24.779 | 22.610 | 21.053 | 297 |
| rate_body_health | 8.772 | 13.428 | 4.098 | 297 |
| rate_death | 0.447 | 2.742 | 0.000 | 297 |
| rate_focus_past | 13.496 | 16.327 | 10.225 | 297 |
| rate_focus_present | 21.834 | 16.768 | 18.957 | 297 |
| rate_focus_future | 3.618 | 6.673 | 0.000 | 297 |
| rate_swear | 0.574 | 1.755 | 0.000 | 297 |
| rate_dx_anhedonia | 0.044 | 0.575 | 0.000 | 297 |
| rate_dx_hopelessness | 0.430 | 2.904 | 0.000 | 297 |
| rate_dx_worthlessness_guilt | 0.410 | 2.177 | 0.000 | 297 |
| rate_dx_fatigue_energy | 1.076 | 3.583 | 0.000 | 297 |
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
| distortion_magnification | 0.085 | 0.636 | 0.000 | 297 |
| distortion_mental_filtering | 0.000 | 0.000 | 0.000 | 297 |
| distortion_mindreading | 0.035 | 0.434 | 0.000 | 297 |
| distortion_overgeneralizing | 0.184 | 1.024 | 0.000 | 297 |
| distortion_personalizing | 0.043 | 0.410 | 0.000 | 297 |
| distortion_should_statements | 0.175 | 1.377 | 0.000 | 297 |
| distortions_total | 1.159 | 3.313 | 0.000 | 297 |
| rigidity_index | 18.626 | 25.096 | 14.519 | 297 |
| negativity_index | 1.598 | 16.526 | 0.000 | 297 |

## Descriptives -- r/AutismInWomen

| Feature | mean | SD | median | n |
|---|---|---|---|---|
| word_count | 198.037 | 142.620 | 154.500 | 298 |
| sentence_count | 12.255 | 8.331 | 10.000 | 298 |
| words_per_sentence | 16.240 | 6.075 | 15.333 | 298 |
| sd_sentence_length | 10.435 | 5.628 | 9.445 | 298 |
| avg_word_length | 4.228 | 0.317 | 4.189 | 298 |
| rate_long_words | 167.808 | 48.489 | 167.228 | 298 |
| flesch_reading_ease | 70.198 | 10.455 | 70.975 | 298 |
| fk_grade_level | 7.503 | 2.587 | 7.185 | 298 |
| gunning_fog | 10.457 | 2.734 | 10.175 | 298 |
| smog | 10.055 | 1.859 | 10.110 | 298 |
| coleman_liau | 6.994 | 1.969 | 7.035 | 298 |
| ari | 6.604 | 3.269 | 6.320 | 298 |
| type_token_ratio | 0.646 | 0.130 | 0.634 | 298 |
| mattr_50 | 0.811 | 0.040 | 0.813 | 272 |
| mtld | 89.936 | 30.646 | 86.940 | 272 |
| hdd_42 | 0.839 | 0.032 | 0.841 | 272 |
| word_entropy | 6.212 | 0.782 | 6.311 | 298 |
| norm_entropy | 0.950 | 0.023 | 0.951 | 298 |
| compression_ratio | 0.515 | 0.052 | 0.505 | 282 |
| repeated_bigram_prop | 0.057 | 0.045 | 0.053 | 297 |
| rate_exclamations | 3.690 | 11.641 | 0.000 | 298 |
| rate_questions | 12.118 | 17.927 | 7.299 | 298 |
| rate_ellipses | 1.699 | 5.335 | 0.000 | 298 |
| rate_allcaps | 3.433 | 7.258 | 0.000 | 298 |
| rate_emoji | 2.327 | 11.454 | 0.000 | 298 |
| rate_articles | 44.959 | 23.629 | 44.515 | 298 |
| rate_prepositions | 112.588 | 28.440 | 113.669 | 298 |
| rate_aux_verbs | 80.538 | 28.263 | 79.823 | 298 |
| rate_common_adverbs | 49.541 | 23.390 | 47.968 | 298 |
| rate_conjunctions | 77.017 | 25.244 | 76.362 | 298 |
| rate_impersonal_pronouns | 58.282 | 27.817 | 56.058 | 298 |
| rate_intensifiers | 15.531 | 14.562 | 13.129 | 298 |
| analytic_thinking | 5.816 | 6.601 | 3.735 | 298 |
| i_we_ratio | 0.964 | 0.086 | 1.000 | 291 |
| self_other_ratio | 0.786 | 0.214 | 0.839 | 297 |
| sentence_initial_i | 0.361 | 0.197 | 0.350 | 298 |
| cohesion_adjacent_overlap | 0.030 | 0.032 | 0.023 | 295 |
| rate_connective_causal | 4.787 | 6.425 | 3.063 | 298 |
| rate_connective_adversative | 11.561 | 9.727 | 10.495 | 298 |
| rate_connective_temporal | 9.333 | 9.624 | 7.401 | 298 |
| rate_connective_additive | 2.503 | 4.625 | 0.000 | 298 |
| rate_absolutist | 13.144 | 11.447 | 11.628 | 298 |
| rate_pronoun_1st_singular | 98.707 | 37.012 | 100.462 | 298 |
| rate_pronoun_1st_plural | 3.525 | 9.195 | 0.000 | 298 |
| rate_pronoun_2nd | 10.954 | 22.444 | 0.000 | 298 |
| rate_pronoun_3rd | 16.461 | 20.802 | 8.588 | 298 |
| rate_negative_emotion | 10.082 | 13.948 | 6.401 | 298 |
| rate_positive_emotion | 9.805 | 12.695 | 7.099 | 298 |
| rate_anxiety_words | 4.521 | 9.293 | 0.000 | 298 |
| rate_anger_words | 2.044 | 5.761 | 0.000 | 298 |
| rate_sadness_words | 3.153 | 6.647 | 0.000 | 298 |
| rate_cognitive_process | 26.464 | 16.966 | 25.205 | 298 |
| rate_tentative | 5.005 | 6.759 | 2.687 | 298 |
| rate_certainty | 12.652 | 11.087 | 11.511 | 298 |
| rate_negations | 22.791 | 15.969 | 22.222 | 298 |
| rate_social | 24.084 | 19.859 | 20.101 | 298 |
| rate_body_health | 9.087 | 13.851 | 3.225 | 298 |
| rate_death | 0.271 | 2.099 | 0.000 | 298 |
| rate_focus_past | 15.267 | 16.407 | 11.858 | 298 |
| rate_focus_present | 21.456 | 17.965 | 18.605 | 298 |
| rate_focus_future | 4.355 | 7.400 | 0.000 | 298 |
| rate_swear | 0.824 | 3.616 | 0.000 | 298 |
| rate_dx_anhedonia | 0.101 | 1.447 | 0.000 | 298 |
| rate_dx_hopelessness | 0.356 | 2.088 | 0.000 | 298 |
| rate_dx_worthlessness_guilt | 0.600 | 3.157 | 0.000 | 298 |
| rate_dx_fatigue_energy | 1.524 | 7.011 | 0.000 | 298 |
| rate_dx_sleep_disturbance | 0.494 | 5.059 | 0.000 | 298 |
| rate_dx_appetite_eating | 0.173 | 2.028 | 0.000 | 298 |
| rate_dx_concentration | 0.098 | 1.001 | 0.000 | 298 |
| rate_dx_psychomotor_restless | 0.116 | 0.971 | 0.000 | 298 |
| rate_dx_irritability | 0.014 | 0.249 | 0.000 | 298 |
| rate_dx_panic_somatic | 0.216 | 1.782 | 0.000 | 298 |
| rate_dx_worry_rumination | 0.508 | 2.573 | 0.000 | 298 |
| rate_dx_emptiness | 0.052 | 0.461 | 0.000 | 298 |
| rate_dx_identity_disturbance | 0.094 | 0.737 | 0.000 | 298 |
| rate_dx_abandonment | 0.104 | 0.628 | 0.000 | 298 |
| rate_dx_dissociation | 0.165 | 1.474 | 0.000 | 298 |
| rate_dx_emotional_dysregulation | 0.866 | 6.153 | 0.000 | 298 |
| rate_dx_impulsivity | 0.035 | 0.367 | 0.000 | 298 |
| rate_dx_self_harm | 0.114 | 0.991 | 0.000 | 298 |
| rate_dx_suicidality | 0.124 | 0.987 | 0.000 | 298 |
| rate_dx_burdensomeness | 0.048 | 0.560 | 0.000 | 298 |
| rate_dx_thwarted_belonging | 0.463 | 2.152 | 0.000 | 298 |
| rate_dx_trauma_ptsd | 0.839 | 5.091 | 0.000 | 298 |
| rate_dx_paranoia_persecution | 0.087 | 0.700 | 0.000 | 298 |
| rate_dx_obsessions_compulsions | 0.095 | 0.880 | 0.000 | 298 |
| rate_dx_mania_activation | 0.021 | 0.369 | 0.000 | 298 |
| rate_dx_substance_use | 0.215 | 1.340 | 0.000 | 298 |
| distortion_catastrophizing | 0.000 | 0.000 | 0.000 | 298 |
| distortion_dichotomous_reasoning | 0.466 | 2.202 | 0.000 | 298 |
| distortion_disqualifying_positive | 0.055 | 0.590 | 0.000 | 298 |
| distortion_emotional_reasoning | 0.040 | 0.698 | 0.000 | 298 |
| distortion_fortune_telling | 0.038 | 0.414 | 0.000 | 298 |
| distortion_labeling | 0.029 | 0.295 | 0.000 | 298 |
| distortion_magnification | 0.383 | 4.894 | 0.000 | 298 |
| distortion_mental_filtering | 0.000 | 0.000 | 0.000 | 298 |
| distortion_mindreading | 0.000 | 0.000 | 0.000 | 298 |
| distortion_overgeneralizing | 0.171 | 1.026 | 0.000 | 298 |
| distortion_personalizing | 0.033 | 0.346 | 0.000 | 298 |
| distortion_should_statements | 0.081 | 0.619 | 0.000 | 298 |
| distortions_total | 1.296 | 5.540 | 0.000 | 298 |
| rigidity_index | 20.791 | 22.271 | 18.392 | 298 |
| negativity_index | 0.278 | 19.376 | 0.000 | 298 |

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
