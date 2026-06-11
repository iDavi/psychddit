"""
Research-grounded lexicons for psycholinguistic analysis.

Each category is documented with the literature that motivates it. Word lists
for the LIWC-style categories are open exemplar lists modelled on the category
definitions in Pennebaker et al. (2015), "The Development and Psychometric
Properties of LIWC2015" -- they are NOT the proprietary LIWC dictionary. For
publication-grade work you may load licensed LIWC-22 or NRC EmoLex categories
at runtime via --custom-lexicons (see README).

Entries may be single words ("never") or multi-word phrases ("passed away").
Matching is case-insensitive on whitespace-tokenized text; apostrophes inside
words are preserved ("i'm" is one token).

Key references
--------------
- Al-Mosaiwi, M., & Johnstone, T. (2018). In an Absolute State: Elevated Use
  of Absolutist Words Is a Marker Specific to Anxiety, Depression, and
  Suicidal Ideation. Clinical Psychological Science, 6(4), 529-542.
- Bathina, K. C., ten Thij, M., Lorenzo-Luaces, L., Rutter, L. A., &
  Bollen, J. (2021). Individuals with depression express more distorted
  thinking on social media. Nature Human Behaviour, 5, 458-466.
- Rude, S., Gortner, E.-M., & Pennebaker, J. (2004). Language use of depressed
  and depression-vulnerable college students. Cognition & Emotion, 18(8).
- Edwards, T., & Holtzman, N. S. (2017). A meta-analysis of correlations
  between depression and first person singular pronoun use. Journal of
  Research in Personality, 68, 63-68.
- Tackman, A. M., et al. (2019). Depression, negative emotionality, and
  self-referential language. Journal of Personality and Social Psychology.
- Pennebaker, J. W., Boyd, R. L., Jordan, K., & Blackburn, K. (2015). The
  Development and Psychometric Properties of LIWC2015. UT Austin.
- McCarthy, P. M., & Jarvis, S. (2010). MTLD, vocd-D, and HD-D: A validation
  study of sophisticated approaches to lexical diversity assessment.
  Behavior Research Methods, 42(2), 381-392.
- De Choudhury, M., Gamon, M., Counts, S., & Horvitz, E. (2013). Predicting
  Depression via Social Media. ICWSM.
- Eichstaedt, J. C., et al. (2018). Facebook language predicts depression in
  medical records. PNAS, 115(44), 11203-11208.
"""

# ---------------------------------------------------------------------------
# Absolutist words -- the complete 19-item dictionary published in
# Al-Mosaiwi & Johnstone (2018), Table 1. Elevated in anxiety, depression and
# (most strongly) suicidal-ideation forums; tracked symptom severity better
# than negative-emotion words.
# ---------------------------------------------------------------------------
ABSOLUTIST = [
    "absolutely", "all", "always", "complete", "completely", "constant",
    "constantly", "definitely", "entire", "ever", "every", "everyone",
    "everything", "full", "must", "never", "nothing", "totally", "whole",
]

# ---------------------------------------------------------------------------
# Pronoun categories. First-person singular ("I-talk") shows a small but
# extremely robust association with depression / negative emotionality
# (Rude et al. 2004; Edwards & Holtzman 2017; Tackman et al. 2019).
# A shift away from 1st-plural ("we") indexes reduced social integration.
# ---------------------------------------------------------------------------
FIRST_PERSON_SINGULAR = [
    "i", "me", "my", "mine", "myself",
    "i'm", "i've", "i'll", "i'd", "im", "ive",
]
FIRST_PERSON_PLURAL = [
    "we", "us", "our", "ours", "ourselves",
    "we're", "we've", "we'll", "we'd",
]
SECOND_PERSON = [
    "you", "your", "yours", "yourself", "yourselves",
    "you're", "you've", "you'll", "you'd", "u", "ur",
]
THIRD_PERSON = [
    "he", "she", "him", "her", "his", "hers", "himself", "herself",
    "they", "them", "their", "theirs", "themselves",
    "he's", "she's", "he'd", "she'd", "they're", "they've", "they'll", "they'd",
]

# ---------------------------------------------------------------------------
# Affect categories (LIWC2015-style open exemplar lists). Elevated negative
# emotion / reduced positive emotion is the classic depression signature
# (De Choudhury et al. 2013; Eichstaedt et al. 2018).
# ---------------------------------------------------------------------------
NEGATIVE_EMOTION = [
    "hurt", "hurting", "hurts", "hate", "hated", "hates", "hating", "hatred",
    "awful", "terrible", "horrible", "miserable", "misery", "sad", "sadness",
    "depressed", "depressing", "depression", "hopeless", "hopelessness",
    "worthless", "useless", "empty", "emptiness", "numb", "lonely",
    "loneliness", "alone", "abandoned", "rejected", "rejection", "guilt",
    "guilty", "shame", "ashamed", "embarrassed", "embarrassing", "humiliated",
    "fear", "fears", "afraid", "scared", "terrified", "anxious", "anxiety",
    "worry", "worried", "worries", "worrying", "panic", "stress", "stressed",
    "stressful", "overwhelmed", "angry", "anger", "mad", "furious", "rage",
    "annoyed", "irritated", "irritable", "frustrated", "frustrating",
    "frustration", "disgust", "disgusted", "disgusting", "pain", "painful",
    "suffering", "suffer", "suffered", "crying", "cried", "cry", "tears",
    "broken", "despair", "dread", "agony", "distress", "distressed",
    "helpless", "trapped", "exhausted", "drained", "pathetic", "failure",
    "failing", "failed", "regret", "regrets", "bitter", "resentful", "upset",
]
POSITIVE_EMOTION = [
    "happy", "happiness", "joy", "joyful", "love", "loved", "loves", "loving",
    "enjoy", "enjoyed", "enjoying", "enjoyable", "glad", "grateful",
    "gratitude", "thankful", "thanks", "thank", "hope", "hopeful", "excited",
    "exciting", "excitement", "wonderful", "amazing", "awesome", "great",
    "good", "better", "best", "beautiful", "fun", "funny", "laugh", "laughed",
    "laughing", "smile", "smiled", "smiling", "proud", "pride", "calm",
    "peaceful", "peace", "relief", "relieved", "relaxed", "relaxing",
    "comfort", "comfortable", "comforting", "content", "blessed",
    "optimistic", "confident", "confidence", "improve", "improved",
    "improving", "improvement", "succeed", "success", "successful", "win",
    "won", "pleasant", "pleased", "delighted", "cheerful", "warm", "kind",
    "caring", "supportive", "encouraged", "encouraging", "inspired",
]

# Affect subcategories (LIWC2015-style).
ANXIETY = [
    "anxious", "anxiety", "worry", "worried", "worrying", "worries",
    "nervous", "nervously", "panic", "panicking", "panicked", "panics",
    "fear", "fears", "feared", "afraid", "scared", "scary", "terrified",
    "terrifying", "terror", "dread", "dreading", "uneasy", "tense", "tension",
    "stress", "stressed", "stressful", "stressing", "overwhelmed",
    "overwhelming", "apprehensive", "frightened", "frightening", "phobia",
    "paranoid", "paranoia", "restless", "shaky", "trembling", "avoid",
    "avoiding", "avoidance", "obsess", "obsessing", "obsessive", "intrusive",
]
ANGER = [
    "angry", "anger", "mad", "furious", "fury", "rage", "raging", "enraged",
    "hate", "hated", "hates", "hating", "hatred", "hostile", "hostility",
    "annoyed", "annoying", "irritated", "irritating", "irritable",
    "frustrated", "frustrating", "frustration", "resent", "resentful",
    "resentment", "bitter", "bitterness", "pissed", "outraged", "fuming",
    "livid", "aggressive", "aggression", "yelled", "yelling", "screamed",
    "screaming", "argument", "arguments", "fight", "fighting", "fought",
]
SADNESS = [
    "sad", "sadness", "cry", "cried", "crying", "cries", "tears", "tearful",
    "grief", "grieving", "mourn", "mourning", "depressed", "depressing",
    "depression", "miserable", "misery", "hopeless", "hopelessness",
    "despair", "heartbroken", "heartbreak", "lonely", "loneliness", "alone",
    "empty", "emptiness", "numb", "numbness", "gloomy", "sorrow", "hurt",
    "hurting", "loss", "lost", "missing", "miss", "missed", "disappointed",
    "disappointment", "disappointing", "worthless", "unloved", "unwanted",
    "defeated", "discouraged", "melancholy", "weep", "weeping",
]

# ---------------------------------------------------------------------------
# Cognitive process words (insight + causation, LIWC2015-style). Elevated
# cognitive-process language accompanies active meaning-making; specific
# patterns (high cause + high negation) accompany rumination.
# ---------------------------------------------------------------------------
COGNITIVE_PROCESS = [
    "think", "thinking", "thought", "thoughts", "know", "knowing", "knew",
    "known", "knows", "understand", "understanding", "understood", "realize",
    "realized", "realizing", "realise", "realised", "believe", "believed",
    "believing", "believes", "because", "cause", "caused", "causes",
    "causing", "reason", "reasons", "why", "how", "therefore", "hence",
    "thus", "since", "means", "meaning", "meant", "figure", "figured",
    "wonder", "wondering", "wondered", "question", "questions", "questioning",
    "consider", "considering", "considered", "conclude", "concluded",
    "conclusion", "sense", "analyze", "analyse", "reflect", "reflecting",
    "rethink", "process", "processing", "aware", "awareness", "insight",
]
TENTATIVE = [
    "maybe", "perhaps", "possibly", "possible", "probably", "might", "may",
    "could", "seems", "seem", "seemed", "seemingly", "guess", "guessing",
    "guessed", "apparently", "somewhat", "somehow", "unsure", "uncertain",
    "hopefully", "likely", "unlikely", "unclear", "doubt", "doubts",
    "doubtful", "suppose", "supposedly", "assume", "assuming", "kinda",
    "sorta", "almost", "vague", "vaguely", "hesitant",
]
CERTAINTY = [
    "always", "never", "absolutely", "definitely", "certainly", "certain",
    "sure", "surely", "obviously", "obvious", "clearly", "clear",
    "undoubtedly", "undeniable", "truly", "completely", "totally", "entirely",
    "exactly", "precisely", "must", "every", "everything", "everyone",
    "nothing", "all", "fact", "facts", "guaranteed", "inevitable",
    "inevitably", "undeniably", "wholly", "forever",
]
NEGATIONS = [
    "no", "not", "never", "none", "nothing", "nobody", "nowhere", "neither",
    "nor", "can't", "cannot", "won't", "wouldn't", "couldn't", "shouldn't",
    "don't", "doesn't", "didn't", "isn't", "aren't", "wasn't", "weren't",
    "haven't", "hasn't", "hadn't", "ain't", "without", "cant", "wont",
    "dont", "doesnt", "didnt", "isnt", "wasnt", "nope",
]

# ---------------------------------------------------------------------------
# Social words. Reduced social-word use indexes withdrawal; elevated use with
# negative affect indexes interpersonal distress (De Choudhury et al. 2013).
# ---------------------------------------------------------------------------
SOCIAL = [
    "friend", "friends", "friendship", "family", "families", "mother", "mom",
    "mum", "father", "dad", "parent", "parents", "brother", "sister",
    "sibling", "siblings", "son", "daughter", "wife", "husband", "partner",
    "boyfriend", "girlfriend", "people", "person", "talk", "talked",
    "talking", "told", "tell", "telling", "said", "say", "saying", "share",
    "shared", "sharing", "relationship", "relationships", "social",
    "together", "community", "neighbor", "neighbour", "colleague",
    "colleagues", "coworker", "coworkers", "team", "group", "call", "called",
    "calling", "text", "texted", "texting", "message", "messages", "meet",
    "meeting", "met", "visit", "visited", "conversation", "listen",
    "listened", "listening", "support", "supported",
]

# ---------------------------------------------------------------------------
# Body / health / treatment words. Somatic focus and treatment talk; elevated
# in clinical communities (Gkotsis et al. 2016, characterisation of mental
# health subreddits).
# ---------------------------------------------------------------------------
BODY_HEALTH = [
    "body", "head", "headache", "headaches", "brain", "heart", "stomach",
    "chest", "blood", "sleep", "sleeping", "slept", "sleepless", "insomnia",
    "tired", "exhausted", "exhaustion", "fatigue", "fatigued", "sick",
    "sickness", "illness", "ill", "disease", "disorder", "symptom",
    "symptoms", "ache", "aches", "aching", "doctor", "doctors", "hospital",
    "hospitalized", "medication", "medications", "meds", "medicine",
    "therapy", "therapist", "psychiatrist", "psychologist", "counselor",
    "counselling", "counseling", "treatment", "diagnosis", "diagnosed",
    "pills", "dose", "dosage", "prescription", "prescribed", "appetite",
    "eating", "weight", "nausea", "nauseous", "dizzy", "dizziness",
    "breathing", "breath", "muscle", "muscles", "nerves", "health", "healthy",
    "unhealthy", "recovery", "recovering", "relapse", "withdrawal",
]

# ---------------------------------------------------------------------------
# Death / self-harm language. Frequency of death-related language is a key
# feature in suicidality detection research (O'Dea et al. 2015; Coppersmith
# et al. 2018). Measured at the group level only; this tool does not and
# cannot assess individual risk.
# ---------------------------------------------------------------------------
DEATH = [
    "death", "dead", "die", "died", "dies", "dying", "kill", "killed",
    "killing", "grave", "funeral", "coffin", "deceased", "fatal", "lethal",
    "perish", "mortality", "pass away", "passed away",
]

# ---------------------------------------------------------------------------
# Temporal orientation (LIWC2015 focuspast/focuspresent/focusfuture style).
# Past focus accompanies rumination and depression; reduced future focus
# accompanies hopelessness (Eichstaedt et al. 2018 report past-focus and
# self-reference among top depression predictors).
# ---------------------------------------------------------------------------
FOCUS_PAST = [
    "was", "were", "had", "did", "ago", "yesterday", "past", "before",
    "earlier", "previously", "used", "remember", "remembered", "remembering",
    "memories", "memory", "childhood", "grew", "happened", "once", "history",
    "former", "back then", "looking back",
]
FOCUS_PRESENT = [
    "is", "am", "are", "now", "today", "currently", "current", "moment",
    "nowadays", "tonight", "here", "right now", "these days", "at the moment",
]
FOCUS_FUTURE = [
    "will", "gonna", "tomorrow", "soon", "future", "shall", "plan", "plans",
    "planning", "hope", "hoping", "hopefully", "expect", "expecting",
    "anticipate", "eventually", "later", "someday", "upcoming", "going to",
    "looking forward", "one day", "next week", "next month", "next year",
]

# ---------------------------------------------------------------------------
# Swear words (LIWC2015 'swear'). Elevated swearing accompanies anger
# expression and disinhibition.
# ---------------------------------------------------------------------------
SWEAR = [
    "fuck", "fucking", "fucked", "shit", "shitty", "damn", "dammit", "bitch",
    "ass", "asshole", "crap", "crappy", "bullshit", "bastard", "wtf", "af",
]

# ---------------------------------------------------------------------------
# Cognitive distortion schemata. Adapted *subset* of the 241 distortion
# n-grams published in Bathina et al. (2021), Nature Human Behaviour,
# organised by the 12 classic CBT distortion types (Burns, 1980; Beck, 1976).
# Users with depression posted significantly more of these n-grams. For the
# full published list, load it via --custom-lexicons.
# ---------------------------------------------------------------------------
COGNITIVE_DISTORTIONS = {
    "catastrophizing": [
        "will fail", "will go wrong", "will never end", "will be a disaster",
        "going to fail", "going to die", "ruin everything", "worst case",
        "will fall apart", "can't survive", "cant survive",
    ],
    "dichotomous_reasoning": [
        "black and white", "all or nothing", "everyone else", "nothing else",
        "every single", "no one ever", "everybody else", "either way",
        "the only thing", "the only one", "completely alone",
    ],
    "disqualifying_positive": [
        "doesn't count", "does not count", "doesn't matter",
        "does not matter", "doesn't mean anything", "just luck",
        "anyone could have", "not a big deal anyway",
    ],
    "emotional_reasoning": [
        "feel like a failure", "feel like a burden", "feel like an idiot",
        "feel worthless", "feel like garbage", "feel like nothing",
        "i feel useless", "feel so stupid",
    ],
    "fortune_telling": [
        "will never be", "will never get", "never going to", "won't ever",
        "wont ever", "will always be", "it's never going",
        "nothing will change", "never get better", "won't get better",
    ],
    "labeling": [
        "i'm a failure", "i am a failure", "i'm a loser", "i am a loser",
        "i'm worthless", "i am worthless", "i'm useless", "i am useless",
        "i'm a burden", "i am a burden", "i'm broken", "i am broken",
        "i'm stupid", "i am stupid", "i'm pathetic", "i am pathetic",
        "i'm a mess", "i am a mess",
    ],
    "magnification": [
        "the worst", "worst thing ever", "ruined everything",
        "complete disaster", "total disaster", "absolutely unbearable",
        "can't take it anymore", "cant take it anymore",
    ],
    "mental_filtering": [
        "nothing good", "only bad things", "nothing ever goes",
        "can't see anything good", "no point in anything",
    ],
    "mindreading": [
        "they think i", "everyone thinks", "everyone hates", "nobody likes",
        "no one likes", "nobody cares", "no one cares", "they all think",
        "everyone judges", "they must think", "people think i",
        "everybody hates",
    ],
    "overgeneralizing": [
        "always happens", "nothing ever", "never works", "everything always",
        "no one ever", "everyone always", "every time i", "this always",
        "always ends up", "never goes right",
    ],
    "personalizing": [
        "my fault", "all my fault", "because of me", "blame myself",
        "i ruined", "i caused", "i always ruin", "i mess everything",
    ],
    "should_statements": [
        "should have", "shouldn't have", "should not have", "ought to",
        "supposed to be", "should be able", "i must be", "have to be perfect",
    ],
}

# ===========================================================================
# CLINICAL SYMPTOM-DOMAIN LEXICONS
#
# Each domain operationalizes a DSM-5 criterion or RDoC construct as surface
# language, enabling symptom-domain profiling of a community and
# cross-disorder discriminant comparisons (e.g., does r/BPD show more
# emptiness + abandonment language than r/depression, as criterion theory
# predicts?). Mapping noted per domain. These are content-valid seed lists;
# validate/extend for your study population via --custom-lexicons (prefix
# files with "dx_").
# ===========================================================================
CLINICAL_DOMAINS = {
    # MDD criterion A2 (markedly diminished interest/pleasure)
    "anhedonia": [
        "anhedonia", "joyless", "unmotivated", "lost interest", "no interest",
        "don't enjoy", "dont enjoy", "can't enjoy", "cant enjoy",
        "nothing is fun", "no longer enjoy", "stopped caring",
        "don't care anymore", "dont care anymore", "nothing matters",
        "no motivation", "no pleasure", "lost my passion", "feel nothing",
        "don't feel anything", "dont feel anything",
        "going through the motions", "nothing excites me",
    ],
    # Beck hopelessness; proximal suicidality predictor
    "hopelessness": [
        "hopeless", "hopelessness", "pointless", "no future", "no point",
        "what's the point", "whats the point", "give up", "given up",
        "giving up", "never get better", "won't get better",
        "wont get better", "no way out", "nothing will change",
        "beyond help", "lost cause", "no hope", "nothing to look forward",
        "never change", "doomed",
    ],
    # MDD criterion A7 (worthlessness, excessive/inappropriate guilt)
    "worthlessness_guilt": [
        "worthless", "worthlessness", "useless", "guilt", "guilty",
        "ashamed", "shame", "pathetic", "inadequate", "hate myself",
        "hating myself", "disappointed in myself", "let everyone down",
        "let them down", "let people down", "blame myself", "not enough",
        "not good enough", "disgust myself", "disgusted with myself",
        "ruined everything", "deserve to suffer", "don't deserve",
        "dont deserve",
    ],
    # MDD criterion A6 (fatigue, loss of energy)
    "fatigue_energy": [
        "exhausted", "exhausting", "exhaustion", "fatigue", "fatigued",
        "drained", "lethargic", "lethargy", "weary", "sluggish", "burnout",
        "burnt out", "burned out", "no energy", "low energy",
        "can't get out of bed", "cant get out of bed", "so tired",
        "always tired", "tired all the time", "barely function",
        "barely functioning",
    ],
    # MDD criterion A4 (insomnia/hypersomnia); De Choudhury 2013 night signal
    "sleep_disturbance": [
        "insomnia", "sleepless", "nightmare", "nightmares", "oversleep",
        "oversleeping", "oversleep", "can't sleep", "cant sleep",
        "couldn't sleep", "couldnt sleep", "trouble sleeping",
        "trouble falling asleep", "up all night", "awake all night",
        "haven't slept", "havent slept", "sleep all day", "slept all day",
        "sleep schedule", "wide awake", "lie awake", "lying awake",
        "toss and turn", "tossing and turning",
    ],
    # MDD criterion A3 (appetite/weight change); ED language
    "appetite_eating": [
        "overeating", "binge", "binging", "bingeing", "purge", "purging",
        "undereating", "no appetite", "lost my appetite",
        "loss of appetite", "can't eat", "cant eat", "haven't eaten",
        "havent eaten", "forget to eat", "forgot to eat", "binge eating",
        "eating disorder", "skipping meals", "skip meals", "weight loss",
        "weight gain", "gained weight", "lost weight", "force myself to eat",
    ],
    # MDD criterion A8 (diminished concentration); cognitive systems (RDoC)
    "concentration": [
        "unfocused", "distracted", "forgetful", "can't focus", "cant focus",
        "can't concentrate", "cant concentrate", "hard to focus",
        "trouble focusing", "trouble concentrating", "brain fog",
        "mind goes blank", "can't think straight", "cant think straight",
        "memory is bad", "memory problems", "lose track", "zone out",
        "zoning out", "spaced out",
    ],
    # MDD A5 / GAD C1 (psychomotor agitation, restlessness)
    "psychomotor_restless": [
        "restless", "restlessness", "fidgety", "fidgeting", "agitated",
        "agitation", "pacing", "jittery", "antsy", "wired", "keyed up",
        "on edge", "can't sit still", "cant sit still", "crawling out of my skin",
    ],
    # GAD C4 / PTSD E1 / depression-irritability
    "irritability": [
        "irritable", "irritability", "snappy", "short temper",
        "short tempered", "snap at", "snapped at", "lose my temper",
        "lost my temper", "easily annoyed", "everything annoys",
        "sets me off", "set me off", "lash out", "lashing out", "lashed out",
        "fly off the handle",
    ],
    # Panic disorder criterion A (somatic surge symptoms)
    "panic_somatic": [
        "hyperventilating", "hyperventilate", "lightheaded", "dizzy",
        "trembling", "shaking", "sweating", "choking", "smothering",
        "panic attack", "panic attacks", "heart racing", "racing heart",
        "heart pounding", "heart was pounding", "heart pounds",
        "can't breathe", "cant breathe", "couldn't breathe",
        "couldnt breathe", "chest tight", "tight chest", "chest pain",
        "chest hurts", "felt like dying", "thought i was dying",
    ],
    # GAD criterion B (uncontrollable worry); repetitive negative thinking
    "worry_rumination": [
        "overthink", "overthinking", "overthought", "ruminate", "ruminating",
        "rumination", "spiraling", "spiralling", "obsessing",
        "can't stop thinking", "cant stop thinking", "can't stop worrying",
        "cant stop worrying", "racing thoughts", "thoughts racing",
        "what if", "keep thinking about", "replaying", "over and over",
        "stuck in my head", "can't turn my brain off",
        "cant turn my brain off", "worst case scenario",
    ],
    # BPD criterion 7 (chronic emptiness)
    "emptiness": [
        "empty", "emptiness", "hollow", "void", "numb", "numbness",
        "feel nothing inside", "nothing inside",
    ],
    # BPD criterion 3 (identity disturbance)
    "identity_disturbance": [
        "chameleon", "who i am", "who i really am", "don't know who",
        "dont know who", "no identity", "lost myself", "losing myself",
        "not myself", "different person", "sense of self",
        "no sense of self", "fake person", "wearing a mask", "mirror people",
        "no real personality", "change who i am",
    ],
    # BPD criterion 1 (frantic efforts to avoid abandonment)
    "abandonment": [
        "abandon", "abandoned", "abandonment", "clingy", "ghosted",
        "leave me", "leaves me", "left me", "everyone leaves",
        "going to leave", "they'll leave", "theyll leave",
        "afraid of losing", "scared of losing", "fear of being left",
        "push them away", "pushing people away", "pushed him away",
        "pushed her away", "beg them to stay",
    ],
    # BPD criterion 9 / PTSD dissociative subtype (RDoC arousal)
    "dissociation": [
        "dissociate", "dissociated", "dissociating", "dissociation",
        "derealization", "derealisation", "depersonalization",
        "depersonalisation", "autopilot", "detached", "unreal",
        "not real", "isn't real", "isnt real", "doesn't feel real",
        "doesnt feel real", "out of body", "outside my body",
        "watching myself", "auto pilot", "dream like", "like a dream",
        "like a movie", "not in my body", "disconnected from myself",
    ],
    # BPD criteria 6/8 (affective instability, intense anger)
    "emotional_dysregulation": [
        "outburst", "outbursts", "meltdown", "meltdowns", "breakdown",
        "breakdowns", "explosive", "overreact", "overreacted",
        "overreacting", "mood swings", "mood swing", "intense emotions",
        "emotions are intense", "can't control my emotions",
        "cant control my emotions", "can't regulate", "cant regulate",
        "blow up", "blew up", "snapped", "feel everything", "too sensitive",
        "switch so fast", "from one extreme",
    ],
    # BPD criterion 4 / ADHD (impulsivity)
    "impulsivity": [
        "impulsive", "impulsively", "impulsivity", "reckless", "recklessly",
        "on impulse", "in the moment", "couldn't stop myself",
        "couldnt stop myself", "can't help myself", "cant help myself",
        "without thinking", "spur of the moment", "regretted it immediately",
        "acted out", "no self control",
    ],
    # NSSI (DSM-5 section III condition); distinct from suicidality
    "self_harm": [
        "relapse", "relapsed", "urges", "scars", "self harm", "self harming",
        "selfharm", "cut myself", "cutting myself", "hurt myself",
        "hurting myself", "harm myself", "harming myself", "burned myself",
        "burning myself", "the urge to cut", "urge to hurt",
    ],
    # Suicidal ideation (measured at GROUP level only; not a risk screen)
    "suicidality": [
        "suicide", "suicidal", "ideation", "overdose", "kill myself",
        "end my life", "take my own life", "end it all", "want to die",
        "wanna die", "wish i was dead", "wish i were dead",
        "better off dead", "no reason to live", "don't want to be here",
        "dont want to be here", "don't want to exist", "dont want to exist",
        "not wake up", "never wake up", "unalive",
    ],
    # Joiner's interpersonal theory: perceived burdensomeness
    "burdensomeness": [
        "burden", "burdensome", "dead weight", "drag everyone down",
        "dragging everyone down", "in the way", "holding them back",
        "holding everyone back", "better off without me",
        "everyone would be better off", "make their lives harder",
    ],
    # Joiner's interpersonal theory: thwarted belongingness
    "thwarted_belonging": [
        "outsider", "outcast", "alienated", "isolated", "isolating",
        "isolation", "disconnected", "excluded", "don't belong",
        "dont belong", "no one understands", "nobody understands",
        "don't fit in", "dont fit in", "no friends", "no one to talk to",
        "nobody to talk to", "left out", "no one to turn to",
        "alone in this", "invisible to everyone",
    ],
    # PTSD criteria B (intrusion), D (cognition/mood), E (arousal)
    "trauma_ptsd": [
        "trauma", "traumatic", "traumatized", "traumatised", "ptsd",
        "cptsd", "flashback", "flashbacks", "triggered", "triggering",
        "trigger", "triggers", "hypervigilant", "hypervigilance", "abuse",
        "abused", "abuser", "abusive", "assault", "assaulted", "molested",
        "on guard", "can't trust", "cant trust", "reminds me of him",
        "reminds me of her", "reliving",
    ],
    # BPD criterion 9 / psychosis spectrum (persecutory ideation)
    "paranoia_persecution": [
        "paranoid", "paranoia", "suspicious", "conspiracy", "spying",
        "watching me", "following me", "out to get me", "against me",
        "talking about me", "laughing at me", "plotting against",
        "can't trust anyone", "cant trust anyone", "everyone is fake",
    ],
    # OCD criteria (obsessions/compulsions)
    "obsessions_compulsions": [
        "obsession", "obsessions", "obsessive", "compulsion", "compulsions",
        "compulsive", "ritual", "rituals", "contamination", "contaminated",
        "germs", "intrusive thoughts", "intrusive thought", "need to check",
        "keep checking", "checking over and over", "wash my hands",
        "in a specific order", "reassurance seeking", "seeking reassurance",
    ],
    # Manic/hypomanic episode criteria (bipolar spectrum)
    "mania_activation": [
        "manic", "mania", "hypomanic", "hypomania", "euphoric", "euphoria",
        "invincible", "grandiose", "unstoppable", "racing thoughts",
        "didn't need sleep", "didnt need sleep", "no need for sleep",
        "spending spree", "spent all my money", "talking fast",
        "so much energy", "on top of the world", "ideas racing",
    ],
    # Substance use (self-medication pathway)
    "substance_use": [
        "drunk", "drinking", "alcohol", "alcoholic", "wasted", "hungover",
        "weed", "stoned", "drugs", "cocaine", "addiction", "addicted",
        "addict", "sober", "sobriety", "nicotine", "smoking", "vaping",
        "self medicate", "self medicating", "to numb the", "drink to forget",
        "high all the time",
    ],
}

# ===========================================================================
# FUNCTION-WORD CLASSES -- style and analytic-thinking analysis.
# The Categorical-Dynamic Index / analytic thinking dimension is computed
# from these classes (Pennebaker, Chung, Frazee, Lavergne & Beaver 2014,
# PLOS ONE: "When Small Words Foretell Academic Success").
# ===========================================================================
ARTICLES = ["a", "an", "the"]
PREPOSITIONS = [
    "about", "above", "across", "after", "against", "along", "among",
    "around", "at", "before", "behind", "below", "beneath", "beside",
    "between", "beyond", "by", "despite", "down", "during", "except", "for",
    "from", "in", "inside", "into", "near", "of", "off", "on", "onto", "out",
    "outside", "over", "past", "through", "throughout", "till", "to",
    "toward", "towards", "under", "until", "up", "upon", "with", "within",
    "without",
]
AUXILIARY_VERBS = [
    "am", "is", "are", "was", "were", "be", "been", "being", "have", "has",
    "had", "having", "do", "does", "did", "doing", "will", "would", "can",
    "could", "shall", "should", "may", "might", "must", "ought", "won't",
    "wouldn't", "can't", "cannot", "couldn't", "shouldn't", "don't",
    "doesn't", "didn't", "isn't", "aren't", "wasn't", "weren't", "haven't",
    "hasn't", "hadn't", "gonna", "gotta",
]
COMMON_ADVERBS = [
    "very", "really", "just", "so", "too", "also", "quite", "rather",
    "almost", "always", "never", "often", "sometimes", "usually", "rarely",
    "hardly", "barely", "again", "still", "even", "only", "maybe", "perhaps",
    "here", "there", "now", "then", "soon", "already", "finally",
    "especially", "actually", "basically", "literally", "totally",
    "completely", "pretty", "fairly", "extremely", "definitely", "probably",
]
CONJUNCTIONS = [
    "and", "but", "or", "nor", "so", "yet", "because", "although", "though",
    "while", "whereas", "if", "unless", "until", "since", "when", "whenever",
    "where", "wherever", "as",
]
IMPERSONAL_PRONOUNS = [
    "it", "its", "it's", "this", "that", "these", "those", "anything",
    "anyone", "anybody", "something", "someone", "somebody", "nothing",
    "everything", "everyone", "everybody", "nobody", "what", "which", "who",
    "whom", "whose", "whatever", "whoever", "other", "others", "another",
]

# Intensifiers: emotional amplification / dysregulated intensity.
INTENSIFIERS = [
    "very", "really", "so", "extremely", "incredibly", "absolutely",
    "totally", "completely", "utterly", "insanely", "super", "deeply",
    "severely", "intensely", "overwhelmingly", "unbearably", "extraordinarily",
]

# Connectives (Coh-Metrix style; Graesser, McNamara, Louwerse & Cai 2004).
# Discourse cohesion devices; reduced causal connectives accompany reduced
# coherence in psychosis-spectrum language research.
CONNECTIVES = {
    "connective_causal": [
        "because", "therefore", "thus", "hence", "consequently",
        "as a result", "due to", "because of", "that's why", "thats why",
        "which is why", "leads to", "led to",
    ],
    "connective_adversative": [
        "but", "however", "although", "though", "whereas", "nevertheless",
        "instead", "despite", "on the other hand", "even though",
        "in spite of", "regardless",
    ],
    "connective_temporal": [
        "when", "then", "while", "after", "before", "until", "finally",
        "eventually", "meanwhile", "suddenly", "afterwards", "at first",
        "after that", "as soon as",
    ],
    "connective_additive": [
        "also", "moreover", "furthermore", "besides", "in addition",
        "as well", "on top of that", "not to mention",
    ],
}

FUNCTION_CLASSES = {
    "articles": ARTICLES,
    "prepositions": PREPOSITIONS,
    "aux_verbs": AUXILIARY_VERBS,
    "common_adverbs": COMMON_ADVERBS,
    "conjunctions": CONJUNCTIONS,
    "impersonal_pronouns": IMPERSONAL_PRONOUNS,
    "intensifiers": INTENSIFIERS,
}

# Categories exposed to the analyzer: name -> word/phrase list.
CATEGORIES = {
    "absolutist": ABSOLUTIST,
    "pronoun_1st_singular": FIRST_PERSON_SINGULAR,
    "pronoun_1st_plural": FIRST_PERSON_PLURAL,
    "pronoun_2nd": SECOND_PERSON,
    "pronoun_3rd": THIRD_PERSON,
    "negative_emotion": NEGATIVE_EMOTION,
    "positive_emotion": POSITIVE_EMOTION,
    "anxiety_words": ANXIETY,
    "anger_words": ANGER,
    "sadness_words": SADNESS,
    "cognitive_process": COGNITIVE_PROCESS,
    "tentative": TENTATIVE,
    "certainty": CERTAINTY,
    "negations": NEGATIONS,
    "social": SOCIAL,
    "body_health": BODY_HEALTH,
    "death": DEATH,
    "focus_past": FOCUS_PAST,
    "focus_present": FOCUS_PRESENT,
    "focus_future": FOCUS_FUTURE,
    "swear": SWEAR,
}
