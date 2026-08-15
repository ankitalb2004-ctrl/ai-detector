"""Main Admissions AI Detector Orchestrator Pipeline.

Coordinates statistical modeling, burstiness analysis, stylometrics,
admissions trope matching, ESL bias mitigation, explainability, and calibration.
"""

from typing import Dict, Any
from .statistical import StatisticalAnalyzer, split_into_sentences
from .burstiness import BurstinessAnalyzer
from .stylometrics import StylometricAnalyzer
from .admissions_tropes import AdmissionsTropeAnalyzer
from .bias_mitigation import ESLBiasMitigator
from .explainability import ExplainabilityEngine
from .calibration import ScoreCalibrator


class AdmissionsAIDetector:
    """End-to-end admissions essay detector with granular attribution and explainability."""

    def __init__(self):
        self.statistical = StatisticalAnalyzer()
        self.burstiness = BurstinessAnalyzer()
        self.stylometrics = StylometricAnalyzer()
        self.tropes = AdmissionsTropeAnalyzer()
        self.esl_mitigator = ESLBiasMitigator()
        self.explainability = ExplainabilityEngine()
        self.calibrator = ScoreCalibrator()

    def analyze_essay(self, text: str) -> Dict[str, Any]:
        """Perform comprehensive multi-signal analysis on an admissions essay.
        
        Args:
            text: Raw plain-text string of the college admissions essay.
            
        Returns:
            Dict containing document stats, sentence-level attribution,
            diagnostic 'Why' evidence, calibrated metrics, and risk disclosures.
        """
        clean_input = text.strip()
        if not clean_input:
            return self.calibrator._empty_result()

        # Step 1: Sentence segmentation and basic stats
        sentences = split_into_sentences(clean_input)
        doc_stats = self.statistical.compute_document_statistics(clean_input)
        
        # Extract per-sentence perplexities
        sentence_perplexities = [s["perplexity"] for s in doc_stats["sentence_stats"]]

        # Step 2: Multi-Scale Burstiness Analysis
        burstiness_results = self.burstiness.analyze(clean_input, sentence_perplexities)

        # Step 3: Stylometrics & Specificity Analysis
        stylometrics_results = self.stylometrics.analyze(clean_input)

        # Step 4: Admissions Trope & LLM Cliché Matching
        trope_results = self.tropes.analyze_document_tropes(clean_input)

        # Step 5: ESL / Non-Native English Stylistic Safeguard
        esl_results = self.esl_mitigator.analyze_esl_footprint(clean_input)

        # Step 6: Granular Sentence-by-Sentence Diagnostics & Attribution
        sentence_diagnostics = self.explainability.generate_sentence_diagnostics(
            original_text=clean_input,
            sentences=sentences,
            sentence_stats=doc_stats["sentence_stats"],
            doc_burstiness=burstiness_results,
            doc_stylometrics=stylometrics_results,
            esl_data=esl_results
        )

        # Step 7: Multi-Dimensional Synthesis, Confidence Bounds & Calibration
        calibration_results = self.calibrator.compute_composite_profile(
            doc_stats=doc_stats,
            burstiness=burstiness_results,
            stylometrics=stylometrics_results,
            tropes=trope_results,
            esl_data=esl_results,
            sentence_diagnostics=sentence_diagnostics
        )

        # Merge into final output structure
        return {
            "summary": {
                "overall_ai_probability": calibration_results["overall_ai_probability"],
                "confidence_interval_95": calibration_results["confidence_interval_95"],
                "verdict": calibration_results["verdict"],
                "sentence_composition": calibration_results["sentence_composition"],
                "multidimensional_metrics": calibration_results["multidimensional_metrics"]
            },
            "bias_mitigation": calibration_results["bias_mitigation"],
            "honest_reporting_disclosure": calibration_results["honest_reporting_disclosure"],
            "sentences": sentence_diagnostics,
            "document_details": {
                "word_count": doc_stats["total_words"],
                "sentence_count": doc_stats["total_sentences"],
                "avg_sentence_length": doc_stats["avg_sentence_length"],
                "token_distribution": doc_stats["token_distribution"],
                "burstiness": burstiness_results,
                "stylometrics": stylometrics_results,
                "tropes": trope_results
            }
        }
