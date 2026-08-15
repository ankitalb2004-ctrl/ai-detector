/**
 * API Client for Admissions AI Detector
 */

class DetectorAPI {
    constructor(baseUrl = "") {
        this.baseUrl = baseUrl;
    }

    async analyzeEssay(text) {
        try {
            const response = await fetch(`${this.baseUrl}/api/analyze`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ text: text })
            });

            if (!response.ok) {
                const errData = await response.json().catch(() => ({}));
                throw new Error(errData.detail || `Server returned error ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error("API Call Error:", error);
            throw error;
        }
    }

    async getPresets() {
        try {
            const response = await fetch(`${this.baseUrl}/api/presets`);
            if (!response.ok) throw new Error("Failed to fetch presets");
            return await response.json();
        } catch (e) {
            console.warn("Using local presets fallback", e);
            return { presets: PRESET_ESSAYS };
        }
    }

    async getFailureCases() {
        try {
            const response = await fetch(`${this.baseUrl}/api/failure-cases`);
            if (!response.ok) throw new Error("Failed to fetch failure cases");
            return await response.json();
        } catch (e) {
            console.warn("Using local failure cases fallback", e);
            return { failure_cases: PRESET_FAILURE_CASES };
        }
    }
}

window.detectorApi = new DetectorAPI();
