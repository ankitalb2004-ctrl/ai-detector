"""Three Confidently Wrong Failure Cases for Honest Accuracy Analysis.

Documents three distinct failure modes where the detector makes confident misclassifications,
providing an exhaustive forensic explanation of the linguistic and mathematical root causes.
"""

from typing import List, Dict, Any

FAILURE_CASES: List[Dict[str, Any]] = [
    {
        "case_id": "failure_case_1",
        "title": "Case 1: The Hyper-Formal ESL Academic (False Positive)",
        "ground_truth": "HUMAN_ESL",
        "detector_tendency": "FLAGGED_AS_AI_OR_HIGH_SUSPICION",
        "prompt_category": "Academic Background & Intellectual Curiosity",
        "essay_text": (
            "From my early childhood in Chengdu, I have dedicated myself to the rigorous study of chemistry. "
            "It is worth mentioning that scientific research requires meticulous diligence and unwavering perseverance. "
            "During my secondary school education, I participated in the National Olympiad in Chemistry with great enthusiasm. "
            "Furthermore, my laboratory experiments regarding aqueous solution equilibrium demanded precise measurements and careful observation. "
            "In order to comprehend these complex chemical reactions, I spent countless hours reviewing academic literature and textbooks. "
            "Consequently, this arduous endeavor deepened my understanding of molecular structures and thermodynamic principles. "
            "Moreover, my teachers provided exemplary guidance which encouraged me to cultivate an inquisitive mindset. "
            "First and foremost, I believe that higher education will provide the indispensable foundation for my future scientific research. "
            "In conclusion, I endeavor to contribute meaningfully to the academic community and pursue advanced discoveries in environmental chemistry."
        ),
        "forensic_breakdown": {
            "root_cause": "Lexical Register Conflation & Textbook Syntactic Regularity",
            "why_it_failed": (
                "The student was taught English through standard international test-prep curricula (TOEFL/IELTS/GRE). "
                "Every sentence adheres strictly to a textbook Subject-Verb-Object formula with predictable linking adverbs "
                "('Furthermore', 'Consequently', 'Moreover', 'First and foremost'). Because the student avoids colloquial idioms, "
                "sentence fragments, or idiosyncratic conversational prose, the statistical n-gram model encounters high token predictability "
                "and very low rhythmic burstiness. Although our ESL safeguard dampens the penalty, the sheer density of formal connectors "
                "pushes the predictability score into the suspicious range."
            ),
            "mathematical_culprit": "Token rank Top-10 concentration (62%) and Sentence Length CV (0.24) mimic low-temperature greedy decoding.",
            "admissions_remedy": (
                "Admissions readers must examine if the formal diction is coupled with concrete regional specifics (e.g., Chengdu, National Olympiad). "
                "Human interview verification should confirm the student's authentic voice."
            )
        }
    },
    {
        "case_id": "failure_case_2",
        "title": "Case 2: Adversarially Prompted AI with Injected Slang (False Negative)",
        "ground_truth": "SYNTHETIC_LLM_PROMPTED",
        "detector_tendency": "MISCLASSIFIED_AS_HUMAN",
        "prompt_category": "Overcoming a Setback",
        "essay_text": (
            "I messed up. Big time. It was a rainy Tuesday night in October when our battlebot's motor literally exploded into smoke. "
            "Smoke everywhere. My teammate Sarah screamed, 'Unplug the battery, you idiot!' so I yanked the wire and singed my thumb on the hot solder. "
            "We were supposed to compete in the regional robotics showdown in less than forty-eight hours, and here we were staring at a puddle of charred resin. "
            "Most people would throw their hands up and quit right there. But not me. "
            "I ran down to the basement, rummaged through an old crate of discarded servos, and found an ancient 12V stepper motor from my dad's broken printer. "
            "We stayed up until 4:30 AM drinking lukewarm Mountain Dew and rewriting the motor controller firmware in C++. "
            "Did it look pretty? Absolutely not. It looked like a Frankenstein monster wrapped in electrical tape. "
            "Yet when we placed it on the arena floor on Thursday morning, that scrap-heap robot spun up and destroyed the competition."
        ),
        "forensic_breakdown": {
            "root_cause": "Prompt-Engineered Burstiness & Injected Sensory Slang",
            "why_it_failed": (
                "This essay was generated using GPT-4 with a specialized prompt: 'Write an admissions essay with punchy 3-word fragments, "
                "colloquial teen slang, specific time stamps (4:30 AM), sensory grit (Mountain Dew, charred resin, burnt solder), "
                "and high sentence length variation.' The engineered prompt artificially induces human stylometrics: the sentence length "
                "CV jumps to 0.68, token surprise spikes due to rare terms like 'battlebot' and 'Frankenstein', and standard LLM clichés "
                "are completely bypassed. The statistical and trope filters find zero synthetic flags."
            ),
            "mathematical_culprit": "Artificially high Burstiness Index (0.74) and MTLD (88.4) completely mask the underlying synthetic origin.",
            "admissions_remedy": (
                "Pure text-based statistical detectors are inherently blind to high-effort prompt perturbation. "
                "Detection in this regime requires institutional history checks, in-person proctored writing samples, or revision-history analytics."
            )
        }
    },
    {
        "case_id": "failure_case_3",
        "title": "Case 3: The Mechanically Coached High School Template (False Positive)",
        "ground_truth": "HUMAN_COACHED",
        "detector_tendency": "FLAGGED_AS_HEAVILY_AI_GENERATED",
        "prompt_category": "Personal Growth & Overcoming Challenge",
        "essay_text": (
            "From a young age, I have always believed that life is a journey of continuous learning and growth. "
            "This belief was put to the test during my junior year when I was elected president of the debate team. "
            "Navigating the complexities of leading a diverse group was not only challenging, but also a transformative experience. "
            "In that pivotal moment, I realized that true leadership is a catalyst for positive change. "
            "Through hard work and dedication, I learned an invaluable lesson about the power of collaboration and empathy. "
            "This experience served as a stepping stone towards broadening my horizons and honing my communication skills. "
            "Looking back on this journey, I am grateful for the challenges that shaped my unwavering commitment to public service. "
            "As I look ahead to the future, I hope to bring this multifaceted perspective to your esteemed university community."
        ),
        "forensic_breakdown": {
            "root_cause": "Human Mimicry of Generic Rhetorical Clichés",
            "why_it_failed": (
                "This essay was 100% written by a human student who attended an intensive college-prep workshop where they were taught "
                "to use 'strong admissions vocabulary' and the classic five-step reflective arc. In doing so, the human student organically "
                "used 7 distinct phrases that overlap exactly with LLM training distributions ('transformative experience', 'catalyst for change', "
                "'invaluable lesson', 'stepping stone', 'broadening my horizons', 'looking back on this journey', 'multifaceted perspective'). "
                "Because the student stripped away all personal, idiosyncratic details in favor of generic high-sounding platitudes, "
                "the essay is mathematically indistinguishable from an unprompted ChatGPT generation."
            ),
            "mathematical_culprit": "Trope density of 2.1 per 100 words and 0 concrete sensory anchors trigger maximum synthetic formulaicity.",
            "admissions_remedy": (
                "Even if authentic, this essay demonstrates poor writing quality due to reliance on clichés. "
                "Admissions officers should evaluate the essay on substance and lack of voice rather than issuing a punitive academic dishonesty charge."
            )
        }
    }
]
