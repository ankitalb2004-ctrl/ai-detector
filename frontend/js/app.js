/**
 * Application State & UI Controller for Callus Admissions AI Detector
 */

class AdmissionsDetectorApp {
    constructor() {
        this.currentAnalysis = null;
        this.selectedSentenceIndex = 0;
        this.currentView = "heatmap"; // "heatmap", "gltr", "editor"
        this.initElements();
        this.bindEvents();
        this.loadInitialPreset();
        this.renderFailureCases();
    }

    initElements() {
        // Navigation Tabs
        this.navTabs = document.querySelectorAll(".nav-tab");
        this.tabPanes = document.querySelectorAll(".tab-pane");

        // View Toggles
        this.btnViewHeatmap = document.getElementById("btn-view-heatmap");
        this.btnViewGltr = document.getElementById("btn-view-gltr");
        this.btnViewEditor = document.getElementById("btn-view-editor");
        this.essayTextarea = document.getElementById("essay-input");
        this.heatmapViewer = document.getElementById("heatmap-viewer");
        this.gltrViewer = document.getElementById("gltr-viewer");

        // Actions & Counters
        this.btnAnalyze = document.getElementById("btn-analyze");
        this.btnClearText = document.getElementById("btn-clear-text");
        this.btnThemeToggle = document.getElementById("btn-theme-toggle");
        this.btnExportJson = document.getElementById("btn-export-json");
        this.btnExportPdf = document.getElementById("btn-export-pdf");
        this.wordCountBadge = document.getElementById("word-count-badge");
        this.sentenceCountBadge = document.getElementById("sentence-count-badge");

        // Verdict & Probability
        this.verdictPill = document.getElementById("verdict-pill");
        this.verdictTitle = document.getElementById("verdict-title");
        this.overallProbVal = document.getElementById("overall-prob-val");
        this.overallProbBar = document.getElementById("overall-prob-bar");
        this.ciRangeVal = document.getElementById("ci-range-val");
        this.verdictDesc = document.getElementById("verdict-desc");
        this.eslActiveBanner = document.getElementById("esl-active-banner");
        this.eslBannerReason = document.getElementById("esl-banner-reason");

        // Diagnostic Metrics
        this.metricPredictability = document.getElementById("metric-predictability");
        this.meterPredictability = document.getElementById("meter-predictability");
        this.metricBurstiness = document.getElementById("metric-burstiness");
        this.meterBurstiness = document.getElementById("meter-burstiness");
        this.metricTropes = document.getElementById("metric-tropes");
        this.meterTropes = document.getElementById("meter-tropes");
        this.metricSpecificity = document.getElementById("metric-specificity");
        this.meterSpecificity = document.getElementById("meter-specificity");
        this.rhythmTypeBadge = document.getElementById("rhythm-type-badge");

        // GLTR Bar
        this.gltrBarTop10 = document.getElementById("gltr-bar-top10");
        this.gltrBarTop100 = document.getElementById("gltr-bar-top100");
        this.gltrBarTop1000 = document.getElementById("gltr-bar-top1000");
        this.gltrBarTail = document.getElementById("gltr-bar-tail");
        this.pctTop10 = document.getElementById("pct-top10");
        this.pctTop100 = document.getElementById("pct-top100");
        this.pctTop1000 = document.getElementById("pct-top1000");
        this.pctTail = document.getElementById("pct-tail");

        // Sentence Inspector
        this.inspectorSentNum = document.getElementById("inspector-sent-num");
        this.inspectorBadge = document.getElementById("inspector-badge");
        this.inspectorQuote = document.getElementById("inspector-quote");
        this.inspectorSummary = document.getElementById("inspector-summary");
        this.inspectorEvidenceList = document.getElementById("inspector-evidence-list");
        this.insPpl = document.getElementById("ins-ppl");
        this.insEntropy = document.getElementById("ins-entropy");
        this.insTop10 = document.getElementById("ins-top10");
        this.insTropes = document.getElementById("ins-tropes");

        // Risk & Guidance
        this.riskFprVal = document.getElementById("risk-fpr-val");
        this.riskGuidanceText = document.getElementById("risk-guidance-text");

        // Containers
        this.presetsContainer = document.getElementById("presets-container");
        this.failureCasesContainer = document.getElementById("failure-cases-container");
    }

    bindEvents() {
        // Tab Switching
        this.navTabs.forEach(tab => {
            tab.addEventListener("click", () => {
                const targetTab = tab.dataset.tab;
                this.switchTab(targetTab);
            });
        });

        // View Toggles (Heatmap, GLTR, Editor)
        this.btnViewHeatmap.addEventListener("click", () => this.switchView("heatmap"));
        this.btnViewGltr.addEventListener("click", () => this.switchView("gltr"));
        this.btnViewEditor.addEventListener("click", () => this.switchView("editor"));

        // Analyze Button
        this.btnAnalyze.addEventListener("click", () => this.runAnalysis());

        // Clear Text
        this.btnClearText.addEventListener("click", () => {
            this.essayTextarea.value = "";
            this.switchView("editor");
            this.updateTextCounters("");
        });

        // Theme Toggle
        this.btnThemeToggle.addEventListener("click", () => {
            document.body.classList.toggle("light-theme");
            const isLight = document.body.classList.contains("light-theme");
            this.btnThemeToggle.innerHTML = isLight ? '<i class="fa-solid fa-sun"></i>' : '<i class="fa-solid fa-moon"></i>';
        });

        // Export JSON
        this.btnExportJson.addEventListener("click", () => this.exportJson());

        // Export PDF / Print
        this.btnExportPdf.addEventListener("click", () => window.print());

        // Textarea changes
        this.essayTextarea.addEventListener("input", (e) => {
            this.updateTextCounters(e.target.value);
        });

        // Preset button clicks
        this.bindPresetButtons();
    }

    switchTab(tabId) {
        this.navTabs.forEach(t => t.classList.toggle("active", t.dataset.tab === tabId));
        this.tabPanes.forEach(pane => {
            pane.classList.toggle("active", pane.id === `pane-${tabId}`);
        });
    }

    switchView(viewName) {
        this.currentView = viewName;
        this.btnViewHeatmap.classList.toggle("active", viewName === "heatmap");
        this.btnViewGltr.classList.toggle("active", viewName === "gltr");
        this.btnViewEditor.classList.toggle("active", viewName === "editor");

        this.heatmapViewer.classList.toggle("active", viewName === "heatmap");
        this.gltrViewer.classList.toggle("active", viewName === "gltr");
        this.essayTextarea.classList.toggle("active", viewName === "editor");

        if (viewName === "editor") {
            this.essayTextarea.focus();
        }
    }

    bindPresetButtons() {
        const presetBtns = this.presetsContainer.querySelectorAll(".btn-preset");
        presetBtns.forEach(btn => {
            btn.addEventListener("click", () => {
                presetBtns.forEach(b => b.classList.remove("active"));
                btn.classList.add("active");
                const presetId = btn.dataset.presetId;
                this.loadPresetById(presetId);
            });
        });
    }

    loadInitialPreset() {
        this.loadPresetById("human_01");
    }

    loadPresetById(presetId) {
        const preset = PRESET_ESSAYS.find(p => p.id === presetId);
        if (preset) {
            this.essayTextarea.value = preset.text;
            this.updateTextCounters(preset.text);
            this.runAnalysis();
        }
    }

    updateTextCounters(text) {
        const words = text.trim().match(/\b[a-zA-Z0-9'-]+\b/g) || [];
        const sentences = text.trim().split(/[.!?]+/).filter(s => s.trim().length > 0);
        this.wordCountBadge.textContent = words.length;
        this.sentenceCountBadge.textContent = sentences.length;
    }

    async runAnalysis() {
        const text = this.essayTextarea.value.trim();
        if (!text) {
            alert("Please paste an essay before analyzing.");
            return;
        }

        this.btnAnalyze.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Analyzing...';
        this.btnAnalyze.disabled = true;

        try {
            const data = await window.detectorApi.analyzeEssay(text);
            this.currentAnalysis = data;
            this.renderAnalysisResults(data);
            if (this.currentView === "editor") {
                this.switchView("heatmap");
            }
        } catch (err) {
            console.error("Analysis Failed:", err);
            alert(`Analysis Error: ${err.message}`);
        } finally {
            this.btnAnalyze.innerHTML = '<i class="fa-solid fa-wand-magic-sparkles"></i> Re-Analyze Essay';
            this.btnAnalyze.disabled = false;
        }
    }

    renderAnalysisResults(data) {
        const { summary, bias_mitigation, honest_reporting_disclosure, sentences, document_details } = data;

        // 1. Verdict & Probability Card
        const prob = Math.round(summary.overall_ai_probability * 100);
        this.overallProbVal.textContent = `${prob}%`;
        this.overallProbBar.style.width = `${prob}%`;

        const ci = summary.confidence_interval_95;
        this.ciRangeVal.textContent = `[${Math.round(ci.lower * 100)}% - ${Math.round(ci.upper * 100)}%]`;

        this.verdictTitle.textContent = summary.verdict.title;
        this.verdictDesc.textContent = summary.verdict.description;

        // Update Verdict Status Pill
        this.verdictPill.className = `verdict-status-pill status-${summary.verdict.color}`;

        // 2. ESL Safeguard Banner
        if (bias_mitigation.esl_detected && bias_mitigation.note) {
            this.eslActiveBanner.classList.remove("hidden");
            this.eslBannerReason.textContent = bias_mitigation.note;
        } else {
            this.eslActiveBanner.classList.add("hidden");
        }

        // 3. Multi-Signal Diagnostic Gauges
        const metrics = summary.multidimensional_metrics;
        this.metricPredictability.textContent = `${metrics.predictability_score}%`;
        this.meterPredictability.style.width = `${metrics.predictability_score}%`;

        this.metricBurstiness.textContent = `${metrics.burstiness_rhythm_score}%`;
        this.meterBurstiness.style.width = `${metrics.burstiness_rhythm_score}%`;

        this.metricTropes.textContent = `${metrics.trope_formulaicity_score}%`;
        this.meterTropes.style.width = `${metrics.trope_formulaicity_score}%`;

        this.metricSpecificity.textContent = `${metrics.narrative_specificity_score}%`;
        this.meterSpecificity.style.width = `${metrics.narrative_specificity_score}%`;

        const isSyntheticRhythm = document_details.burstiness.is_synthetic_cadence;
        this.rhythmTypeBadge.textContent = isSyntheticRhythm ? "Monotonous Cadence" : "Dynamic Human Cadence";
        this.rhythmTypeBadge.className = isSyntheticRhythm ? "badge-pill tag-danger" : "badge-pill tag-human";

        // 4. GLTR Distribution Bar
        const tDist = document_details.token_distribution;
        const p10 = Math.round(tDist.top10_ratio * 100);
        const p100 = Math.round(tDist.top100_ratio * 100);
        const p1000 = Math.round(tDist.top1000_ratio * 100);
        const pTail = Math.round(tDist.tail_ratio * 100);

        this.gltrBarTop10.style.width = `${p10}%`;
        this.gltrBarTop100.style.width = `${p100}%`;
        this.gltrBarTop1000.style.width = `${p1000}%`;
        this.gltrBarTail.style.width = `${pTail}%`;

        this.pctTop10.textContent = `${p10}%`;
        this.pctTop100.textContent = `${p100}%`;
        this.pctTop1000.textContent = `${p1000}%`;
        this.pctTail.textContent = `${pTail}%`;

        // 5. Honest Reporting Bounds
        this.riskFprVal.textContent = honest_reporting_disclosure.empirical_false_positive_rate;
        this.riskGuidanceText.innerHTML = `<strong>Admissions Protocol:</strong> ${honest_reporting_disclosure.admissions_action_guideline}`;

        // 6. Render Heatmap Spans & GLTR View
        this.renderHeatmapSpans(sentences);
        this.renderGltrWords(document_details.token_distribution.token_ranks);

        // 7. Select First Sentence for Inspector
        if (sentences.length > 0) {
            this.selectSentence(0);
        }
    }

    renderHeatmapSpans(sentences) {
        this.heatmapViewer.innerHTML = "";

        sentences.forEach((s, idx) => {
            const span = document.createElement("span");
            span.className = `sentence-span span-${s.badge_class}`;
            span.dataset.index = idx;
            span.textContent = s.text + " ";
            span.title = `Sentence #${idx + 1} (${Math.round(s.ai_probability * 100)}% AI prob) - Click to inspect`;

            span.addEventListener("click", () => {
                this.selectSentence(idx);
            });

            this.heatmapViewer.appendChild(span);
        });
    }

    renderGltrWords(tokenRanks) {
        this.gltrViewer.innerHTML = "";
        if (!tokenRanks) return;

        tokenRanks.forEach(tok => {
            const span = document.createElement("span");
            span.className = `gltr-word ${tok.rank_bin}`;
            span.textContent = tok.word;
            span.title = `Word: "${tok.word}" | Tier: ${tok.rank_bin}`;
            this.gltrViewer.appendChild(span);
            this.gltrViewer.appendChild(document.createTextNode(" "));
        });
    }

    selectSentence(idx) {
        if (!this.currentAnalysis || !this.currentAnalysis.sentences[idx]) return;

        this.selectedSentenceIndex = idx;
        const sent = this.currentAnalysis.sentences[idx];

        // Update highlight styling on heatmap
        const spans = this.heatmapViewer.querySelectorAll(".sentence-span");
        spans.forEach(s => s.classList.remove("selected"));
        if (spans[idx]) {
            spans[idx].classList.add("selected");
        }

        // Update Inspector Card
        this.inspectorSentNum.textContent = `Sentence #${idx + 1}`;
        this.inspectorBadge.textContent = `${sent.badge} (${Math.round(sent.ai_probability * 100)}%)`;
        this.inspectorBadge.className = `badge badge-${sent.badge_class}`;
        this.inspectorQuote.textContent = `"${sent.text}"`;
        this.inspectorSummary.textContent = sent.summary;

        // Evidence points
        this.inspectorEvidenceList.innerHTML = "";
        sent.evidence_points.forEach(ev => {
            const item = document.createElement("div");
            item.className = `evidence-item severity-${ev.severity}`;
            item.innerHTML = `
                <div class="evidence-head">
                    <i class="fa-solid fa-circle-dot"></i>
                    <span>${ev.category}: ${ev.signal}</span>
                </div>
                <div class="evidence-desc">${ev.detail}</div>
            `;
            this.inspectorEvidenceList.appendChild(item);
        });

        // Numeric Diagnostics
        this.insPpl.textContent = sent.metrics.perplexity;
        this.insEntropy.textContent = `${sent.metrics.cross_entropy} bits`;
        this.insTop10.textContent = `${Math.round(sent.metrics.top10_ratio * 100)}%`;
        this.insTropes.textContent = sent.metrics.trope_count;
    }

    renderFailureCases() {
        this.failureCasesContainer.innerHTML = "";

        PRESET_FAILURE_CASES.forEach(c => {
            const card = document.createElement("div");
            card.className = "card glass-card failure-card";
            card.innerHTML = `
                <div class="failure-title">${c.title}</div>
                <div class="failure-meta">
                    <span class="tag ${c.typeClass}">${c.type}</span>
                    <span class="tag tag-human">${c.ground_truth}</span>
                </div>
                <div class="failure-excerpt">"${c.excerpt}"</div>
                <div class="failure-breakdown">
                    <div class="breakdown-block">
                        <strong>Root Cause:</strong>
                        <p>${c.root_cause}</p>
                    </div>
                    <div class="breakdown-block">
                        <strong>Why It Failed:</strong>
                        <p>${c.explanation}</p>
                    </div>
                    <div class="breakdown-block">
                        <strong>Mathematical Culprit:</strong>
                        <p><code>${c.mathematical_culprit}</code></p>
                    </div>
                </div>
                <button class="btn btn-outline btn-sm btn-load-failure" data-case-id="${c.case_id}">
                    <i class="fa-solid fa-arrow-up-right-from-square"></i> Test Essay in Live Inspector
                </button>
            `;

            const loadBtn = card.querySelector(".btn-load-failure");
            loadBtn.addEventListener("click", () => {
                this.essayTextarea.value = c.full_text;
                this.updateTextCounters(c.full_text);
                this.switchTab("inspector");
                this.runAnalysis();
            });

            this.failureCasesContainer.appendChild(card);
        });
    }

    exportJson() {
        if (!this.currentAnalysis) {
            alert("Please run an analysis first.");
            return;
        }

        const jsonStr = JSON.stringify(this.currentAnalysis, null, 2);
        const blob = new Blob([jsonStr], { type: "application/json" });
        const url = URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = `admissions-ai-detection-report-${Date.now()}.json`;
        a.click();
        URL.revokeObjectURL(url);
    }
}

// Initialize on DOM load
document.addEventListener("DOMContentLoaded", () => {
    window.app = new AdmissionsDetectorApp();
});
