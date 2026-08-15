"""Stylometric and Syntactic Diversity Analysis Module.

Implements:
1. MTLD (Measure of Textual Lexical Diversity) and Yule's Characteristic K.
2. Syntactic construction repetition and sentence opening diversity.
3. Personal specificity vs generic abstraction ratio.
"""

import math
import re
from typing import Dict, List, Set, Any
from .statistical import split_into_sentences, clean_text_into_words

# Abstract buzzwords heavily favored by LLMs when generating admissions essays
ABSTRACT_AI_WORDS: Set[str] = {
    "journey", "tapestry", "catalyst", "beacon", "testament", "transformative",
    "delve", "multifaceted", "interconnected", "realm", "profound", "pivotal",
    "foster", "holistic", "endeavor", "culmination", "unwavering", "resilience",
    "invaluable", "enrich", "intricacies", "dynamic", "cornerstone", "empower",
    "paradigm", "broaden", "horizons", "epitome", "honed", "unyielding",
    "myriad", "crucible", "symbiotic", "nuanced", "imperative", "embarked"
}

# Concrete sensory and idiosyncratic vocabulary typical of authentic personal narratives
CONCRETE_ANCHOR_PATTERNS = [
    r"\b\d+(?::\d+)?\s*(?:am|pm|o'clock|hours|minutes|seconds|years|miles|dollars|cents)\b",  # Specific times/units
    r"\b(?:january|february|march|april|may|june|july|august|september|october|november|december)\b",
    r"\b(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)\b",
    r"\b(?:mother|father|sister|brother|uncle|aunt|cousin|grandmother|grandfather|grandma|grandpa|coach|mentor|mrs\.|mr\.)\b",
    r"\b(?:garage|kitchen|basement|sidewalk|hospital|hallway|subway|bus|workbench|bedroom|cafeteria|attic)\b",
    r"\b(?:smell|smelled|scent|burnt|cold|hot|grease|solder|sweat|grit|clang|screech|chilly|rust|wooden|canvas)\b",
]


class StylometricAnalyzer:
    """Computes lexical diversity, syntactic uniformity, and narrative specificity."""

    def __init__(self):
        pass

    def compute_mtld(self, words: List[str], ttr_threshold: float = 0.72) -> float:
        """Compute Measure of Textual Lexical Diversity (MTLD).
        
        MTLD evaluates how many words are required for the Type-Token Ratio (TTR)
        to drop below a threshold, iterating forward and backward.
        Higher MTLD indicates richer, more varied vocabulary.
        """
        if len(words) < 10:
            return float(len(set(words)))

        def _mtld_unidirectional(word_list: List[str]) -> float:
            factors = 0
            types: Set[str] = set()
            tokens = 0
            
            for w in word_list:
                types.add(w)
                tokens += 1
                ttr = len(types) / tokens
                if ttr <= ttr_threshold:
                    factors += 1
                    types = set()
                    tokens = 0
            
            if tokens > 0:
                ttr = len(types) / tokens
                excess = (1.0 - ttr) / (1.0 - ttr_threshold) if ttr_threshold != 1.0 else 0
                factors += excess
            
            return len(word_list) / factors if factors > 0 else float(len(word_list))

        forward_mtld = _mtld_unidirectional(words)
        backward_mtld = _mtld_unidirectional(words[::-1])
        return round((forward_mtld + backward_mtld) / 2.0, 2)

    def compute_yules_k(self, words: List[str]) -> float:
        """Calculate Yule's Characteristic K for vocabulary richness."""
        if not words:
            return 0.0
        
        n = len(words)
        freq_map: Dict[str, int] = {}
        for w in words:
            freq_map[w] = freq_map.get(w, 0) + 1

        freq_of_freq: Dict[int, int] = {}
        for count in freq_map.values():
            freq_of_freq[count] = freq_of_freq.get(count, 0) + 1

        sum_m2_fm = sum((m ** 2) * fm for m, fm in freq_of_freq.items())
        k = 10000.0 * (sum_m2_fm - n) / (n ** 2) if n > 0 else 0.0
        return round(max(0.0, k), 2)

    def analyze_sentence_openers(self, sentences: List[str]) -> Dict[str, Any]:
        """Analyze the diversity of sentence openings.
        
        LLMs exhibit heavy repetition in first 1-2 words of sentences
        (e.g., repeating 'I realized', 'This experience', 'Through this', 'Furthermore').
        """
        if not sentences:
            return {"opener_diversity": 1.0, "repeated_openers": []}

        openers = []
        for s in sentences:
            words = clean_text_into_words(s)
            if words:
                opener = " ".join(words[:2]) if len(words) >= 2 else words[0]
                openers.append(opener)

        total_openers = len(openers)
        unique_openers = len(set(openers))
        diversity = unique_openers / total_openers if total_openers > 0 else 1.0

        # Find any opener repeated >= 3 times
        counts: Dict[str, int] = {}
        for op in openers:
            counts[op] = counts.get(op, 0) + 1
        
        repeated = [{"opener": op, "count": cnt} for op, cnt in counts.items() if cnt >= 3]

        return {
            "opener_diversity": round(diversity, 3),
            "repeated_openers": repeated,
            "is_repetitive": diversity < 0.70
        }

    def compute_specificity_index(self, text: str) -> Dict[str, Any]:
        """Measure concrete narrative grounding vs abstract generic phrasing."""
        lower_text = text.lower()
        words = clean_text_into_words(text)
        total_words = max(1, len(words))

        # Count abstract LLM markers
        abstract_count = sum(1 for w in words if w in ABSTRACT_AI_WORDS)
        abstract_density = abstract_count / total_words

        # Count concrete anchors
        concrete_matches = 0
        matched_anchors = []
        for pattern in CONCRETE_ANCHOR_PATTERNS:
            found = re.findall(pattern, lower_text, flags=re.IGNORECASE)
            if found:
                concrete_matches += len(found)
                matched_anchors.extend(found[:3])

        concrete_density = concrete_matches / total_words

        # Specificity score: high = grounded human personal essay; low = generic machine essay
        # Base human ratio has concrete anchors > 0.015 and abstract density < 0.02
        raw_specificity = (concrete_density * 40.0) - (abstract_density * 30.0) + 0.5
        specificity_score = max(0.05, min(0.95, raw_specificity))

        return {
            "abstract_word_count": abstract_count,
            "abstract_density": round(abstract_density, 4),
            "concrete_anchor_count": concrete_matches,
            "concrete_density": round(concrete_density, 4),
            "specificity_score": round(specificity_score, 3),
            "matched_abstract_words": list({w for w in words if w in ABSTRACT_AI_WORDS})[:8]
        }

    def analyze(self, text: str) -> Dict[str, Any]:
        """Perform full stylometric and syntactic analysis."""
        words = clean_text_into_words(text)
        sentences = split_into_sentences(text)

        mtld = self.compute_mtld(words)
        yule_k = self.compute_yules_k(words)
        opener_stats = self.analyze_sentence_openers(sentences)
        spec_stats = self.compute_specificity_index(text)

        # Calculate stylometric naturalness score (1.0 = highly human, 0.0 = highly synthetic)
        # LLMs often have MTLD in 60-90 range, but very low opener diversity and low concrete specificity
        mtld_norm = min(1.0, max(0.0, (mtld - 30.0) / 70.0))
        opener_norm = opener_stats["opener_diversity"]
        spec_norm = spec_stats["specificity_score"]

        naturalness = (mtld_norm * 0.25) + (opener_norm * 0.35) + (spec_norm * 0.40)

        return {
            "mtld": mtld,
            "yules_k": yule_k,
            "opener_diversity": opener_stats["opener_diversity"],
            "repeated_openers": opener_stats["repeated_openers"],
            "specificity": spec_stats,
            "stylometric_naturalness": round(naturalness, 3)
        }
