#!/usr/bin/env python3
"""
psychddit -- psycholinguistic analysis of subreddit language.

Scrapes posts (and optionally comments) from a subreddit and computes a
research-grade battery of psycholinguistic markers:

Theory-driven (per post, ~105 features)
  * Absolutist index                  (Al-Mosaiwi & Johnstone 2018)
  * Pronoun profile, I-talk, self/other & I/we ratios
                                      (Rude et al. 2004; Edwards & Holtzman 2017)
  * Cognitive-distortion schemata     (Bathina et al. 2021, Nat. Hum. Behav.)
  * 24 clinical symptom-domain lexicons mapped to DSM-5 criteria and RDoC
    constructs (anhedonia, hopelessness, emptiness, dissociation,
    abandonment, suicidality, burdensomeness, thwarted belonging, ...)
  * LIWC2015-style affect/cognition categories (open exemplar lists)
  * Analytic-thinking index (Categorical-Dynamic Index; Pennebaker et al. 2014)
  * Lexical diversity: TTR, MATTR, MTLD, HD-D (McCarthy & Jarvis 2010)
  * Information theory: word entropy, compressibility, repetitiveness
  * Discourse cohesion: adjacent-sentence overlap, connective profile
    (Coh-Metrix tradition; Graesser et al. 2004)
  * Temporal orientation, negations, tentativeness/certainty, intensifiers
  * Readability: Flesch, FK, Gunning Fog, SMOG, Coleman-Liau, ARI
  * Style: exclamations, questions, ellipses, ALL-CAPS, emoji
  * Optional VADER sentiment if `vaderSentiment` is installed

Data-driven (corpus level, hypothesis-generating)
  * Distinctive vocabulary: weighted log-odds with informative Dirichlet
    prior, unigrams + bigrams (Monroe, Colaresi & Quinn 2008)
  * Circadian posting profile and night-posting share (De Choudhury 2013)

Inference (with --compare)
  * Mann-Whitney U (tie-corrected), Cohen's d, Hedges' g, rank-biserial r
  * Benjamini-Hochberg FDR across all features
  * Bootstrap 95% CIs for key-marker mean differences
  * Author-level robustness re-analysis (independence check)
  * Spearman inter-marker correlations (convergent validity)

Usage:
    python psychddit.py BPD --compare CasualConversation --limit 500
    python psychddit.py depression --sort new,top --comments 300 --limit 800
    python psychddit.py BPD --input-jsonl results/run1/BPD_posts.jsonl

ETHICS: descriptive, group-level analysis of public posts only. This tool
does not diagnose anyone and must not be used to assess individuals.
Obtain IRB/ethics approval before using in human-subjects research.
"""

import argparse
import base64
import csv
import gzip
import hashlib
import html
import json
import math
import os
import random
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zlib
from collections import Counter, OrderedDict
from datetime import datetime, timezone

from lexicons import (CATEGORIES, CLINICAL_DOMAINS, COGNITIVE_DISTORTIONS,
                      CONNECTIVES, FUNCTION_CLASSES)

try:
    from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
    _VADER = SentimentIntensityAnalyzer()
except ImportError:
    _VADER = None

USER_AGENT = "psychddit/2.0 (academic psycholinguistics research script)"
TOKEN_RE = re.compile(r"[a-z]+(?:'[a-z]+)*")
SENT_SPLIT_RE = re.compile(r"(?<=[.!?])\s+|\n+")
CODEBLOCK_RE = re.compile(r"```.*?```", re.S)
ALLCAPS_RE = re.compile(r"\b[A-Z]{3,}\b")
EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF☀-➿⬀-⯿]|:\\)|:\\(|:D|D:|<3|:'\\(")
MTLD_MIN_TOKENS = 50   # below this MTLD/HD-D are unstable
HDD_SAMPLE = 42        # standard HD-D draw size (McCarthy & Jarvis 2010)
MATTR_WINDOW = 50
NIGHT_HOURS = {22, 23, 0, 1, 2, 3, 4, 5}  # UTC; see report caveat

SELF_TOKENS = {"i", "i'm", "i've", "i'll", "i'd", "im", "ive"}

# Markers given extra treatment (bootstrap CIs, console summary).
KEY_MARKERS = [
    "rate_pronoun_1st_singular", "rate_absolutist", "rate_negative_emotion",
    "rate_positive_emotion", "distortions_total", "rate_dx_hopelessness",
    "rate_dx_suicidality", "rate_dx_emptiness", "rate_dx_worry_rumination",
    "analytic_thinking", "mtld", "negativity_index",
]
# Markers in the convergent-validity correlation matrix.
CORR_MARKERS = [
    "rate_pronoun_1st_singular", "rate_absolutist", "rate_negative_emotion",
    "distortions_total", "rate_dx_hopelessness", "rate_dx_worry_rumination",
    "rate_dx_emptiness", "rate_dx_suicidality", "analytic_thinking", "mtld",
]


# ---------------------------------------------------------------------------
# Text cleaning & tokenization
# ---------------------------------------------------------------------------

def clean_text(text):
    """Strip markdown artifacts and text that is not the author's own words."""
    text = text.replace("’", "'").replace("‘", "'")
    text = text.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    text = text.replace("&#x200B;", " ").replace("​", " ")
    text = CODEBLOCK_RE.sub(" ", text)
    text = re.sub(r"^\s*>.*$", " ", text, flags=re.M)  # quotes: not author's words
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # md links -> anchor text
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"[*_~^#|`]+", " ", text)
    return text


def tokenize(text):
    return TOKEN_RE.findall(text.lower())


def split_sentences(text):
    parts = SENT_SPLIT_RE.split(text)
    return [p for p in parts if re.search(r"[a-zA-Z]", p)]


def count_syllables(word):
    word = re.sub(r"[^a-z]", "", word.lower())
    if not word:
        return 0
    groups = re.findall(r"[aeiouy]+", word)
    n = len(groups)
    if word.endswith("e") and not word.endswith(("le", "ee", "ye")) and n > 1:
        n -= 1
    return max(1, n)


# ---------------------------------------------------------------------------
# Lexicon compilation
# ---------------------------------------------------------------------------

def compile_lexicons(categories):
    compiled = {}
    for name, entries in categories.items():
        singles, phrases = set(), []
        for entry in entries:
            toks = tokenize(entry)
            if not toks:
                continue
            if len(toks) == 1:
                singles.add(toks[0])
            else:
                phrases.append(" ".join(toks))
        # Avoid double counting within a category: drop phrases already
        # covered by a single word or by a shorter phrase of the same
        # category (e.g. "all my fault" vs "my fault").
        phrases.sort(key=len)
        kept = []
        for ph in phrases:
            if any(t in singles for t in ph.split()):
                continue
            if any(" %s " % k in " %s " % ph for k in kept):
                continue
            kept.append(ph)
        compiled[name] = (singles, kept)
    return compiled


def count_matches(token_counts, joined, singles, phrases):
    n = sum(token_counts[w] for w in singles)
    for ph in phrases:
        n += joined.count(" %s " % ph)
    return n


def load_custom_lexicons(directory):
    """Each <name>.txt adds/overrides a category; 'dx_<name>.txt' targets
    clinical domains, 'distortion_<name>.txt' targets distortion types.
    One word or phrase per line; '#' starts a comment."""
    custom = {}
    for fname in sorted(os.listdir(directory)):
        if not fname.endswith(".txt"):
            continue
        name = os.path.splitext(fname)[0].lower()
        entries = []
        with open(os.path.join(directory, fname), encoding="utf-8") as fh:
            for line in fh:
                line = line.split("#", 1)[0].strip()
                if line:
                    entries.append(line)
        if entries:
            custom[name] = entries
    return custom


# ---------------------------------------------------------------------------
# Lexical diversity & information-theoretic measures
# ---------------------------------------------------------------------------

def _mtld_pass(tokens, threshold=0.72):
    factors, types, count = 0.0, set(), 0
    for tok in tokens:
        count += 1
        types.add(tok)
        if len(types) / count <= threshold:
            factors += 1.0
            types, count = set(), 0
    if count > 0:
        ttr = len(types) / count
        if ttr < 1.0:
            factors += (1.0 - ttr) / (1.0 - threshold)
    return len(tokens) / factors if factors > 0 else float(len(tokens))


def mtld(tokens):
    """MTLD (McCarthy & Jarvis 2010): forward+backward mean, threshold .72."""
    if len(tokens) < MTLD_MIN_TOKENS:
        return None
    return (_mtld_pass(tokens) + _mtld_pass(tokens[::-1])) / 2.0


def mattr(tokens, window=MATTR_WINDOW):
    """Moving-average TTR (Covington & McFall 2010); length-robust."""
    if len(tokens) < window:
        return None
    ttrs = []
    counts = Counter(tokens[:window])
    ttrs.append(len(counts) / window)
    for i in range(window, len(tokens)):
        out_tok, in_tok = tokens[i - window], tokens[i]
        counts[in_tok] += 1
        counts[out_tok] -= 1
        if counts[out_tok] == 0:
            del counts[out_tok]
        ttrs.append(len(counts) / window)
    return statistics.fmean(ttrs)


def _log_comb(n, k):
    if k < 0 or k > n:
        return float("-inf")
    return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1))


def hdd(tokens, sample=HDD_SAMPLE):
    """HD-D lexical diversity: expected proportion of types in a random
    draw of `sample` tokens (hypergeometric; McCarthy & Jarvis 2010)."""
    n = len(tokens)
    if n < MTLD_MIN_TOKENS:
        return None
    counts = Counter(tokens)
    total = 0.0
    log_denom = _log_comb(n, sample)
    for freq in counts.values():
        # P(type absent from sample)
        p_absent = math.exp(_log_comb(n - freq, sample) - log_denom) \
            if n - freq >= sample else 0.0
        total += 1.0 - p_absent
    return total / sample


def word_entropy(token_counts, n_words):
    """Shannon entropy of the word distribution (bits)."""
    h = 0.0
    for c in token_counts.values():
        p = c / n_words
        h -= p * math.log2(p)
    return h


# ---------------------------------------------------------------------------
# Feature extraction
# ---------------------------------------------------------------------------

class Analyzer:
    def __init__(self, categories=None, domains=None, distortions=None):
        self.categories = compile_lexicons(categories or CATEGORIES)
        self.domains = compile_lexicons(domains or CLINICAL_DOMAINS)
        self.distortions = compile_lexicons(distortions or COGNITIVE_DISTORTIONS)
        self.functions = compile_lexicons(FUNCTION_CLASSES)
        self.connectives = compile_lexicons(CONNECTIVES)
        # function-word set used to isolate content words for cohesion
        fw = set()
        for singles, _ in self.functions.values():
            fw |= singles
        for name in ("pronoun_1st_singular", "pronoun_1st_plural",
                     "pronoun_2nd", "pronoun_3rd", "negations"):
            fw |= self.categories[name][0]
        self.function_word_set = fw

    def analyze(self, raw_text):
        text = clean_text(raw_text)
        tokens = tokenize(text)
        n_words = len(tokens)
        if n_words == 0:
            return None
        sentences = split_sentences(text) or [text]
        sent_tokens = [t for t in (tokenize(s) for s in sentences) if t]
        if not sent_tokens:
            sent_tokens = [tokens]
        n_sents = len(sent_tokens)
        sent_lens = [len(t) for t in sent_tokens]

        syllables = sum(count_syllables(t) for t in tokens)
        polysyll = sum(1 for t in tokens if count_syllables(t) >= 3)
        letters = sum(len(t.replace("'", "")) for t in tokens)
        wps = n_words / n_sents
        spw = syllables / n_words
        lpw = letters / n_words

        token_counts = Counter(tokens)
        joined = " %s " % " ".join(tokens)
        per1k = 1000.0 / n_words

        f = OrderedDict()

        # --- structure ---
        f["word_count"] = n_words
        f["sentence_count"] = n_sents
        f["words_per_sentence"] = round(wps, 3)
        f["sd_sentence_length"] = round(
            statistics.stdev(sent_lens), 3) if n_sents > 1 else 0.0
        f["avg_word_length"] = round(lpw, 3)
        f["rate_long_words"] = round(
            sum(1 for t in tokens if len(t) > 6) * per1k, 3)

        # --- readability ---
        f["flesch_reading_ease"] = round(206.835 - 1.015 * wps - 84.6 * spw, 2)
        f["fk_grade_level"] = round(0.39 * wps + 11.8 * spw - 15.59, 2)
        f["gunning_fog"] = round(0.4 * (wps + 100.0 * polysyll / n_words), 2)
        f["smog"] = round(
            1.0430 * math.sqrt(polysyll * 30.0 / n_sents) + 3.1291, 2)
        f["coleman_liau"] = round(
            0.0588 * lpw * 100 - 0.296 * (n_sents / n_words * 100) - 15.8, 2)
        f["ari"] = round(4.71 * lpw + 0.5 * wps - 21.43, 2)

        # --- lexical diversity ---
        f["type_token_ratio"] = round(len(token_counts) / n_words, 4)
        v = mattr(tokens)
        f["mattr_50"] = round(v, 4) if v is not None else None
        v = mtld(tokens)
        f["mtld"] = round(v, 2) if v is not None else None
        v = hdd(tokens)
        f["hdd_42"] = round(v, 4) if v is not None else None

        # --- information theory / repetitiveness ---
        h = word_entropy(token_counts, n_words)
        f["word_entropy"] = round(h, 3)
        f["norm_entropy"] = round(
            h / math.log2(len(token_counts)), 4) if len(token_counts) > 1 else 0.0
        if len(text) >= 200:
            raw_bytes = " ".join(tokens).encode()
            f["compression_ratio"] = round(
                len(zlib.compress(raw_bytes, 6)) / len(raw_bytes), 4)
        else:
            f["compression_ratio"] = None
        bigrams = [" ".join(p) for p in zip(tokens, tokens[1:])]
        f["repeated_bigram_prop"] = round(
            1.0 - len(set(bigrams)) / len(bigrams), 4) if len(bigrams) >= 10 else None

        # --- style / paralinguistics ---
        f["rate_exclamations"] = round(text.count("!") * per1k, 3)
        f["rate_questions"] = round(text.count("?") * per1k, 3)
        f["rate_ellipses"] = round(
            (text.count("...") + text.count("…")) * per1k, 3)
        f["rate_allcaps"] = round(len(ALLCAPS_RE.findall(text)) * per1k, 3)
        f["rate_emoji"] = round(len(EMOJI_RE.findall(text)) * per1k, 3)

        # --- function-word classes & analytic thinking (CDI) ---
        fn_counts = {}
        for name, (singles, phrases) in self.functions.items():
            c = count_matches(token_counts, joined, singles, phrases)
            fn_counts[name] = c
            f["rate_" + name] = round(c * per1k, 3)

        cat_counts = {}
        for name, (singles, phrases) in self.categories.items():
            cat_counts[name] = count_matches(token_counts, joined,
                                             singles, phrases)
        ppron = (cat_counts["pronoun_1st_singular"]
                 + cat_counts["pronoun_1st_plural"]
                 + cat_counts["pronoun_2nd"] + cat_counts["pronoun_3rd"])
        pct = 100.0 / n_words
        # Categorical-Dynamic Index rescaled to 0-100
        # (Pennebaker et al. 2014; LIWC "Analytic" summary dimension).
        cdi = (30.0
               + fn_counts["articles"] * pct + fn_counts["prepositions"] * pct
               - ppron * pct - fn_counts["impersonal_pronouns"] * pct
               - fn_counts["aux_verbs"] * pct - fn_counts["conjunctions"] * pct
               - fn_counts["common_adverbs"] * pct
               - cat_counts["negations"] * pct)
        f["analytic_thinking"] = round(min(100.0, max(0.0, cdi)), 2)

        # --- pronoun ratios ---
        c1, cw = cat_counts["pronoun_1st_singular"], cat_counts["pronoun_1st_plural"]
        c23 = cat_counts["pronoun_2nd"] + cat_counts["pronoun_3rd"]
        f["i_we_ratio"] = round(c1 / (c1 + cw), 4) if (c1 + cw) > 0 else None
        f["self_other_ratio"] = round(
            c1 / (c1 + c23), 4) if (c1 + c23) > 0 else None
        f["sentence_initial_i"] = round(
            sum(1 for st in sent_tokens if st[0] in SELF_TOKENS) / n_sents, 4)

        # --- discourse cohesion ---
        if n_sents > 1:
            overlaps = []
            content_sets = [set(st) - self.function_word_set
                            for st in sent_tokens]
            for s1, s2 in zip(content_sets, content_sets[1:]):
                union = s1 | s2
                if union:
                    overlaps.append(len(s1 & s2) / len(union))
            f["cohesion_adjacent_overlap"] = round(
                statistics.fmean(overlaps), 4) if overlaps else None
        else:
            f["cohesion_adjacent_overlap"] = None
        for name, (singles, phrases) in self.connectives.items():
            f["rate_" + name] = round(
                count_matches(token_counts, joined, singles, phrases) * per1k, 3)

        # --- LIWC-style categories ---
        for name in self.categories:
            f["rate_" + name] = round(cat_counts[name] * per1k, 3)

        # --- clinical symptom domains (DSM-5 / RDoC mapped) ---
        for name, (singles, phrases) in self.domains.items():
            c = count_matches(token_counts, joined, singles, phrases)
            f["rate_dx_" + name] = round(c * per1k, 3)

        # --- cognitive distortions ---
        total_dist = 0
        for dtype, (singles, phrases) in self.distortions.items():
            c = count_matches(token_counts, joined, singles, phrases)
            total_dist += c
            f["distortion_" + dtype] = round(c * per1k, 3)
        f["distortions_total"] = round(total_dist * per1k, 3)

        # --- exploratory composites (flagged as such in the report) ---
        f["rigidity_index"] = round(
            f["rate_absolutist"] + f["rate_certainty"] - f["rate_tentative"], 3)
        f["negativity_index"] = round(
            f["rate_negative_emotion"] - f["rate_positive_emotion"], 3)

        if _VADER is not None:
            f["vader_compound"] = round(
                _VADER.polarity_scores(text)["compound"], 4)
        return f


# ---------------------------------------------------------------------------
# Reddit scraping. Three access tiers, tried in order:
#   1. OAuth API (REDDIT_CLIENT_ID / REDDIT_CLIENT_SECRET env vars)
#   2. Public JSON listings
#   3. Atom/RSS feeds (works on networks where Reddit blocks JSON)
# ---------------------------------------------------------------------------

class FetchBlocked(Exception):
    pass


def _http_get(url, params, headers, max_retries=4):
    qs = urllib.parse.urlencode(params)
    hdrs = {"User-Agent": USER_AGENT, "Accept-Encoding": "gzip"}
    hdrs.update(headers or {})
    req = urllib.request.Request("%s?%s" % (url, qs), headers=hdrs)
    delay = 5
    for attempt in range(max_retries):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                raw = resp.read()
                if resp.headers.get("Content-Encoding") == "gzip":
                    raw = gzip.decompress(raw)
                return raw.decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and attempt < max_retries - 1:
                print("  HTTP %d, retrying in %ds..." % (e.code, delay),
                      file=sys.stderr)
                time.sleep(delay)
                delay *= 2
                continue
            if e.code == 403:
                raise FetchBlocked(url)
            if e.code == 404:
                raise SystemExit("ERROR: HTTP 404 for %s -- subreddit not "
                                 "found (banned or misspelled?)." % url)
            raise
        except urllib.error.URLError as e:
            if attempt < max_retries - 1:
                time.sleep(delay)
                delay *= 2
                continue
            raise SystemExit("ERROR: network failure: %s" % e)


_OAUTH_TOKEN = None


def _oauth_headers():
    """Application-only OAuth via REDDIT_CLIENT_ID/REDDIT_CLIENT_SECRET."""
    global _OAUTH_TOKEN
    cid = os.environ.get("REDDIT_CLIENT_ID")
    secret = os.environ.get("REDDIT_CLIENT_SECRET")
    if not (cid and secret):
        return None
    if _OAUTH_TOKEN is None:
        body = urllib.parse.urlencode({"grant_type": "client_credentials"})
        basic = base64.b64encode(("%s:%s" % (cid, secret)).encode()).decode()
        req = urllib.request.Request(
            "https://www.reddit.com/api/v1/access_token",
            data=body.encode(),
            headers={"User-Agent": USER_AGENT,
                     "Authorization": "Basic " + basic})
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                _OAUTH_TOKEN = json.loads(resp.read().decode())["access_token"]
            print("Authenticated with Reddit OAuth API.")
        except Exception as e:
            print("WARNING: OAuth authentication failed (%s); falling back "
                  "to unauthenticated access." % e, file=sys.stderr)
            return None
    return {"Authorization": "bearer " + _OAUTH_TOKEN}


def _hash_author(author, keep_authors):
    author = author or "[deleted]"
    if not keep_authors and author not in ("[deleted]", "AutoModerator"):
        author = hashlib.sha256(author.encode()).hexdigest()[:12]
    return author


def _make_post(subreddit, pid, author, title, selftext, created_utc,
               keep_authors, kind="post", score=None, upvote_ratio=None,
               num_comments=None, permalink=None):
    return {"id": pid, "kind": kind, "subreddit": subreddit,
            "created_utc": created_utc,
            "author": _hash_author(author, keep_authors),
            "title": title or "", "selftext": selftext or "",
            "score": score, "upvote_ratio": upvote_ratio,
            "num_comments": num_comments, "permalink": permalink}


def _fetch_listing_json(subreddit, listing, limit, timeframe, keep_authors,
                        oauth, seen):
    host = "https://oauth.reddit.com" if oauth else "https://www.reddit.com"
    url = "%s/r/%s/%s%s" % (host, subreddit, listing,
                            "" if oauth else ".json")
    posts, after = [], None
    kind = "comment" if listing == "comments" else "post"
    while len(posts) < limit:
        params = {"limit": 100, "raw_json": 1}
        if listing == "top":
            params["t"] = timeframe
        if after:
            params["after"] = after
        data = json.loads(_http_get(url, params, oauth))
        children = data.get("data", {}).get("children", [])
        if not children:
            break
        for child in children:
            d = child.get("data", {})
            pid = d.get("id")
            if not pid or pid in seen or d.get("stickied"):
                continue
            seen.add(pid)
            posts.append(_make_post(
                d.get("subreddit", subreddit), pid, d.get("author"),
                "" if kind == "comment" else d.get("title"),
                d.get("body") if kind == "comment" else d.get("selftext"),
                d.get("created_utc"), keep_authors, kind, d.get("score"),
                d.get("upvote_ratio"), d.get("num_comments"),
                d.get("permalink")))
        after = data.get("data", {}).get("after")
        print("  ...%d %ss" % (len(posts), kind))
        if not after:
            break
        time.sleep(1.1)
    return posts[:limit]


_ATOM_NS = {"a": "http://www.w3.org/2005/Atom"}
_HTML_TAG_RE = re.compile(r"<[^>]+>")
_MD_DIV_RE = re.compile(r'<div class="md">(.*?)</div>', re.S)


def _strip_html(fragment):
    fragment = re.sub(r"<br\s*/?>|</p>|</li>", "\n", fragment)
    return html.unescape(_HTML_TAG_RE.sub(" ", fragment))


def _fetch_listing_rss(subreddit, listing, limit, timeframe, keep_authors,
                       seen):
    url = "https://www.reddit.com/r/%s/%s/.rss" % (subreddit, listing)
    kind = "comment" if listing == "comments" else "post"
    posts, after = [], None
    while len(posts) < limit:
        params = {"limit": 100}
        if listing == "top":
            params["t"] = timeframe
        if after:
            params["after"] = after
            params["count"] = len(posts)
        root = ET.fromstring(_http_get(url, params, None))
        entries = root.findall("a:entry", _ATOM_NS)
        if not entries:
            break
        new_this_page = 0
        full_id = None
        for entry in entries:
            full_id = entry.findtext("a:id", "", _ATOM_NS)  # "t3_x"/"t1_x"
            pid = full_id.split("_", 1)[-1]
            if not pid or pid in seen:
                continue
            seen.add(pid)
            new_this_page += 1
            author = (entry.findtext("a:author/a:name", "", _ATOM_NS)
                      or "").removeprefix("/u/")
            content = entry.findtext("a:content", "", _ATOM_NS) or ""
            m = _MD_DIV_RE.search(content)
            body = _strip_html(m.group(1)).strip() if m else ""
            published = entry.findtext("a:published", "", _ATOM_NS) \
                or entry.findtext("a:updated", "", _ATOM_NS)
            try:
                created = datetime.fromisoformat(published).timestamp()
            except ValueError:
                created = None
            title = "" if kind == "comment" else html.unescape(
                entry.findtext("a:title", "", _ATOM_NS))
            posts.append(_make_post(subreddit, pid, author, title, body,
                                    created, keep_authors, kind))
            if len(posts) >= limit:
                break
        print("  ...%d %ss" % (len(posts), kind))
        if new_this_page == 0 or len(entries) < 25 or not full_id:
            break
        after = full_id
        time.sleep(1.1)
    return posts[:limit]


def _fetch_listing(subreddit, listing, limit, timeframe, keep_authors, seen):
    oauth = _oauth_headers()
    if oauth:
        try:
            return _fetch_listing_json(subreddit, listing, limit, timeframe,
                                       keep_authors, oauth, seen)
        except FetchBlocked:
            print("  OAuth API blocked; trying public access...",
                  file=sys.stderr)
    try:
        return _fetch_listing_json(subreddit, listing, limit, timeframe,
                                   keep_authors, None, seen)
    except FetchBlocked:
        print("  Public JSON blocked on this network; falling back to RSS "
              "(no score metadata).", file=sys.stderr)
    try:
        return _fetch_listing_rss(subreddit, listing, limit, timeframe,
                                  keep_authors, seen)
    except FetchBlocked:
        raise SystemExit(
            "ERROR: Reddit is blocking all unauthenticated access from this "
            "network. Create a (free) script app at "
            "https://www.reddit.com/prefs/apps and set REDDIT_CLIENT_ID and "
            "REDDIT_CLIENT_SECRET, or analyze an archived corpus via "
            "--input-jsonl.")


def fetch_corpus(subreddit, limit, sorts, timeframe, keep_authors,
                 n_comments=0):
    """Fetch posts across one or more listings (deduplicated), plus
    optionally recent comments, to maximize corpus size."""
    seen, corpus = set(), []
    for listing in sorts:
        print("Fetching up to %d posts from r/%s (sort=%s)..."
              % (limit, subreddit, listing))
        corpus.extend(_fetch_listing(subreddit, listing, limit, timeframe,
                                     keep_authors, seen))
    if n_comments > 0:
        print("Fetching up to %d recent comments from r/%s..."
              % (n_comments, subreddit))
        corpus.extend(_fetch_listing(subreddit, "comments", n_comments,
                                     timeframe, keep_authors, seen))
    return corpus


def post_text(post):
    body = post.get("selftext") or ""
    if body.strip() in ("[removed]", "[deleted]"):
        body = ""
    if post.get("kind") == "comment":
        return body.strip()
    return (post.get("title", "") + "\n\n" + body).strip()


# ---------------------------------------------------------------------------
# Statistics
# ---------------------------------------------------------------------------

def aggregate(rows):
    out = OrderedDict()
    if not rows:
        return out
    for key in rows[0]:
        vals = [r[key] for r in rows if r.get(key) is not None]
        if not vals:
            out[key] = {"n": 0}
            continue
        out[key] = {
            "n": len(vals),
            "mean": round(statistics.fmean(vals), 4),
            "sd": round(statistics.stdev(vals), 4) if len(vals) > 1 else 0.0,
            "median": round(statistics.median(vals), 4),
        }
    return out


def cohens_d(x, y):
    n1, n2 = len(x), len(y)
    if n1 < 2 or n2 < 2:
        return 0.0
    v1, v2 = statistics.variance(x), statistics.variance(y)
    pooled = ((n1 - 1) * v1 + (n2 - 1) * v2) / (n1 + n2 - 2)
    if pooled == 0:
        return 0.0
    return (statistics.fmean(x) - statistics.fmean(y)) / math.sqrt(pooled)


def hedges_g(d, n1, n2):
    """Small-sample bias-corrected d (Hedges 1981)."""
    df = n1 + n2 - 2
    if df <= 0:
        return d
    return d * (1.0 - 3.0 / (4.0 * (n1 + n2) - 9.0))


def mann_whitney_u(x, y):
    """Two-sided Mann-Whitney U, normal approximation with tie correction.
    Returns (U1, rank-biserial r, p). r_rb equals Cliff's delta."""
    n1, n2 = len(x), len(y)
    if n1 == 0 or n2 == 0:
        return 0.0, 0.0, 1.0
    combined = sorted([(v, 0) for v in x] + [(v, 1) for v in y],
                      key=lambda t: t[0])
    ranks = [0.0] * len(combined)
    tie_term, i = 0.0, 0
    while i < len(combined):
        j = i
        while j + 1 < len(combined) and combined[j + 1][0] == combined[i][0]:
            j += 1
        avg_rank = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[k] = avg_rank
        t = j - i + 1
        if t > 1:
            tie_term += t ** 3 - t
        i = j + 1
    r1 = sum(r for r, (_, g) in zip(ranks, combined) if g == 0)
    u1 = r1 - n1 * (n1 + 1) / 2.0
    rank_biserial = 2.0 * u1 / (n1 * n2) - 1.0  # positive = group A higher
    n = n1 + n2
    sigma2 = (n1 * n2 / 12.0) * ((n + 1) - tie_term / (n * (n - 1)))
    if sigma2 <= 0:
        return u1, rank_biserial, 1.0
    z = (u1 - n1 * n2 / 2.0) / math.sqrt(sigma2)
    p = math.erfc(abs(z) / math.sqrt(2))
    return u1, rank_biserial, min(1.0, p)


def benjamini_hochberg(pvals):
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    qvals, prev = {}, 1.0
    for rank in range(m, 0, -1):
        name, p = items[rank - 1]
        q = min(prev, p * m / rank)
        qvals[name] = q
        prev = q
    return qvals


def _ranks(values):
    order = sorted(range(len(values)), key=lambda i: values[i])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) \
                and values[order[j + 1]] == values[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks


def spearman(x, y):
    """Spearman rank correlation (tie-aware)."""
    if len(x) < 3:
        return None
    rx, ry = _ranks(x), _ranks(y)
    mx, my = statistics.fmean(rx), statistics.fmean(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx)
                    * sum((b - my) ** 2 for b in ry))
    return num / den if den > 0 else None


def bootstrap_ci_diff(x, y, n_boot=1000, seed=42):
    """Percentile bootstrap 95% CI for difference in means (x - y)."""
    rng = random.Random(seed)
    n1, n2 = len(x), len(y)
    diffs = []
    for _ in range(n_boot):
        mx = statistics.fmean(rng.choices(x, k=n1))
        my = statistics.fmean(rng.choices(y, k=n2))
        diffs.append(mx - my)
    diffs.sort()
    lo = diffs[int(0.025 * n_boot)]
    hi = diffs[min(n_boot - 1, int(0.975 * n_boot))]
    return lo, hi


def compare_groups(rows_a, rows_b):
    results = OrderedDict()
    keys = [k for k in rows_a[0] if k in rows_b[0]]
    pvals = {}
    for key in keys:
        x = [r[key] for r in rows_a if r.get(key) is not None]
        y = [r[key] for r in rows_b if r.get(key) is not None]
        if len(x) < 5 or len(y) < 5:
            continue
        u1, rb, p = mann_whitney_u(x, y)
        d = cohens_d(x, y)
        results[key] = {
            "n_a": len(x), "n_b": len(y),
            "mean_a": round(statistics.fmean(x), 4),
            "sd_a": round(statistics.stdev(x), 4) if len(x) > 1 else 0.0,
            "mean_b": round(statistics.fmean(y), 4),
            "sd_b": round(statistics.stdev(y), 4) if len(y) > 1 else 0.0,
            "cohens_d": round(d, 3),
            "hedges_g": round(hedges_g(d, len(x), len(y)), 3),
            "rank_biserial": round(rb, 3),
            "U": round(u1, 1),
            "p": p,
        }
        pvals[key] = p
    if pvals:
        for key, q in benjamini_hochberg(pvals).items():
            results[key]["q_fdr"] = q
    return results


# ---------------------------------------------------------------------------
# Corpus-level, data-driven analyses
# ---------------------------------------------------------------------------

def _ngram_counts(token_lists, n):
    counts = Counter()
    for toks in token_lists:
        if n == 1:
            counts.update(toks)
        else:
            counts.update(" ".join(g) for g in zip(*(toks[i:] for i in range(n))))
    return counts


def distinctive_terms(tokens_a, tokens_b, n=1, min_count=10, top=25,
                      alpha0=500.0):
    """Weighted log-odds with informative Dirichlet prior (Monroe, Colaresi
    & Quinn 2008, 'Fightin' Words'). Returns (top_a, top_b) lists of
    (term, z, rate_a_per10k, rate_b_per10k). Data-driven discovery of
    vocabulary that distinguishes the communities -- hypothesis-generating,
    complementary to the predefined lexicons."""
    ca, cb = _ngram_counts(tokens_a, n), _ngram_counts(tokens_b, n)
    na, nb = sum(ca.values()), sum(cb.values())
    if na == 0 or nb == 0:
        return [], []
    combined = ca + cb
    ntot = na + nb
    scored = []
    for term, ctot in combined.items():
        if ctot < min_count:
            continue
        a_w = alpha0 * ctot / ntot
        y1, y2 = ca.get(term, 0), cb.get(term, 0)
        l1 = math.log((y1 + a_w) / (na + alpha0 - y1 - a_w))
        l2 = math.log((y2 + a_w) / (nb + alpha0 - y2 - a_w))
        var = 1.0 / (y1 + a_w) + 1.0 / (y2 + a_w)
        z = (l1 - l2) / math.sqrt(var)
        scored.append((term, z, y1 * 10000.0 / na, y2 * 10000.0 / nb))
    scored.sort(key=lambda t: t[1])
    top_b = [(t, round(z, 2), round(r1, 2), round(r2, 2))
             for t, z, r1, r2 in scored[:top]]
    top_a = [(t, round(z, 2), round(r1, 2), round(r2, 2))
             for t, z, r1, r2 in reversed(scored[-top:])]
    return top_a, top_b


def circadian_profile(posts):
    """Hour-of-day (UTC) histogram and night-posting share (22:00-05:59).
    Night posting indexes sleep disturbance (De Choudhury et al. 2013).
    Caveat: UTC, not poster-local time -- valid for between-group
    comparison, not for absolute statements."""
    hours = []
    for p in posts:
        ts = p.get("created_utc")
        if ts:
            hours.append(datetime.fromtimestamp(ts, tz=timezone.utc).hour)
    if not hours:
        return None
    hist = [0] * 24
    for h in hours:
        hist[h] += 1
    night = sum(1 for h in hours if h in NIGHT_HOURS)
    return {"n": len(hours), "histogram": hist,
            "night_share": round(night / len(hours), 4)}


def two_proportion_z(p1, n1, p2, n2):
    if min(n1, n2) == 0:
        return 1.0
    p = (p1 * n1 + p2 * n2) / (n1 + n2)
    se = math.sqrt(p * (1 - p) * (1.0 / n1 + 1.0 / n2))
    if se == 0:
        return 1.0
    z = (p1 - p2) / se
    return math.erfc(abs(z) / math.sqrt(2))


def aggregate_by_author(posts, rows):
    """Mean feature vector per author (independence-respecting unit)."""
    by_author = {}
    for post, row in zip(posts, rows):
        a = post.get("author")
        if not a or a == "[deleted]":
            continue
        by_author.setdefault(a, []).append(row)
    out = []
    for a, arows in by_author.items():
        merged = OrderedDict()
        for key in arows[0]:
            vals = [r[key] for r in arows if r.get(key) is not None]
            merged[key] = statistics.fmean(vals) if vals else None
        out.append(merged)
    return out


def author_robustness(posts_a, rows_a, posts_b, rows_b, comparison,
                      max_features=15):
    """Re-test post-level significant features at the author level
    (mean per author) -- guards against a few prolific posters driving
    the group difference."""
    arows_a = aggregate_by_author(posts_a, rows_a)
    arows_b = aggregate_by_author(posts_b, rows_b)
    if len(arows_a) < 5 or len(arows_b) < 5:
        return None
    sig = [k for k, s in comparison.items() if s.get("q_fdr", 1) < 0.05]
    sig.sort(key=lambda k: -abs(comparison[k]["cohens_d"]))
    out = OrderedDict()
    for key in sig[:max_features]:
        x = [r[key] for r in arows_a if r.get(key) is not None]
        y = [r[key] for r in arows_b if r.get(key) is not None]
        if len(x) < 5 or len(y) < 5:
            continue
        _, rb, p = mann_whitney_u(x, y)
        out[key] = {"n_authors_a": len(x), "n_authors_b": len(y),
                    "cohens_d": round(cohens_d(x, y), 3),
                    "rank_biserial": round(rb, 3), "p": p}
    return out


def correlation_matrix(rows, markers):
    """Spearman correlations among key markers (convergent validity)."""
    avail = [m for m in markers if rows and rows[0].get(m) is not None]
    out = {}
    for i, m1 in enumerate(avail):
        for m2 in avail[i + 1:]:
            pairs = [(r[m1], r[m2]) for r in rows
                     if r.get(m1) is not None and r.get(m2) is not None]
            if len(pairs) < 10:
                continue
            rho = spearman([p[0] for p in pairs], [p[1] for p in pairs])
            if rho is not None:
                out[(m1, m2)] = round(rho, 3)
    return avail, out


# ---------------------------------------------------------------------------
# Reporting
# ---------------------------------------------------------------------------

INTERPRETATION_NOTES = [
    ("rate_absolutist",
     "Absolutist words. Al-Mosaiwi & Johnstone (2018): ~50% higher in "
     "anxiety/depression forums, ~80% higher in suicidal-ideation forums; "
     "more specific to affective disorder than negative-emotion words."),
    ("rate_pronoun_1st_singular / i_we_ratio / self_other_ratio / "
     "sentence_initial_i",
     "Self-focused attention ('I-talk'). Robust correlate of depression and "
     "negative emotionality (Rude et al. 2004; Edwards & Holtzman 2017; "
     "Tackman et al. 2019)."),
    ("distortions_total / distortion_*",
     "Cognitive-distortion schemata (Bathina et al. 2021, Nature Human "
     "Behaviour). Adapted subset of their published n-gram list, organised "
     "by the 12 CBT distortion types."),
    ("rate_dx_*",
     "Clinical symptom-domain lexicons mapped to DSM-5 criteria / RDoC "
     "constructs (see lexicons.py for the per-domain mapping). Domain "
     "profiles support discriminant questions, e.g. whether a community "
     "shows the criterion pattern its diagnosis predicts (emptiness + "
     "abandonment + identity disturbance for BPD) vs. a neighboring "
     "disorder's pattern. Seed lexicons -- validate before publication."),
    ("analytic_thinking",
     "Categorical-Dynamic Index rescaled 0-100 (Pennebaker et al. 2014). "
     "Low scores = narrative, experiential, here-and-now thinking; "
     "distressed writing is typically low-analytic."),
    ("mtld / mattr_50 / hdd_42 / word_entropy / compression_ratio / "
     "repeated_bigram_prop",
     "Lexical diversity and repetitiveness. Reduced diversity and higher "
     "repetitiveness appear in depression and formal-thought-disorder "
     "research (McCarthy & Jarvis 2010 for the measures)."),
    ("cohesion_adjacent_overlap / rate_connective_*",
     "Discourse cohesion (Coh-Metrix tradition). Atypical cohesion and "
     "reduced causal connectives appear in psychosis-spectrum language; "
     "high overlap can also reflect perseverative focus."),
    ("rate_focus_past / rate_focus_future",
     "Temporal orientation. Elevated past focus accompanies rumination; "
     "reduced future focus accompanies hopelessness (Eichstaedt et al. "
     "2018)."),
    ("rate_dx_suicidality / rate_dx_burdensomeness / rate_dx_thwarted_belonging",
     "Joiner's interpersonal theory components plus ideation language "
     "(O'Dea et al. 2015; Coppersmith et al. 2018). GROUP-level only; "
     "never an individual risk score."),
    ("rigidity_index / negativity_index",
     "Exploratory composites (this tool, not validated scales): "
     "absolutist+certainty-tentative; negative-positive emotion."),
    ("Distinctive vocabulary",
     "Weighted log-odds, informative Dirichlet prior (Monroe et al. 2008). "
     "Data-driven: surfaces discriminating vocabulary beyond the predefined "
     "lexicons; treat as hypothesis-generating, not confirmatory."),
    ("night_share",
     "Posting between 22:00-05:59 UTC. Night activity indexed sleep "
     "disturbance in De Choudhury et al. (2013). UTC caveat: valid "
     "between-group, not absolute."),
]


def stars(q):
    if q is None:
        return ""
    if q < 0.001:
        return "***"
    if q < 0.01:
        return "**"
    if q < 0.05:
        return "*"
    return ""


def fmt_p(p):
    return "<0.0001" if p < 0.0001 else "%.4f" % p


def _bar(d, scale=8, maxlen=24):
    n = min(maxlen, int(abs(d) * scale + 0.5))
    return ("+" if d >= 0 else "-") + "#" * n


def build_report(label_a, agg_a, n_a, label_b=None, agg_b=None, n_b=None,
                 comparison=None, params=None, extras=None):
    extras = extras or {}
    L = []
    title = "r/%s" % label_a + (" vs. r/%s" % label_b if label_b else "")
    L.append("# psychddit report -- %s\n" % title)
    L.append("Generated: %s  " % datetime.now(timezone.utc)
             .strftime("%Y-%m-%d %H:%M UTC"))
    if params:
        L.append("Parameters: `%s`  " % json.dumps(params))
    L.append("Documents analyzed: r/%s n=%d%s\n"
             % (label_a, n_a,
                (", r/%s n=%d" % (label_b, n_b)) if label_b else ""))

    L.append("## Methods\n")
    L.append(
        "Post title + body (comment body for comments) were concatenated; "
        "markdown, URLs, code blocks and quoted text were removed. Tokens "
        "are lowercase alphabetic strings (apostrophes preserved). All "
        "`rate_*` and `distortion_*` features are occurrences per 1,000 "
        "tokens. MTLD/HD-D/MATTR reported only for documents with >= %d "
        "tokens. Group tests: Mann-Whitney U (two-sided, tie-corrected), "
        "Cohen's d, Hedges' g, rank-biserial r (= Cliff's delta), "
        "Benjamini-Hochberg FDR across all features. Lexicon provenance "
        "and citations: lexicons.py.\n" % MTLD_MIN_TOKENS)

    # ---- clinical domain profile ----
    if comparison:
        dom = [(k, s) for k, s in comparison.items()
               if k.startswith("rate_dx_")]
        dom.sort(key=lambda kv: -kv[1]["cohens_d"])
        L.append("## Clinical symptom-domain profile (r/%s relative to "
                 "r/%s)\n" % (label_a, label_b))
        L.append("DSM-5/RDoC-mapped domain lexicons; bar = Cohen's d "
                 "(# = 0.125 d). `*` q<.05, `**` q<.01, `***` q<.001.\n")
        L.append("| Domain | r/%s | r/%s | d | q | | effect |"
                 % (label_a, label_b))
        L.append("|---|---|---|---|---|---|---|")
        for key, s in dom:
            L.append("| %s | %.2f | %.2f | %+.2f | %s | %s | `%s` |"
                     % (key.replace("rate_dx_", ""), s["mean_a"], s["mean_b"],
                        s["cohens_d"], fmt_p(s.get("q_fdr", 1.0)),
                        stars(s.get("q_fdr")), _bar(s["cohens_d"])))
        L.append("")

    # ---- key markers with bootstrap CIs ----
    boot = extras.get("bootstrap")
    if comparison and boot:
        L.append("## Key markers -- effect sizes with bootstrap 95% CIs\n")
        L.append("| Marker | r/%s mean | r/%s mean | diff [95%% CI] | g | q |"
                 % (label_a, label_b))
        L.append("|---|---|---|---|---|---|")
        for key, (lo, hi) in boot.items():
            s = comparison.get(key)
            if not s:
                continue
            L.append("| %s | %.3f | %.3f | %+.3f [%+.3f, %+.3f] | %+.3f | %s%s |"
                     % (key, s["mean_a"], s["mean_b"],
                        s["mean_a"] - s["mean_b"], lo, hi, s["hedges_g"],
                        fmt_p(s.get("q_fdr", 1.0)), stars(s.get("q_fdr"))))
        L.append("")

    # ---- full comparison table ----
    if comparison:
        L.append("## Full comparison (per-document distributions)\n")
        L.append("Positive d = higher in r/%s. Sorted by |d|.\n" % label_a)
        L.append("| Feature | r/%s mean (SD) | r/%s mean (SD) | d | g | "
                 "r_rb | p | q | |" % (label_a, label_b))
        L.append("|---|---|---|---|---|---|---|---|---|")
        ordered = sorted(comparison.items(),
                         key=lambda kv: -abs(kv[1]["cohens_d"]))
        for key, s in ordered:
            L.append("| %s | %.3f (%.3f) | %.3f (%.3f) | %+.3f | %+.3f | "
                     "%+.3f | %s | %s | %s |"
                     % (key, s["mean_a"], s["sd_a"], s["mean_b"], s["sd_b"],
                        s["cohens_d"], s["hedges_g"], s["rank_biserial"],
                        fmt_p(s["p"]), fmt_p(s.get("q_fdr", 1.0)),
                        stars(s.get("q_fdr"))))
        L.append("")

    # ---- distinctive vocabulary ----
    dv = extras.get("distinctive")
    if dv:
        L.append("## Distinctive vocabulary (data-driven; Monroe et al. "
                 "2008 weighted log-odds)\n")
        L.append("Rates are per 10,000 tokens. Hypothesis-generating: "
                 "candidate markers not covered by the predefined "
                 "lexicons.\n")
        for gram_label, (top_a, top_b) in dv.items():
            for direction, terms in (("over-represented in r/%s" % label_a,
                                      top_a),
                                     ("over-represented in r/%s" % label_b,
                                      top_b)):
                if not terms:
                    continue
                L.append("### %s -- %s\n" % (gram_label, direction))
                L.append("| term | z | r/%s /10k | r/%s /10k |"
                         % (label_a, label_b))
                L.append("|---|---|---|---|")
                for term, z, r1, r2 in terms:
                    L.append("| %s | %+.2f | %.2f | %.2f |"
                             % (term, z, r1, r2))
                L.append("")

    # ---- circadian ----
    circ_a, circ_b = extras.get("circadian_a"), extras.get("circadian_b")
    if circ_a:
        L.append("## Circadian posting profile (UTC)\n")
        L.append("Night = 22:00-05:59 UTC. Between-group comparison only "
                 "(poster timezones unknown).\n")
        line = "- r/%s night-posting share: **%.1f%%** (n=%d)" \
            % (label_a, 100 * circ_a["night_share"], circ_a["n"])
        L.append(line)
        if circ_b:
            p = two_proportion_z(circ_a["night_share"], circ_a["n"],
                                 circ_b["night_share"], circ_b["n"])
            L.append("- r/%s night-posting share: **%.1f%%** (n=%d)"
                     % (label_b, 100 * circ_b["night_share"], circ_b["n"]))
            L.append("- Two-proportion test: p = %s" % fmt_p(p))
        L.append("")

    # ---- author-level robustness ----
    rob = extras.get("robustness")
    if rob:
        L.append("## Author-level robustness check\n")
        L.append("Post-level significant features re-tested with the "
                 "*author* (mean of their documents) as the unit of "
                 "analysis. Effects that survive here are not driven by a "
                 "few prolific posters.\n")
        L.append("| Feature | d (author level) | r_rb | p | n authors |")
        L.append("|---|---|---|---|---|")
        for key, s in rob.items():
            L.append("| %s | %+.3f | %+.3f | %s | %d vs %d |"
                     % (key, s["cohens_d"], s["rank_biserial"],
                        fmt_p(s["p"]), s["n_authors_a"], s["n_authors_b"]))
        L.append("")

    # ---- correlations ----
    corr = extras.get("correlations")
    if corr:
        markers, mat = corr
        if mat:
            L.append("## Inter-marker Spearman correlations (r/%s)\n"
                     % label_a)
            L.append("Convergent/discriminant validity of the markers "
                     "within the target community.\n")
            L.append("| pair | rho |")
            L.append("|---|---|")
            for (m1, m2), rho in sorted(mat.items(),
                                        key=lambda kv: -abs(kv[1])):
                L.append("| %s ~ %s | %+.3f |" % (m1, m2, rho))
            L.append("")

    # ---- descriptives ----
    for label, agg in ((label_a, agg_a), (label_b, agg_b)):
        if agg is None:
            continue
        L.append("## Descriptives -- r/%s\n" % label)
        L.append("| Feature | mean | SD | median | n |")
        L.append("|---|---|---|---|---|")
        for key, s in agg.items():
            if s.get("n", 0) == 0:
                continue
            L.append("| %s | %.3f | %.3f | %.3f | %d |"
                     % (key, s["mean"], s["sd"], s["median"], s["n"]))
        L.append("")

    L.append("## Interpretation notes (group-level, descriptive)\n")
    for key, note in INTERPRETATION_NOTES:
        L.append("- **%s** -- %s" % (key, note))
    L.append("")

    L.append("## Limitations & ethics\n")
    L.append(
        "- Findings describe *language in a community*, not the mental "
        "state of any individual; subreddit membership is not a diagnosis.\n"
        "- Posts are a convenience sample shaped by self-selection, "
        "moderation, and platform norms; interpret against the matched "
        "control, not in absolute terms.\n"
        "- Clinical-domain lexicons are content-valid seed lists, not "
        "validated instruments; inspect matched contexts (distinctive-"
        "vocabulary tables help) and refine via --custom-lexicons before "
        "publication. Affect categories approximate but are not LIWC2015.\n"
        "- Default unit of analysis is the document; see the author-level "
        "robustness section (or rerun with --unit author) for the "
        "independence-respecting analysis. For publication, fit multilevel "
        "models on the per-document CSV (author and document identifiers "
        "included).\n"
        "- The distinctive-vocabulary analysis is exploratory; confirm any "
        "candidate marker on a held-out sample before claiming it.\n"
        "- Use requires compliance with Reddit's Terms of Service and, for "
        "human-subjects research, IRB/ethics-board approval.\n")
    return "\n".join(L)


# ---------------------------------------------------------------------------
# I/O
# ---------------------------------------------------------------------------

def write_jsonl(path, records):
    with open(path, "w", encoding="utf-8") as fh:
        for rec in records:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")


def read_jsonl(path):
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def write_features_csv(path, posts, rows):
    meta_cols = ["doc_id", "kind", "author", "created_utc"]
    fieldnames = meta_cols + list(rows[0].keys())
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for post, row in zip(posts, rows):
            rec = {"doc_id": post["id"], "kind": post.get("kind", "post"),
                   "author": post.get("author"),
                   "created_utc": post.get("created_utc")}
            rec.update(row)
            writer.writerow(rec)


# ---------------------------------------------------------------------------
# Pipeline
# ---------------------------------------------------------------------------

def analyze_corpus(posts, analyzer, min_words):
    kept, rows, skipped = [], [], 0
    for post in posts:
        feats = analyzer.analyze(post_text(post))
        if feats is None or feats["word_count"] < min_words:
            skipped += 1
            continue
        kept.append(post)
        rows.append(feats)
    return kept, rows, skipped


def corpus_tokens(posts):
    return [tokenize(clean_text(post_text(p))) for p in posts]


def build_analyzer(args):
    cats, doms, dist = dict(CATEGORIES), dict(CLINICAL_DOMAINS), \
        dict(COGNITIVE_DISTORTIONS)
    if args.custom_lexicons:
        custom = load_custom_lexicons(args.custom_lexicons)
        for k, v in custom.items():
            if k.startswith("distortion_"):
                dist[k[len("distortion_"):]] = v
            elif k.startswith("dx_"):
                doms[k[len("dx_"):]] = v
            else:
                cats[k] = v
        print("Loaded %d custom lexicon file(s) from %s"
              % (len(custom), args.custom_lexicons))
    return Analyzer(cats, doms, dist)


def run(args):
    analyzer = build_analyzer(args)
    if _VADER is None:
        print("Note: vaderSentiment not installed -- skipping VADER scores "
              "(pip install vaderSentiment).")
    sorts = [s.strip() for s in args.sort.split(",") if s.strip()]
    for s in sorts:
        if s not in ("new", "hot", "top"):
            raise SystemExit("ERROR: invalid --sort value: %s" % s)

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    name = args.subreddit + ("_vs_" + args.compare if args.compare else "")
    outdir = args.out or os.path.join("results", "%s_%s" % (name, ts))
    os.makedirs(outdir, exist_ok=True)

    # --- corpora ---
    if args.input_jsonl:
        posts_a = read_jsonl(args.input_jsonl)
        print("Loaded %d documents from %s" % (len(posts_a), args.input_jsonl))
    else:
        posts_a = fetch_corpus(args.subreddit, args.limit, sorts, args.time,
                               args.keep_authors, args.comments)
    write_jsonl(os.path.join(outdir, "%s_posts.jsonl" % args.subreddit),
                posts_a)
    kept_a, rows_a, skip_a = analyze_corpus(posts_a, analyzer, args.min_words)
    if not rows_a:
        raise SystemExit("ERROR: no analyzable documents for r/%s."
                         % args.subreddit)
    print("r/%s: %d documents analyzed (%d skipped: empty/short)"
          % (args.subreddit, len(rows_a), skip_a))
    write_features_csv(os.path.join(outdir, "%s_features.csv"
                                    % args.subreddit), kept_a, rows_a)
    agg_a = aggregate(rows_a)

    kept_b = rows_b = agg_b = comparison = None
    extras = {}
    if args.compare:
        posts_b = fetch_corpus(args.compare, args.limit, sorts, args.time,
                               args.keep_authors, args.comments)
        write_jsonl(os.path.join(outdir, "%s_posts.jsonl" % args.compare),
                    posts_b)
        kept_b, rows_b, skip_b = analyze_corpus(posts_b, analyzer,
                                                args.min_words)
        if not rows_b:
            raise SystemExit("ERROR: no analyzable documents for r/%s."
                             % args.compare)
        print("r/%s: %d documents analyzed (%d skipped)"
              % (args.compare, len(rows_b), skip_b))
        write_features_csv(os.path.join(outdir, "%s_features.csv"
                                        % args.compare), kept_b, rows_b)
        agg_b = aggregate(rows_b)

        stat_rows_a, stat_rows_b = rows_a, rows_b
        if args.unit == "author":
            stat_rows_a = aggregate_by_author(kept_a, rows_a)
            stat_rows_b = aggregate_by_author(kept_b, rows_b)
            print("Unit of analysis: author (n=%d vs n=%d)"
                  % (len(stat_rows_a), len(stat_rows_b)))
        comparison = compare_groups(stat_rows_a, stat_rows_b)

        # data-driven vocabulary
        print("Computing distinctive vocabulary (log-odds)...")
        toks_a, toks_b = corpus_tokens(kept_a), corpus_tokens(kept_b)
        extras["distinctive"] = OrderedDict()
        extras["distinctive"]["Unigrams"] = distinctive_terms(
            toks_a, toks_b, 1, top=args.top_terms)
        extras["distinctive"]["Bigrams"] = distinctive_terms(
            toks_a, toks_b, 2, min_count=8, top=args.top_terms)

        # bootstrap CIs for key markers
        if args.boot > 0:
            print("Bootstrapping key-marker CIs (%d resamples)..."
                  % args.boot)
            boot = OrderedDict()
            for key in KEY_MARKERS:
                x = [r[key] for r in stat_rows_a if r.get(key) is not None]
                y = [r[key] for r in stat_rows_b if r.get(key) is not None]
                if len(x) >= 10 and len(y) >= 10:
                    boot[key] = bootstrap_ci_diff(x, y, args.boot)
            extras["bootstrap"] = boot

        # author-level robustness (only meaningful at post level)
        if args.unit == "post":
            extras["robustness"] = author_robustness(
                kept_a, rows_a, kept_b, rows_b, comparison)

        extras["circadian_b"] = circadian_profile(kept_b)

    extras["circadian_a"] = circadian_profile(kept_a)
    extras["correlations"] = correlation_matrix(rows_a, CORR_MARKERS)

    params = {"limit": args.limit, "sort": args.sort, "time": args.time,
              "comments": args.comments, "min_words": args.min_words,
              "unit": args.unit, "boot": args.boot,
              "vader": _VADER is not None,
              "custom_lexicons": args.custom_lexicons}
    summary = {"subreddit": args.subreddit, "n_docs": len(rows_a),
               "params": params, "aggregates": agg_a,
               "circadian": extras.get("circadian_a")}
    if args.compare:
        summary.update({
            "compare_subreddit": args.compare,
            "compare_n_docs": len(rows_b),
            "compare_aggregates": agg_b,
            "comparison": comparison,
            "bootstrap_ci95": {k: list(v) for k, v
                               in extras.get("bootstrap", {}).items()},
            "author_robustness": extras.get("robustness"),
            "distinctive_vocabulary": {
                g: {"top_a": a, "top_b": b}
                for g, (a, b) in extras["distinctive"].items()},
            "circadian_compare": extras.get("circadian_b"),
        })
    markers, mat = extras["correlations"]
    summary["spearman_correlations"] = {
        "%s ~ %s" % pair: rho for pair, rho in mat.items()}
    with open(os.path.join(outdir, "summary.json"), "w",
              encoding="utf-8") as fh:
        json.dump(summary, fh, indent=2, ensure_ascii=False)

    report = build_report(args.subreddit, agg_a, len(rows_a), args.compare,
                          agg_b, len(rows_b) if rows_b else None,
                          comparison, params, extras)
    with open(os.path.join(outdir, "report.md"), "w", encoding="utf-8") as fh:
        fh.write(report)

    print("\nDone. Outputs in %s/" % outdir)
    print("  report.md        full report (domain profile, effect sizes, "
          "distinctive vocabulary, robustness)")
    print("  summary.json     machine-readable statistics")
    print("  *_features.csv   per-document feature matrix (~%d features, "
          "with author/doc ids for multilevel models)" % len(rows_a[0]))
    print("  *_posts.jsonl    raw corpus archive (authors hashed%s)"
          % ("" if not args.keep_authors else ": DISABLED"))

    print("\nKey markers, r/%s (mean):" % args.subreddit)
    for key in KEY_MARKERS:
        s = agg_a.get(key)
        if s and s.get("n"):
            line = "  %-28s %9.2f" % (key, s["mean"])
            if comparison and key in comparison:
                c = comparison[key]
                line += "   vs r/%s %.2f  (d=%+.2f%s)" % (
                    args.compare, c["mean_b"], c["cohens_d"],
                    stars(c.get("q_fdr")))
            print(line)


def main():
    ap = argparse.ArgumentParser(
        prog="psychddit",
        description="Psycholinguistic analysis of subreddit language "
                    "(research tool; group-level, non-diagnostic).")
    ap.add_argument("subreddit", help="subreddit name (without r/)")
    ap.add_argument("--limit", type=int, default=300,
                    help="max posts per listing per subreddit (default 300)")
    ap.add_argument("--sort", default="new",
                    help="comma-separated listings to scrape and merge: "
                         "new,hot,top (default new)")
    ap.add_argument("--time", default="all",
                    choices=["hour", "day", "week", "month", "year", "all"],
                    help="timeframe for top listing (default all)")
    ap.add_argument("--comments", type=int, default=0, metavar="N",
                    help="additionally fetch up to N recent comments per "
                         "subreddit (default 0)")
    ap.add_argument("--compare", metavar="SUBREDDIT",
                    help="control/comparison subreddit (enables all "
                         "inferential analyses)")
    ap.add_argument("--unit", choices=["post", "author"], default="post",
                    help="unit of analysis for group tests (default post; "
                         "'author' averages each author's documents first)")
    ap.add_argument("--boot", type=int, default=1000,
                    help="bootstrap resamples for key-marker CIs "
                         "(default 1000; 0 disables)")
    ap.add_argument("--top-terms", type=int, default=25,
                    help="distinctive terms to report per direction "
                         "(default 25)")
    ap.add_argument("--min-words", type=int, default=10,
                    help="skip documents shorter than this many tokens "
                         "(default 10)")
    ap.add_argument("--out", help="output directory "
                                  "(default results/<name>_<ts>)")
    ap.add_argument("--input-jsonl", metavar="PATH",
                    help="re-analyze a previously saved *_posts.jsonl "
                         "instead of scraping (reproducibility)")
    ap.add_argument("--custom-lexicons", metavar="DIR",
                    help="directory of <category>.txt files to add/override "
                         "lexicons; prefix 'dx_' targets clinical domains, "
                         "'distortion_' targets distortion types")
    ap.add_argument("--keep-authors", action="store_true",
                    help="store real usernames instead of SHA-256 hashes")
    run(ap.parse_args())


if __name__ == "__main__":
    main()
