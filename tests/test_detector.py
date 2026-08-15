"""Unit and integration tests for Admissions AI Detector."""

import pytest
from backend.detector.engine import AdmissionsAIDetector
from backend.detector.statistical import StatisticalAnalyzer, clean_text_into_words, split_into_sentences
from backend.detector.burstiness import BurstinessAnalyzer
from backend.detector.stylometrics import StylometricAnalyzer
from backend.detector.admissions_tropes import AdmissionsTropeAnalyzer
from backend.detector.bias_mitigation import ESLBiasMitigator
from backend.dataset.benchmark_data import BENCHMARK_DATASET
from backend.dataset.failure_cases import FAILURE_CASES


@pytest.fixture
def detector():
    return AdmissionsAIDetector()


def test_clean_text_into_words():
    text = "Hello world! This is a test, with 123 numbers."
    words = clean_text_into_words(text)
    assert "hello" in words
    assert "world" in words
    assert len(words) == 9


def test_split_into_sentences():
    text = "I love physics (e.g. quantum mechanics). Dr. Smith taught me well! Next sentence."
    sentences = split_into_sentences(text)
    assert len(sentences) == 2
    assert "Dr. Smith" in sentences[0]


def test_statistical_analyzer():
    analyzer = StatisticalAnalyzer()
    sentence = "From an early age, I have always believed that life is a tapestry of experiences."
    res = analyzer.compute_sentence_perplexity(sentence)
    assert res["word_count"] > 0
    assert "perplexity" in res
    assert "cross_entropy" in res
    assert 0.0 <= res["smoothness_score"] <= 1.0


def test_burstiness_analyzer():
    analyzer = BurstinessAnalyzer()
    # High burstiness text
    text_dynamic = "I failed. Thirty seconds later, my season was over, and I gasped for cold air on the tile bleachers."
    sentences = split_into_sentences(text_dynamic)
    stats = analyzer.compute_sentence_length_burstiness(sentences)
    assert stats["length_cv"] > 0.35

    # Uniform text
    text_uniform = "The quick brown fox jumped over the lazy sleeping dog today. Another quick brown fox jumped over the lazy sleeping dog today."
    sentences_u = split_into_sentences(text_uniform)
    stats_u = analyzer.compute_sentence_length_burstiness(sentences_u)
    assert stats_u["length_cv"] < 0.20


def test_admissions_trope_detection():
    analyzer = AdmissionsTropeAnalyzer()
    trope_text = "This transformative journey was a testament to my resilience and a beacon of hope."
    matches = analyzer.find_trope_matches_in_text(trope_text)
    assert len(matches) >= 3
    
    score_res = analyzer.score_sentence_tropes(trope_text)
    assert score_res["has_heavy_trope"] is True


def test_esl_bias_mitigation():
    mitigator = ESLBiasMitigator()
    esl_text = "First and foremost, I endeavor to study mathematics. Furthermore, it is worth mentioning that my teachers provided exemplary guidance."
    footprint = mitigator.analyze_esl_footprint(esl_text)
    assert footprint["is_likely_esl_style"] is True
    assert footprint["formal_vocab_count"] >= 3

    # Calibrate probability
    calibrated = mitigator.calibrate_probability_for_esl(0.55, footprint, raw_trope_density=0.1)
    assert calibrated["calibrated_prob"] < 0.55
    assert calibrated["adjustment_applied"] < 0.0


def test_end_to_end_human_essay(detector):
    human_sample = [d for d in BENCHMARK_DATASET if d["cohort"] == "HUMAN_ORIGINAL"][0]
    result = detector.analyze_essay(human_sample["text"])
    
    assert "summary" in result
    assert "sentences" in result
    assert result["summary"]["verdict"]["key"] in ("HUMAN_ORIGINAL", "HUMAN_WITH_LIGHT_POLISH", "INCONCLUSIVE_ESL_FORMAL")
    assert result["summary"]["overall_ai_probability"] < 0.45


def test_end_to_end_synthetic_essay(detector):
    ai_sample = [d for d in BENCHMARK_DATASET if d["cohort"] == "PURE_LLM"][0]
    result = detector.analyze_essay(ai_sample["text"])
    
    assert "summary" in result
    assert result["summary"]["overall_ai_probability"] > 0.60
    assert result["summary"]["verdict"]["key"] in ("HIGH_CONFIDENCE_SYNTHETIC", "HYBRID_OR_HEAVILY_EDITED")


def test_failure_cases_present():
    assert len(FAILURE_CASES) == 3
    for case in FAILURE_CASES:
        assert "forensic_breakdown" in case
        assert "mathematical_culprit" in case["forensic_breakdown"]


def test_empty_and_short_input(detector):
    # Empty string
    res_empty = detector.analyze_essay("")
    assert res_empty["summary"]["overall_ai_probability"] == 0.0
    assert res_empty["summary"]["verdict"]["key"] == "EMPTY"

    # Whitespace only
    res_space = detector.analyze_essay("   \n\t  ")
    assert res_space["summary"]["overall_ai_probability"] == 0.0

    # Single word
    res_single = detector.analyze_essay("Discovery")
    assert "summary" in res_single
    assert len(res_single["sentences"]) == 1


def test_api_endpoints():
    from fastapi.testclient import TestClient
    from backend.app import app

    client = TestClient(app)
    
    # Health check
    res_health = client.get("/api/health")
    assert res_health.status_code == 200
    assert res_health.json()["status"] == "healthy"

    # Presets
    res_presets = client.get("/api/presets")
    assert res_presets.status_code == 200
    assert "presets" in res_presets.json()
    assert len(res_presets.json()["presets"]) > 0

    # Failure cases
    res_failures = client.get("/api/failure-cases")
    assert res_failures.status_code == 200
    assert "failure_cases" in res_failures.json()
    assert len(res_failures.json()["failure_cases"]) == 3

    # Analyze endpoint
    res_analyze = client.post("/api/analyze", json={"text": "This is an essay about my lifelong passion for chemistry."})
    assert res_analyze.status_code == 200
    data = res_analyze.json()
    assert "summary" in data
    assert "sentences" in data

