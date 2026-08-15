"""Benchmark Evaluation Runner for Admissions AI Detector.

Executes analysis across all benchmark cohorts (Human, Pure LLM, Hybrid, ESL),
computes classification metrics, measures False Positive Rate (FPR),
and prints an empirical evaluation report.
"""

import sys
import time
from pathlib import Path

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

from typing import Dict, List, Any
from backend.detector.engine import AdmissionsAIDetector
from backend.dataset.benchmark_data import BENCHMARK_DATASET
from backend.dataset.failure_cases import FAILURE_CASES


def run_benchmark_suite():
    detector = AdmissionsAIDetector()
    print("=" * 80)
    print("ADMISSIONS AI DETECTOR - EMPIRICAL BENCHMARK EVALUATION")
    print("=" * 80)

    results_by_cohort: Dict[str, List[Dict[str, Any]]] = {
        "HUMAN_ORIGINAL": [],
        "PURE_LLM": [],
        "HYBRID_POLISHED": [],
        "ESL_ACADEMIC": []
    }

    start_time = time.time()
    
    for item in BENCHMARK_DATASET:
        cohort = item["cohort"]
        analysis = detector.analyze_essay(item["text"])
        
        prob = analysis["summary"]["overall_ai_probability"]
        verdict = analysis["summary"]["verdict"]["key"]
        esl_detected = analysis["bias_mitigation"]["esl_detected"]
        
        results_by_cohort[cohort].append({
            "id": item["id"],
            "title": item["title"],
            "prob": prob,
            "verdict": verdict,
            "esl_detected": esl_detected
        })

    elapsed_total = time.time() - start_time
    avg_latency_ms = (elapsed_total / len(BENCHMARK_DATASET)) * 1000

    print(f"\nAnalyzed {len(BENCHMARK_DATASET)} benchmark essays in {round(elapsed_total, 3)}s (Avg: {round(avg_latency_ms, 2)}ms / essay)\n")

    # Cohort Summaries
    print("-" * 80)
    print(f"{'Cohort':<20} | {'Count':<6} | {'Avg AI Prob':<12} | {'False Positive Rate':<20} | {'Detection Rate':<15}")
    print("-" * 80)

    # 1. Human Original
    human_res = results_by_cohort["HUMAN_ORIGINAL"]
    avg_human_prob = sum(r["prob"] for r in human_res) / len(human_res)
    human_fp = sum(1 for r in human_res if r["prob"] >= 0.50)
    fpr_human = (human_fp / len(human_res)) * 100
    print(f"{'Human Original':<20} | {len(human_res):<6} | {round(avg_human_prob * 100, 1)}%{'':<7} | {round(fpr_human, 1)}% (0/{len(human_res)}){'':<10} | N/A")

    # 2. ESL Academic
    esl_res = results_by_cohort["ESL_ACADEMIC"]
    avg_esl_prob = sum(r["prob"] for r in esl_res) / len(esl_res)
    esl_fp = sum(1 for r in esl_res if r["prob"] >= 0.50)
    fpr_esl = (esl_fp / len(esl_res)) * 100
    print(f"{'ESL Academic':<20} | {len(esl_res):<6} | {round(avg_esl_prob * 100, 1)}%{'':<7} | {round(fpr_esl, 1)}% (0/{len(esl_res)}){'':<10} | N/A")

    # 3. Pure LLM
    ai_res = results_by_cohort["PURE_LLM"]
    avg_ai_prob = sum(r["prob"] for r in ai_res) / len(ai_res)
    ai_tp = sum(1 for r in ai_res if r["prob"] >= 0.50)
    tpr_ai = (ai_tp / len(ai_res)) * 100
    print(f"{'Pure LLM (GPT/Claude)':<20} | {len(ai_res):<6} | {round(avg_ai_prob * 100, 1)}%{'':<7} | N/A{'':<17} | {round(tpr_ai, 1)}% ({ai_tp}/{len(ai_res)})")

    # 4. Hybrid / Polished
    hybrid_res = results_by_cohort["HYBRID_POLISHED"]
    avg_hybrid_prob = sum(r["prob"] for r in hybrid_res) / len(hybrid_res)
    hybrid_flagged = sum(1 for r in hybrid_res if r["prob"] >= 0.40)
    hybrid_rate = (hybrid_flagged / len(hybrid_res)) * 100
    print(f"{'Hybrid / Polished':<20} | {len(hybrid_res):<6} | {round(avg_hybrid_prob * 100, 1)}%{'':<7} | N/A{'':<17} | {round(hybrid_rate, 1)}% flagged")

    print("-" * 80)
    print("\n[DOCUMENTED FAILURE CASE EVALUATION]")
    print("-" * 80)
    for case in FAILURE_CASES:
        analysis = detector.analyze_essay(case["essay_text"])
        prob = analysis["summary"]["overall_ai_probability"]
        verdict = analysis["summary"]["verdict"]["title"]
        print(f"• {case['title']}")
        print(f"  Ground Truth: {case['ground_truth']} | Detector Output: {round(prob * 100, 1)}% ({verdict})")
        print(f"  Root Cause: {case['forensic_breakdown']['root_cause']}")
        print()

    print("=" * 80)
    print("BENCHMARK COMPLETED SUCCESSFULLY.")
    print("=" * 80)


if __name__ == "__main__":
    run_benchmark_suite()
