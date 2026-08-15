"""Granular Sentence Attribution and Diagnostic Explainability Engine.

Produces sentence-by-sentence span alignments, probability breakdowns,
and transparent 'Where' and 'Why' evidence cards for admissions officers and students.
"""

from typing import Dict, List, Any
from .statistical import clean_text_into_words, split_into_sentences
from .admissions_tropes import AdmissionsTropeAnalyzer


class ExplainabilityEngine:
    """Generates detailed, verifiable linguistic evidence for each flagged passage."""

    def __init__(self):
        self.trope_analyzer = AdmissionsTropeAnalyzer()

    def generate_sentence_diagnostics(
        self,
        original_text: str,
        sentences: List[str],
        sentence_stats: List[Dict[str, Any]],
        doc_burstiness: Dict[str, Any],
        doc_stylometrics: Dict[str, Any],
        esl_data: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """Compute sentence-level classification, span coordinates, and explicit 'Why' reasons."""
        results = []
        current_search_pos = 0

        avg_doc_len = doc_burstiness["sentence_length_burstiness"]["mean_length"]
        len_cv = doc_burstiness["sentence_length_burstiness"]["length_cv"]

        for idx, (sent_text, stats) in enumerate(zip(sentences, sentence_stats)):
            # Find exact character offsets in original text
            start_pos = original_text.find(sent_text, current_search_pos)
            if start_pos == -1:
                # Fallback search from beginning
                start_pos = original_text.find(sent_text)
            
            end_pos = start_pos + len(sent_text) if start_pos != -1 else 0
            current_search_pos = max(current_search_pos, end_pos)

            words = clean_text_into_words(sent_text)
            word_count = len(words)
            if word_count == 0:
                continue

            # 1. Trope Analysis for this sentence
            trope_info = self.trope_analyzer.score_sentence_tropes(sent_text)

            # 2. Predictability & Smoothness metrics
            top10_ratio = stats["top10_ratio"]
            tail_ratio = stats["tail_ratio"]
            ppl = stats["perplexity"]
            smoothness = stats["smoothness_score"]

            # 3. Rhythmic uniformity (Is this sentence near the rigid mean?)
            len_delta = abs(word_count - avg_doc_len)
            is_rhythmically_rigid = (len_delta <= 3.0) and (len_cv < 0.35)

            # Compute sentence-level AI score [0, 1]
            score_components = []
            
            # Smoothness component (high top10, low tail)
            smooth_weight = 0.35
            score_components.append(smoothness * smooth_weight)

            # Trope component: strong indicator for synthetic style
            trope_weight = 0.45
            score_components.append(trope_info["trope_score"] * trope_weight)

            # Rhythm rigidity
            rhythm_score = 0.65 if is_rhythmically_rigid else 0.15
            score_components.append(rhythm_score * 0.20)

            raw_sentence_ai_prob = sum(score_components)

            # If strong trope exists, ensure sentence AI probability reflects that clearly
            if trope_info["trope_count"] >= 1:
                raw_sentence_ai_prob = max(raw_sentence_ai_prob, 0.60 + min(0.35, trope_info["trope_score"] * 0.35))

            # ESL safeguard discount if sentence has no tropes and matches ESL academic register
            if esl_data["is_likely_esl_style"] and trope_info["trope_score"] < 0.2:
                raw_sentence_ai_prob = max(0.05, raw_sentence_ai_prob - 0.22)

            raw_sentence_ai_prob = round(max(0.02, min(0.98, raw_sentence_ai_prob)), 3)

            # Classify tier
            if raw_sentence_ai_prob >= 0.65:
                tier = "LIKELY_AI"
                badge = "High Synthetic Probability"
                badge_class = "danger"
            elif raw_sentence_ai_prob >= 0.42:
                tier = "SUSPICIOUS_POLISHED"
                badge = "Moderate / AI-Polished"
                badge_class = "warning"
            elif esl_data["is_likely_esl_style"] and raw_sentence_ai_prob < 0.42:
                tier = "FORMAL_ESL"
                badge = "Formal Academic (Authentic)"
                badge_class = "info"
            else:
                tier = "LIKELY_HUMAN"
                badge = "Authentic Human Voice"
                badge_class = "success"

            # Construct transparent "Why" evidence factors
            evidence_points = []
            if trope_info["trope_count"] > 0:
                for match in trope_info["matches"]:
                    evidence_points.append({
                        "category": "Rhetorical Trope",
                        "signal": f"Matched LLM cliché phrase: \"{match['matched_text']}\"",
                        "detail": match["description"],
                        "severity": "high"
                    })

            if top10_ratio >= 0.58:
                evidence_points.append({
                    "category": "Predictability",
                    "signal": f"Over-indexed on high-probability tokens ({round(top10_ratio * 100)}% in Top-10)",
                    "detail": "Language models disproportionately sample from the narrow top of token distributions.",
                    "severity": "medium"
                })

            if tail_ratio <= 0.10 and word_count >= 12:
                evidence_points.append({
                    "category": "Lexical Surprise",
                    "signal": "Absence of idiosyncratic or rare vocabulary (0% unexpected words)",
                    "detail": "Human narratives almost always contain idiosyncratic phrasing, slang, or domain-specific terms.",
                    "severity": "medium"
                })

            if is_rhythmically_rigid and word_count >= 15:
                evidence_points.append({
                    "category": "Cadence",
                    "signal": f"Uniform sentence length ({word_count} words aligns with document average)",
                    "detail": "Synthetic text maintains unnatural cadence stability across paragraphs.",
                    "severity": "low"
                })

            if not evidence_points:
                evidence_points.append({
                    "category": "Natural Cadence",
                    "signal": "Normal human token surprise, varied syntactic rhythm, and authentic phrasing.",
                    "detail": "Sentence exhibits natural lexical entropy and personal narrative grounding.",
                    "severity": "positive"
                })

            # Plain English summary for the inspector card
            if tier == "LIKELY_AI":
                summary = "This sentence displays hallmark signatures of generative text: formulaic phrasing and low token entropy."
            elif tier == "SUSPICIOUS_POLISHED":
                summary = "Shows signs of automated rewriting or heavy grammar smoothing, though may contain human concepts."
            elif tier == "FORMAL_ESL":
                summary = "Contains formal academic vocabulary characteristic of non-native English writing; not flagged as AI."
            else:
                summary = "Demonstrates natural variation in rhythm, authentic personal voice, and unforced vocabulary."

            results.append({
                "sentence_index": idx,
                "text": sent_text,
                "start_char": start_pos,
                "end_char": end_pos,
                "word_count": word_count,
                "ai_probability": raw_sentence_ai_prob,
                "tier": tier,
                "badge": badge,
                "badge_class": badge_class,
                "summary": summary,
                "evidence_points": evidence_points,
                "metrics": {
                    "perplexity": stats["perplexity"],
                    "cross_entropy": stats["cross_entropy"],
                    "top10_ratio": round(top10_ratio, 2),
                    "tail_ratio": round(tail_ratio, 2),
                    "trope_count": trope_info["trope_count"]
                }
            })

        return results
