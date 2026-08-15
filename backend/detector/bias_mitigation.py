"""ESL / Non-Native English Stylistic Safeguard and Bias Mitigation Module.

Prevents the false-positive penalization of international and ESL applicants who use
formal textbook grammar, high-register vocabulary lists, or standard academic syntax.
"""

import re
from typing import Dict, List, Any
from .statistical import clean_text_into_words

# Formal academic words frequently memorized by ESL/international test takers (TOEFL/IELTS/GRE)
FORMAL_ESL_VOCAB = {
    "furthermore", "moreover", "notwithstanding", "henceforth", "diligent",
    "persevere", "elucidate", "meticulous", "inquisitive", "cognizant",
    "exemplary", "arduous", "paramount", "efficacious", "indispensable",
    "comprehend", "endeavor", "disseminate", "facilitate", "substantiate"
}

# Linguistic markers common in non-native English academic writing
ESL_PATTERNS = [
    # Hyper-formal transitional markers
    (r"\bfirst\s+and\s+foremost\b", "High-frequency ESL textbook transition: 'first and foremost'"),
    (r"\bit\s+is\s+worth\s+mentioning\s+that\b", "Formal non-native expository marker"),
    (r"\bin\s+a\s+nutshell\b", "Standard TOEFL concluding idiom"),
    (r"\bplay(?:s)?\s+a\s+vital\s+role\s+in\b", "Standard ESL textbook formula: 'plays a vital role'"),
    (r"\bboth\s+in\s+terms\s+of\b", "Formal analytical connective"),
    (r"\bas\s+far\s+as\s+I\s+am\s+concerned\b", "Standard textbook stance marker"),
    (r"\bpay\s+attention\s+to\b", "Common textbook phrase"),
    (r"\ba\s+double-edged\s+sword\b", "Frequent international essay idiom"),
]

# Specific cultural/international geographic or familial references indicating genuine lived background
INTERNATIONAL_CONTEXT_PATTERNS = [
    r"\b(?:village|province|district|immigrat(?:ed|ion)|hometown|accent|bilingual|mother\s+tongue|native\s+language)\b",
    r"\b(?:toefl|ielts|visa|embassy|olympiad|boarding\s+school|cram\s+school)\b",
    r"\b(?:traditional|heritage|customs|festivals|temple|mosque|monastery|bazaar|curry|dumpling|chai)\b"
]


class ESLBiasMitigator:
    """Detects ESL / formal academic writing styles and calibrates detection thresholds."""

    def __init__(self):
        self.compiled_esl_patterns = [
            (re.compile(pattern, re.IGNORECASE), desc)
            for pattern, desc in ESL_PATTERNS
        ]

    def analyze_esl_footprint(self, text: str) -> Dict[str, Any]:
        """Compute the ESL / Non-Native English stylistic markers."""
        words = clean_text_into_words(text)
        total_words = max(1, len(words))

        # Check formal vocabulary density
        formal_count = sum(1 for w in words if w in FORMAL_ESL_VOCAB)
        formal_density = formal_count / total_words

        # Check ESL textbook transitions
        esl_transition_matches = []
        for pattern, desc in self.compiled_esl_patterns:
            matches = pattern.findall(text)
            if matches:
                esl_transition_matches.append({"phrase": matches[0], "description": desc, "count": len(matches)})

        # Check international context anchors
        international_anchors = 0
        for pattern in INTERNATIONAL_CONTEXT_PATTERNS:
            found = re.findall(pattern, text, flags=re.IGNORECASE)
            if found:
                international_anchors += len(found)

        # ESL indicator score [0, 1]
        # High formal density + presence of ESL textbook phrases + international context
        esl_score = (formal_density * 35.0) + (len(esl_transition_matches) * 0.15) + (min(3, international_anchors) * 0.12)
        esl_score = max(0.0, min(1.0, esl_score))

        is_likely_esl = esl_score >= 0.40 or (formal_density > 0.015 and international_anchors >= 1)

        return {
            "esl_score": round(esl_score, 3),
            "is_likely_esl_style": is_likely_esl,
            "formal_vocab_count": formal_count,
            "formal_vocab_density": round(formal_density, 4),
            "esl_transitions_found": esl_transition_matches,
            "international_context_anchors": international_anchors,
            "matched_formal_words": list({w for w in words if w in FORMAL_ESL_VOCAB})
        }

    def calibrate_probability_for_esl(self, raw_ai_prob: float, esl_data: Dict[str, Any], raw_trope_density: float) -> Dict[str, Any]:
        """Adjust raw AI probability if the text exhibits non-native academic markers without synthetic clichés.
        
        If a student uses formal words but does NOT use typical LLM clichés ('beacon of hope', 'tapestry of experiences'),
        we significantly discount the AI score to prevent false positive misclassification.
        """
        if not esl_data["is_likely_esl_style"]:
            return {
                "calibrated_prob": raw_ai_prob,
                "adjustment_applied": 0.0,
                "reason": "Standard register; no ESL adjustment required."
            }

        # If ESL and trope density is low, this is authentic formal non-native prose
        if raw_trope_density < 0.6:
            # Discount by up to 30% depending on ESL score
            discount = esl_data["esl_score"] * 0.32
            calibrated_prob = max(0.05, raw_ai_prob - discount)
            reason = (
                f"Applied ESL Fairness Adjustment: Detected formal non-native English register "
                f"({esl_data['formal_vocab_count']} formal lexical markers, {esl_data['international_context_anchors']} "
                f"context anchors) without characteristic LLM clichés. AI probability adjusted from "
                f"{round(raw_ai_prob * 100, 1)}% down to {round(calibrated_prob * 100, 1)}% to prevent ESL bias."
            )
            return {
                "calibrated_prob": round(calibrated_prob, 3),
                "adjustment_applied": round(-discount, 3),
                "reason": reason
            }
        else:
            # High ESL markers but ALSO heavy LLM tropes -> possible AI-assisted polishing
            discount = 0.08
            calibrated_prob = max(0.10, raw_ai_prob - discount)
            reason = (
                "Mild ESL adjustment applied, but noted significant presence of synthetic cliché templates."
            )
            return {
                "calibrated_prob": round(calibrated_prob, 3),
                "adjustment_applied": round(-discount, 3),
                "reason": reason
            }
