"""Burstiness and Syntactic Rhythm Analysis Module.

Analyzes variations in sentence length, perplexity fluctuations,
punctuation cadence, and structural rhythm across passages.
"""

import math
from typing import Dict, List, Any
from .statistical import split_into_sentences, clean_text_into_words


class BurstinessAnalyzer:
    """Measures rhythmic variation, sentence length entropy, and perplexity spikes."""

    def __init__(self):
        pass

    def compute_sentence_length_burstiness(self, sentences: List[str]) -> Dict[str, Any]:
        """Calculate the standard deviation and coefficient of variation (CV) of sentence lengths.
        
        Human writing typically has high CV (CV > 0.45 - 0.70), mixing 4-word punchy sentences
        with 35-word descriptive clauses.
        LLMs typically cluster tightly around 18-24 words (CV < 0.30 - 0.38).
        """
        if not sentences:
            return {
                "lengths": [],
                "mean_length": 0.0,
                "std_length": 0.0,
                "length_cv": 0.0,
                "length_burstiness_score": 0.0,
                "is_monotonous": True
            }

        lengths = [len(clean_text_into_words(s)) for s in sentences if len(clean_text_into_words(s)) > 0]
        if len(lengths) < 2:
            return {
                "lengths": lengths,
                "mean_length": float(lengths[0]) if lengths else 0.0,
                "std_length": 0.0,
                "length_cv": 0.0,
                "length_burstiness_score": 0.0,
                "is_monotonous": True
            }

        n = len(lengths)
        mean_len = sum(lengths) / n
        variance = sum((x - mean_len) ** 2 for x in lengths) / (n - 1)
        std_len = math.sqrt(variance)

        # Coefficient of Variation
        cv = std_len / mean_len if mean_len > 0 else 0.0

        # Burstiness metric B = (std - mean) / (std + mean) bounded [-1, 1]
        b_score = (std_len - mean_len) / (std_len + mean_len) if (std_len + mean_len) > 0 else 0.0

        # Machine indicator: CV < 0.35 suggests synthetic uniformity
        is_monotonous = cv < 0.38

        return {
            "lengths": lengths,
            "mean_length": round(mean_len, 2),
            "std_length": round(std_len, 2),
            "length_cv": round(cv, 3),
            "length_burstiness_score": round(b_score, 3),
            "is_monotonous": is_monotonous,
            "min_length": min(lengths),
            "max_length": max(lengths),
            "length_range": max(lengths) - min(lengths)
        }

    def compute_perplexity_burstiness(self, perplexities: List[float]) -> Dict[str, Any]:
        """Compute the fluctuation and variance in perplexity across consecutive sentences.
        
        Human writing exhibits sudden 'bursts' of high-perplexity idiosyncratic phrasing,
        followed by predictable connecting clauses.
        LLM writing maintains an unnaturally smooth, flat perplexity profile.
        """
        if not perplexities or len(perplexities) < 2:
            return {
                "perplexity_std": 0.0,
                "perplexity_cv": 0.0,
                "consecutive_delta_avg": 0.0,
                "burstiness_index": 0.0
            }

        n = len(perplexities)
        mean_ppl = sum(perplexities) / n
        variance = sum((p - mean_ppl) ** 2 for p in perplexities) / (n - 1)
        std_ppl = math.sqrt(variance)
        cv_ppl = std_ppl / mean_ppl if mean_ppl > 0 else 0.0

        # Mean absolute difference between consecutive sentences
        deltas = [abs(perplexities[i] - perplexities[i - 1]) for i in range(1, n)]
        avg_delta = sum(deltas) / len(deltas) if deltas else 0.0

        # High burstiness index -> human; low burstiness index -> machine
        burstiness_index = (cv_ppl * 0.6) + (min(avg_delta / (mean_ppl + 1e-5), 1.0) * 0.4)

        return {
            "perplexity_std": round(std_ppl, 2),
            "perplexity_cv": round(cv_ppl, 3),
            "consecutive_delta_avg": round(avg_delta, 2),
            "burstiness_index": round(burstiness_index, 3)
        }

    def compute_paragraph_cadence(self, text: str) -> Dict[str, Any]:
        """Analyze paragraph length distribution and symmetry.
        
        LLM admissions essays often produce 4 to 5 paragraphs of almost identical word counts
        (e.g., Intro: 110 words, Body 1: 125 words, Body 2: 120 words, Conclusion: 115 words).
        """
        raw_paras = [p.strip() for p in text.split("\n\n") if p.strip()]
        if not raw_paras:
            raw_paras = [p.strip() for p in text.split("\n") if p.strip()]

        if len(raw_paras) < 2:
            return {
                "paragraph_count": len(raw_paras),
                "paragraph_lengths": [len(clean_text_into_words(raw_paras[0]))] if raw_paras else [],
                "paragraph_cv": 0.0,
                "is_symmetrically_structured": False
            }

        para_lens = [len(clean_text_into_words(p)) for p in raw_paras]
        mean_p = sum(para_lens) / len(para_lens)
        var_p = sum((l - mean_p) ** 2 for l in para_lens) / (len(para_lens) - 1)
        std_p = math.sqrt(var_p)
        cv_p = std_p / mean_p if mean_p > 0 else 0.0

        # If 4-5 paragraphs and CV < 0.20, strongly indicative of synthetic 5-paragraph template
        is_symmetrical = (3 <= len(raw_paras) <= 6) and (cv_p < 0.22)

        return {
            "paragraph_count": len(raw_paras),
            "paragraph_lengths": para_lens,
            "paragraph_cv": round(cv_p, 3),
            "is_symmetrically_structured": is_symmetrical
        }

    def analyze(self, text: str, sentence_perplexities: List[float]) -> Dict[str, Any]:
        """Run full multi-scale burstiness analysis."""
        sentences = split_into_sentences(text)
        len_stats = self.compute_sentence_length_burstiness(sentences)
        ppl_stats = self.compute_perplexity_burstiness(sentence_perplexities)
        para_stats = self.compute_paragraph_cadence(text)

        # Composite burstiness score in range [0, 1]
        # 1.0 = Highly dynamic, unpredictable human rhythm
        # 0.0 = Uniform, robotic machine cadence
        len_component = min(1.0, len_stats["length_cv"] / 0.65)
        ppl_component = min(1.0, ppl_stats["burstiness_index"] / 0.55)
        
        # Penalize if essay has robotic paragraph symmetry
        symmetry_penalty = 0.15 if para_stats["is_symmetrically_structured"] else 0.0

        raw_rhythm_score = (len_component * 0.55 + ppl_component * 0.45) - symmetry_penalty
        overall_human_rhythm = max(0.05, min(0.98, raw_rhythm_score))

        return {
            "sentence_length_burstiness": len_stats,
            "perplexity_burstiness": ppl_stats,
            "paragraph_cadence": para_stats,
            "overall_rhythm_score": round(overall_human_rhythm, 3),
            "is_synthetic_cadence": overall_human_rhythm < 0.42
        }
