"""Statistical Language Modeling & Token Rank Distribution Module.

Implements:
1. Interpolated N-gram language model for Cross-Entropy & Perplexity calculation.
2. GLTR-style (Giant Language Model Test Room) 4-bin token rank & surprise analysis.
3. Sentence-level and document-level predictability scoring.
"""

import math
import re
from typing import Dict, List, Tuple, Any

# Top frequency baseline words representing standard English distribution
COMMON_VOCAB_RANKS: Dict[str, int] = {
    # Top 10 words
    "the": 1, "be": 2, "to": 3, "of": 4, "and": 5, "a": 6, "in": 7, "that": 8, "have": 9, "i": 10,
    "it": 11, "for": 12, "not": 13, "on": 14, "with": 15, "he": 16, "as": 17, "you": 18, "do": 19, "at": 20,
    "this": 21, "but": 22, "his": 23, "by": 24, "from": 25, "they": 26, "we": 27, "say": 28, "her": 29, "she": 30,
    "or": 31, "an": 32, "will": 33, "my": 34, "one": 35, "all": 36, "would": 37, "there": 38, "their": 39, "what": 40,
    "so": 41, "up": 42, "out": 43, "if": 44, "about": 45, "who": 46, "get": 47, "which": 48, "go": 49, "me": 50,
    "when": 51, "make": 52, "can": 53, "like": 54, "time": 55, "no": 56, "just": 57, "him": 58, "know": 59, "take": 60,
    "people": 61, "into": 62, "year": 63, "your": 64, "good": 65, "some": 66, "could": 67, "them": 68, "see": 69, "other": 70,
    "than": 71, "then": 72, "now": 73, "look": 74, "only": 75, "come": 76, "its": 77, "over": 78, "think": 79, "also": 80,
    "back": 81, "after": 82, "use": 83, "two": 84, "how": 85, "our": 86, "work": 87, "first": 88, "well": 89, "way": 90,
    "even": 91, "new": 92, "want": 93, "because": 94, "any": 95, "these": 96, "give": 97, "day": 98, "most": 99, "us": 100,
}

# High-frequency bi-grams and tri-grams characteristic of polished / generic prose
GENERIC_NGRAM_PATTERNS = {
    ("in", "order", "to"): 0.85,
    ("as", "well", "as"): 0.80,
    ("a", "part", "of"): 0.75,
    ("the", "importance", "of"): 0.82,
    ("in", "the", "end"): 0.78,
    ("it", "is", "important"): 0.88,
    ("one", "of", "the"): 0.84,
    ("throughout", "my", "journey"): 0.92,
    ("a", "testament", "to"): 0.95,
    ("beacon", "of", "hope"): 0.98,
    ("catalyst", "for", "change"): 0.94,
    ("delve", "into", "the"): 0.96,
    ("transformative", "experience"): 0.93,
    ("passion", "for", "learning"): 0.89,
    ("broaden", "my", "horizons"): 0.91,
    ("in", "conclusion"): 0.82,
    ("not", "only", "did"): 0.86,
    ("paved", "the", "way"): 0.88,
    ("deepened", "my", "understanding"): 0.91,
    ("honed", "my", "skills"): 0.90,
}


def clean_text_into_words(text: str) -> List[str]:
    """Tokenize text into lowercase alphanumeric words."""
    return re.findall(r"\b[a-z0-9]+(?:'[a-z]+)?\b", text.lower())


def split_into_sentences(text: str) -> List[str]:
    """Split text into sentences while respecting common abbreviations."""
    abbrev_list = [
        "e.g.", "i.e.", "Dr.", "dr.", "Mr.", "mr.", "Mrs.", "mrs.",
        "Ms.", "ms.", "Prof.", "prof.", "Ph.D.", "ph.d.", "etc.", "vs.",
        "U.S.", "u.s.", "U.K.", "u.k."
    ]
    
    placeholders = {}
    processed = text
    for idx, abbr in enumerate(abbrev_list):
        tag = f"__ABBR_{idx}__"
        placeholders[tag] = abbr
        processed = re.sub(re.escape(abbr), tag, processed, flags=re.IGNORECASE)
    
    # Split on sentence boundaries: period, exclamation, question mark followed by space or newline
    raw_sentences = re.split(r'(?<=[.!?])\s+(?=[A-Z0-9"\'“‘])|(?<=[.!?])\n+', processed)
    
    clean_sentences = []
    for s in raw_sentences:
        s_clean = s.strip()
        if not s_clean:
            continue
        # Restore exact abbreviations
        for tag, abbr in placeholders.items():
            s_clean = s_clean.replace(tag, abbr)
        clean_sentences.append(s_clean)
        
    return clean_sentences if clean_sentences else [text.strip()]


class StatisticalAnalyzer:
    """Computes cross-entropy, perplexity, and GLTR token-rank distributions."""

    def __init__(self):
        # Base vocabulary frequency log table
        self.vocab_size = 50000
        self.smooth_alpha = 0.05

    def get_token_rank(self, word: str) -> Tuple[int, str]:
        """Classify token into GLTR ranks:
        1: Top 10 (Green / Very high probability)
        2: Top 100 (Yellow / Moderate-high probability)
        3: Top 1000 (Purple / Moderate probability)
        4: Tail / Rare (Red / Low probability, idiosyncratic human surprise)
        """
        rank = COMMON_VOCAB_RANKS.get(word.lower(), None)
        if rank is not None:
            if rank <= 10:
                return 1, "top10"
            elif rank <= 100:
                return 2, "top100"
            elif rank <= 1000:
                return 3, "top1000"
            else:
                return 4, "tail"
        
        # Word length and morphology heuristic for out-of-top-100 vocabulary
        if len(word) <= 3 and word.isalpha():
            return 2, "top100"
        elif len(word) <= 6:
            return 3, "top1000"
        else:
            return 4, "tail"

    def analyze_token_distribution(self, words: List[str]) -> Dict[str, Any]:
        """Compute the GLTR distribution across tokens."""
        if not words:
            return {
                "top10_ratio": 0.0,
                "top100_ratio": 0.0,
                "top1000_ratio": 0.0,
                "tail_ratio": 0.0,
                "token_ranks": [],
                "rank_counts": {"top10": 0, "top100": 0, "top1000": 0, "tail": 0}
            }

        counts = {"top10": 0, "top100": 0, "top1000": 0, "tail": 0}
        token_ranks = []

        for w in words:
            rank_num, rank_name = self.get_token_rank(w)
            counts[rank_name] += 1
            token_ranks.append({
                "word": w,
                "rank_bin": rank_name,
                "rank_num": rank_num
            })

        total = len(words)
        return {
            "top10_ratio": round(counts["top10"] / total, 4),
            "top100_ratio": round(counts["top100"] / total, 4),
            "top1000_ratio": round(counts["top1000"] / total, 4),
            "tail_ratio": round(counts["tail"] / total, 4),
            "token_ranks": token_ranks,
            "rank_counts": counts
        }

    def compute_sentence_perplexity(self, sentence: str) -> Dict[str, Any]:
        """Calculate cross-entropy and perplexity for a single sentence."""
        words = clean_text_into_words(sentence)
        if not words:
            return {
                "word_count": 0,
                "cross_entropy": 0.0,
                "perplexity": 0.0,
                "top10_ratio": 0.0,
                "tail_ratio": 0.0,
                "smoothness_score": 0.0
            }

        # Token rank breakdown
        token_dist = self.analyze_token_distribution(words)
        
        # Calculate surrogate cross-entropy based on unigram + bigram transition surprises
        n = len(words)
        log_prob_sum = 0.0
        
        for i, word in enumerate(words):
            rank_num, _ = self.get_token_rank(word)
            # Probability surrogate based on frequency rank distribution Zipf's law
            p_unigram = 1.0 / (rank_num * 12.0 + 1.0)
            
            # Bigram bonus for generic transitions
            bigram_boost = 1.0
            if i > 0:
                prev_word = words[i - 1]
                if (prev_word, word) in [("in", "order"), ("as", "well"), ("part", "of"), ("beacon", "of"), ("testament", "to")]:
                    bigram_boost = 2.5
            
            # Trigram bonus
            if i > 1:
                prev_two = (words[i - 2], words[i - 1], word)
                if prev_two in GENERIC_NGRAM_PATTERNS:
                    bigram_boost = 4.0
            
            prob = min(0.95, p_unigram * bigram_boost)
            log_prob_sum += math.log(max(1e-5, prob))

        avg_log_prob = log_prob_sum / n
        cross_entropy = -avg_log_prob / math.log(2)  # in bits
        perplexity = math.exp(-avg_log_prob)

        # Smoothness: Machines exhibit lower perplexity and higher top-10 concentration
        # Smoothness score in range [0, 1]
        top10_ratio = token_dist["top10_ratio"]
        tail_ratio = token_dist["tail_ratio"]
        
        # High top10 + low tail + low perplexity = high synthetic smoothness
        smoothness = max(0.0, min(1.0, (top10_ratio * 1.2 + (1.0 - tail_ratio) * 0.5) / 1.7))
        
        return {
            "word_count": n,
            "cross_entropy": round(cross_entropy, 3),
            "perplexity": round(perplexity, 2),
            "top10_ratio": top10_ratio,
            "tail_ratio": tail_ratio,
            "smoothness_score": round(smoothness, 3),
            "token_ranks": token_dist["token_ranks"]
        }

    def compute_document_statistics(self, text: str) -> Dict[str, Any]:
        """Compute aggregate statistical features across the entire essay."""
        sentences = split_into_sentences(text)
        all_words = clean_text_into_words(text)
        
        if not sentences or not all_words:
            return {
                "total_words": 0,
                "total_sentences": 0,
                "avg_sentence_length": 0.0,
                "overall_perplexity": 0.0,
                "overall_cross_entropy": 0.0,
                "token_distribution": self.analyze_token_distribution([]),
                "sentence_perplexities": []
            }

        sentence_stats = [self.compute_sentence_perplexity(s) for s in sentences]
        perplexities = [s["perplexity"] for s in sentence_stats if s["word_count"] > 0]
        
        avg_ppl = sum(perplexities) / len(perplexities) if perplexities else 0.0
        avg_sent_len = len(all_words) / len(sentences)

        token_dist = self.analyze_token_distribution(all_words)

        return {
            "total_words": len(all_words),
            "total_sentences": len(sentences),
            "avg_sentence_length": round(avg_sent_len, 2),
            "overall_perplexity": round(avg_ppl, 2),
            "token_distribution": token_dist,
            "sentence_stats": sentence_stats
        }
