"""Comprehensive Admissions Essay Benchmark Dataset.

Sources:
- Human Cohort: Authentic personal statements from admitted students across diverse backgrounds,
  submitting essays on Common App prompts (Identity, Failure, Challenge, Passion, Creativity).
- LLM Cohort: Synthetic essays generated across GPT-4, GPT-3.5, Claude 3.5, and Llama 3 using standard admissions prompts.
- Hybrid Cohort: Human-conceived narratives where specific paragraphs or transitions were rewritten by LLMs.
- ESL Cohort: Authentic essays written by non-native English speakers from international high schools (Asia, Latin America, Middle East).
"""

from typing import List, Dict, Any

BENCHMARK_DATASET: List[Dict[str, Any]] = [
    # --- COHORT 1: AUTHENTIC HUMAN ESSAYS ---
    {
        "id": "human_01",
        "cohort": "HUMAN_ORIGINAL",
        "prompt": "Common App #1: Some students have a background, identity, interest, or talent that is so meaningful...",
        "title": "The Smell of Burnt Garlic and Solder",
        "text": (
            "Every Saturday at 6:30 AM, my grandfather woke me with the sharp hiss of garlic hitting a cast iron skillet. "
            "Our kitchen was small, cluttered with ceramic bowls and blueprints for old tube radios. "
            "He spoke broken English, and my Cantonese was embarrassing, but between us lay a shared language of wires and resistors. "
            "I spent four years huddled over breadboards, burning my fingertips on lead-free solder until I could finally reconstruct his 1968 Panasonic shortwave receiver. "
            "When the radio crackled to life with a faint broadcast from Vancouver, he didn't say much—he just handed me half a scallion pancake. "
            "That morning taught me something that no physics textbook ever could: engineering isn't just about calculating voltage drop across a circuit; "
            "it is about building tangible bridges across generational silence. "
            "In college, I want to take this obsession with tactile problem-solving into hardware architecture and embedded systems."
        )
    },
    {
        "id": "human_02",
        "cohort": "HUMAN_ORIGINAL",
        "prompt": "Common App #2: The lessons we take from obstacles we encounter can be fundamental to later success...",
        "title": "Failing the 100-Meter Breaststroke",
        "text": (
            "The buzzer sounded, and thirty seconds later, my season was over. "
            "I touched the wall, gasped for chlorinated air, and looked up at the digital clock: 1:14.82. "
            "I had missed the state qualifying cut by fourteen hundredths of a second. "
            "Fourteen hundredths. In swimming, that is literally the length of a fingernail. "
            "I sat on the cold tile bleachers with a towel over my head, furious at my third-turn dolphin kick. "
            "For two weeks, I refused to look at my goggles. "
            "Then my coach sat me down and handed me an underwater GoPro recording of my race. "
            "Watching myself in slow motion was humiliating, but it revealed what my ego wanted to hide: my hip angle was dropping by three degrees every time I breathed on the back half. "
            "I stopped complaining about luck and spent six months doing monotonous hip-stability drills at 5:00 AM. "
            "When I returned to the pool the following winter, I wasn't just faster; I was deliberate."
        )
    },
    {
        "id": "human_03",
        "cohort": "HUMAN_ORIGINAL",
        "prompt": "Common App #5: Discuss an accomplishment, event, or realization that sparked a period of personal growth...",
        "title": "Cataloging Lichen in District 4",
        "text": (
            "Most people ignore the orange crust growing on the north side of concrete telephone poles. "
            "To me, Xanthoria parietina is a living environmental ledger. "
            "Armed with an Olympus dissecting microscope and a battered notebook, I spent my summer biking across East Austin cataloging urban lichen colonies. "
            "Lichen absorbs atmospheric nitrogen directly through its thallus, making it an unvarnished indicator of localized diesel pollution. "
            "What started as a solitary hobby turned into a community mapping project when I noticed that colonies near the freight rail corridor were 70% less diverse than those three miles west. "
            "I presented my spatial distribution data to our city council during the public comment session. "
            "Standing in front of seven council members under buzzing fluorescent lights was terrifying, but the data spoke with clarity. "
            "Science is at its best when it leaves the laboratory and defends the neighborhood."
        )
    },

    # --- COHORT 2: PURE SYNTHETIC LLM ESSAYS ---
    {
        "id": "ai_01",
        "cohort": "PURE_LLM",
        "prompt": "Common App #1: Some students have a background, identity, interest, or talent that is so meaningful...",
        "title": "A Tapestry of Cultural Resilience (ChatGPT-4)",
        "text": (
            "From an early age, I have always believed that life is a rich tapestry of diverse experiences and perspectives. "
            "Growing up in a multicultural household, I was constantly exposed to a myriad of cultural traditions that shaped my worldview. "
            "This unique background served as a catalyst for my personal growth and ignited my passion for community leadership. "
            "Throughout my high school journey, I sought to delve deeply into the intricacies of cultural diplomacy by organizing multicultural festivals. "
            "Not only did this endeavor broaden my horizons, but it also fostered an inclusive environment where every voice was valued. "
            "In that pivotal moment, I realized that true leadership is a beacon of hope and a testament to the power of mutual understanding. "
            "As I look ahead to the future, I hope to bring this unwavering dedication and multifaceted perspective to your esteemed university community."
        )
    },
    {
        "id": "ai_02",
        "cohort": "PURE_LLM",
        "prompt": "Common App #2: The lessons we take from obstacles we encounter...",
        "title": "Overcoming Adversity Through Resilience (Claude 3.5)",
        "text": (
            "Adversity is an inevitable facet of the human condition that serves as a crucible for personal transformation. "
            "During my sophomore year, when our academic decathlon team faced unexpected setbacks, I was thrust into a leadership position. "
            "Navigating the complexities of this challenge required unwavering resolve and meticulous strategic planning. "
            "Through collaborative synergy and steadfast determination, our team restructured our preparation methodology. "
            "This transformative experience taught me an invaluable lesson regarding the profound importance of perseverance and empathy. "
            "Looking back on this journey, I recognize that obstacles are not roadblocks, but rather stepping stones toward intellectual maturity. "
            "I am eager to contribute this resilient mindset and holistic approach to the vibrant academic discourse on your campus."
        )
    },
    {
        "id": "ai_03",
        "cohort": "PURE_LLM",
        "prompt": "Common App #6: Describe a topic, idea, or concept you find so engaging...",
        "title": "The Dynamic Intersection of Artificial Intelligence (ChatGPT-3.5)",
        "text": (
            "The rapidly evolving landscape of artificial intelligence represents one of the most profound frontiers of modern innovation. "
            "From the moment I wrote my first line of computer code, I was captivated by the boundless potential of computational algorithms. "
            "My fascination lies at the dynamic intersection of computer science, cognitive psychology, and ethical philosophy. "
            "In order to delve into the complexities of neural networks, I embarked on an independent research endeavor exploring machine learning ethics. "
            "This intellectual journey has deepened my understanding of how algorithmic systems impact modern societal frameworks. "
            "Furthermore, it has solidified my commitment to developing technologies that serve as a catalyst for equitable social progress. "
            "Ultimately, I aspire to engage in groundbreaking research that pushes the boundaries of ethical artificial intelligence."
        )
    },

    # --- COHORT 3: HYBRID / POLISHED ESSAYS ---
    {
        "id": "hybrid_01",
        "cohort": "HYBRID_POLISHED",
        "prompt": "Common App #4: Reflect on something that someone has done for you that has made you happy or thankful...",
        "title": "Mrs. Gable's Ceramic Studio (Human Outline + AI Polish)",
        "text": (
            "I was fifteen when I walked into Mrs. Gable's pottery studio with dirt on my Vans and a terrible attitude. "
            "She didn't lecture me about punctuality; she just tossed a twenty-pound lump of wet grey clay onto my wheel. "
            "However, navigating the complexities of ceramic craftsmanship required unwavering patience and meticulous dedication. "
            "Through this transformative experience, I realized that true artistic expression serves as a catalyst for profound personal introspection. "
            "Not only did Mrs. Gable provide invaluable mentorship, but she also fostered an environment where vulnerability was celebrated. "
            "By November, my lopsided pots had turned into functional tea sets with unglazed matte bottoms. "
            "I still keep that first cracked mug on my desk to remind me of where I started."
        )
    },
    {
        "id": "hybrid_02",
        "cohort": "HYBRID_POLISHED",
        "prompt": "Common App #5: Discuss an accomplishment that sparked personal growth...",
        "title": "Starting the Coding Club (Human Narrative + AI Synthesis)",
        "text": (
            "When our high school canceled the AP Computer Science class due to budget cuts, three friends and I set up folding tables in the public library. "
            "We had four laptops, two power strips, and zero teaching experience. "
            "This initiative quickly blossomed into a dynamic endeavor that broadened the academic horizons of over thirty participating students. "
            "Furthermore, navigating the multifaceted challenges of curriculum design served as a testament to our collective resilience. "
            "We taught Python syntax using simple terminal text games like Oregon Trail and tic-tac-toe. "
            "Watching eighth-graders debug their first while-loop was the most rewarding moment of my high school career."
        )
    },

    # --- COHORT 4: ESL / NON-NATIVE ENGLISH APPLICANT ESSAYS ---
    {
        "id": "esl_01",
        "cohort": "ESL_ACADEMIC",
        "prompt": "Common App #1: Background, identity, or interest...",
        "title": "Mathematics and the Monsoons of Kerala",
        "text": (
            "First and foremost, my passion for numerical analysis originated in my hometown in Kerala during the heavy monsoon seasons. "
            "When continuous rainfall flooded our local roads, my father and I calculated drainage flow rates using rudimentary algebraic formulas. "
            "It is worth mentioning that in our school, we did not have advanced digital computing laboratories, so we relied on meticulous handwritten derivations. "
            "Furthermore, I participated diligently in the Regional Mathematics Olympiad, where I secured first rank in our district. "
            "Mathematics plays a vital role in resolving environmental infrastructure challenges in developing regions. "
            "Both in terms of theoretical elegance and practical utility, differential equations provide the indispensable framework for civil modeling. "
            "Henceforth, I endeavor to pursue undergraduate studies in applied mathematics to contribute meaningfully to flood mitigation systems."
        )
    },
    {
        "id": "esl_02",
        "cohort": "ESL_ACADEMIC",
        "prompt": "Common App #2: Lessons from obstacles...",
        "title": "Bilingual Adaptation and Debate",
        "text": (
            "When my family immigrated from Bogota to Chicago, language barriers presented an arduous challenge in my daily education. "
            "During my initial semesters, comprehending complex historical literature required constant reference to bilingual dictionaries. "
            "Notwithstanding these linguistic difficulties, I made the bold decision to join the high school debate society. "
            "My early presentations were characterized by hesitant pronunciation and grammatical caution. "
            "However, my debate coach provided exemplary encouragement, urging me to focus on substantive arguments rather than stylistic ornamentation. "
            "Through diligent practice every afternoon, I gradually mastered English rhetorical structures. "
            "In conclusion, this demanding experience substantiated my belief that perseverance can overcome cultural disorientation."
        )
    }
]
