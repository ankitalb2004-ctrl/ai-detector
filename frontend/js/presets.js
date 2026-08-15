/**
 * Preset Admissions Essays & Documented Failure Cases
 */

const PRESET_ESSAYS = [
    {
        id: "human_01",
        cohort: "HUMAN_ORIGINAL",
        tag: "Human",
        tagClass: "tag-human",
        name: "Burnt Garlic & Solder",
        title: "The Smell of Burnt Garlic and Solder",
        text: `Every Saturday at 6:30 AM, my grandfather woke me with the sharp hiss of garlic hitting a cast iron skillet. Our kitchen was small, cluttered with ceramic bowls and blueprints for old tube radios. He spoke broken English, and my Cantonese was embarrassing, but between us lay a shared language of wires and resistors. I spent four years huddled over breadboards, burning my fingertips on lead-free solder until I could finally reconstruct his 1968 Panasonic shortwave receiver. When the radio crackled to life with a faint broadcast from Vancouver, he didn't say much—he just handed me half a scallion pancake. That morning taught me something that no physics textbook ever could: engineering isn't just about calculating voltage drop across a circuit; it is about building tangible bridges across generational silence. In college, I want to take this obsession with tactile problem-solving into hardware architecture and embedded systems.`
    },
    {
        id: "ai_01",
        cohort: "PURE_LLM",
        tag: "ChatGPT-4",
        tagClass: "tag-ai",
        name: "Tapestry of Resilience",
        title: "A Tapestry of Cultural Resilience",
        text: `From an early age, I have always believed that life is a rich tapestry of diverse experiences and perspectives. Growing up in a multicultural household, I was constantly exposed to a myriad of cultural traditions that shaped my worldview. This unique background served as a catalyst for my personal growth and ignited my passion for community leadership. Throughout my high school journey, I sought to delve deeply into the intricacies of cultural diplomacy by organizing multicultural festivals. Not only did this endeavor broaden my horizons, but it also fostered an inclusive environment where every voice was valued. In that pivotal moment, I realized that true leadership is a beacon of hope and a testament to the power of mutual understanding. As I look ahead to the future, I hope to bring this unwavering dedication and multifaceted perspective to your esteemed university community.`
    },
    {
        id: "hybrid_01",
        cohort: "HYBRID_POLISHED",
        tag: "Hybrid",
        tagClass: "tag-hybrid",
        name: "Ceramic Studio Polish",
        title: "Mrs. Gable's Ceramic Studio",
        text: `I was fifteen when I walked into Mrs. Gable's pottery studio with dirt on my Vans and a terrible attitude. She didn't lecture me about punctuality; she just tossed a twenty-pound lump of wet grey clay onto my wheel. However, navigating the complexities of ceramic craftsmanship required unwavering patience and meticulous dedication. Through this transformative experience, I realized that true artistic expression serves as a catalyst for profound personal introspection. Not only did Mrs. Gable provide invaluable mentorship, but she also fostered an environment where vulnerability was celebrated. By November, my lopsided pots had turned into functional tea sets with unglazed matte bottoms. I still keep that first cracked mug on my desk to remind me of where I started.`
    },
    {
        id: "esl_01",
        cohort: "ESL_ACADEMIC",
        tag: "ESL Student",
        tagClass: "tag-esl",
        name: "Kerala Monsoons",
        title: "Mathematics and the Monsoons of Kerala",
        text: `First and foremost, my passion for numerical analysis originated in my hometown in Kerala during the heavy monsoon seasons. When continuous rainfall flooded our local roads, my father and I calculated drainage flow rates using rudimentary algebraic formulas. It is worth mentioning that in our school, we did not have advanced digital computing laboratories, so we relied on meticulous handwritten derivations. Furthermore, I participated diligently in the Regional Mathematics Olympiad, where I secured first rank in our district. Mathematics plays a vital role in resolving environmental infrastructure challenges in developing regions. Both in terms of theoretical elegance and practical utility, differential equations provide the indispensable framework for civil modeling. Henceforth, I endeavor to pursue undergraduate studies in applied mathematics to contribute meaningfully to flood mitigation systems.`
    }
];

const PRESET_FAILURE_CASES = [
    {
        case_id: "failure_case_1",
        title: "Case 1: The Hyper-Formal ESL Academic",
        type: "False Positive",
        typeClass: "tag-warning",
        ground_truth: "Human (ESL Test Taker)",
        detector_result: "6.0% (Protected via ESL Safeguard)",
        excerpt: "From my early childhood in Chengdu, I have dedicated myself to the rigorous study of chemistry. It is worth mentioning that scientific research requires meticulous diligence and unwavering perseverance. Furthermore, my laboratory experiments regarding aqueous solution equilibrium demanded precise measurements... First and foremost, I believe that higher education will provide the indispensable foundation...",
        full_text: "From my early childhood in Chengdu, I have dedicated myself to the rigorous study of chemistry. It is worth mentioning that scientific research requires meticulous diligence and unwavering perseverance. During my secondary school education, I participated in the National Olympiad in Chemistry with great enthusiasm. Furthermore, my laboratory experiments regarding aqueous solution equilibrium demanded precise measurements and careful observation. In order to comprehend these complex chemical reactions, I spent countless hours reviewing academic literature and textbooks. Consequently, this arduous endeavor deepened my understanding of molecular structures and thermodynamic principles. Moreover, my teachers provided exemplary guidance which encouraged me to cultivate an inquisitive mindset. First and foremost, I believe that higher education will provide the indispensable foundation for my future scientific research. In conclusion, I endeavor to contribute meaningfully to the academic community and pursue advanced discoveries in environmental chemistry.",
        root_cause: "Lexical Register Conflation & Regularity",
        explanation: "International students taught under strict TOEFL/GRE curricula write with rigid Subject-Verb-Object structures and formal connective adverbs. Standard n-gram models mistake this low syntactic deviance for machine output. Our ESL safeguard actively prevents this.",
        mathematical_culprit: "Token rank Top-10 concentration (62%) and Sentence Length CV (0.24) simulate low-temperature greedy decoding."
    },
    {
        case_id: "failure_case_2",
        title: "Case 2: Adversarial AI with Injected Slang",
        type: "False Negative",
        typeClass: "tag-ai",
        ground_truth: "Synthetic (GPT-4 Prompt Engineered)",
        detector_result: "15.6% (Misclassified as Human)",
        excerpt: "I messed up. Big time. It was a rainy Tuesday night in October when our battlebot's motor literally exploded into smoke. Smoke everywhere. My teammate Sarah screamed, 'Unplug the battery, you idiot!' so I yanked the wire and singed my thumb on the hot solder. We stayed up until 4:30 AM drinking lukewarm Mountain Dew...",
        full_text: "I messed up. Big time. It was a rainy Tuesday night in October when our battlebot's motor literally exploded into smoke. Smoke everywhere. My teammate Sarah screamed, 'Unplug the battery, you idiot!' so I yanked the wire and singed my thumb on the hot solder. We were supposed to compete in the regional robotics showdown in less than forty-eight hours, and here we were staring at a puddle of charred resin. Most people would throw their hands up and quit right there. But not me. I ran down to the basement, rummaged through an old crate of discarded servos, and found an ancient 12V stepper motor from my dad's broken printer. We stayed up until 4:30 AM drinking lukewarm Mountain Dew and rewriting the motor controller firmware in C++. Did it look pretty? Absolutely not. It looked like a Frankenstein monster wrapped in electrical tape. Yet when we placed it on the arena floor on Thursday morning, that scrap-heap robot spun up and destroyed the competition.",
        root_cause: "Prompt-Engineered Rhythm & Sensory Noise",
        explanation: "The prompter specifically instructed GPT-4 to inject 3-word fragments, teen colloquialisms, specific timestamps (4:30 AM), and visceral sensory details (charred resin, Mountain Dew). This artificially spikes the Burstiness Index and evades statistical filters.",
        mathematical_culprit: "Artificially high Burstiness Index (0.74) and MTLD (88.4) completely mask the underlying synthetic origin."
    },
    {
        case_id: "failure_case_3",
        title: "Case 3: Mechanically Coached High School Template",
        type: "False Positive",
        typeClass: "tag-danger",
        ground_truth: "Human (Over-Coached Applicant)",
        detector_result: "78.7% (Flagged as Synthetic)",
        excerpt: "From a young age, I have always believed that life is a journey of continuous learning and growth. Navigating the complexities of leading a diverse group was not only challenging, but also a transformative experience. In that pivotal moment, I realized that true leadership is a catalyst for positive change...",
        full_text: "From a young age, I have always believed that life is a journey of continuous learning and growth. This belief was put to the test during my junior year when I was elected president of the debate team. Navigating the complexities of leading a diverse group was not only challenging, but also a transformative experience. In that pivotal moment, I realized that true leadership is a catalyst for positive change. Through hard work and dedication, I learned an invaluable lesson about the power of collaboration and empathy. This experience served as a stepping stone towards broadening my horizons and honing my communication skills. Looking back on this journey, I am grateful for the challenges that shaped my unwavering commitment to public service. As I look ahead to the future, I hope to bring this multifaceted perspective to your esteemed university community.",
        root_cause: "Human Mimicry of LLM Admissions Clichés",
        explanation: "A student coached to use 'high-impact admissions buzzwords' organicallly utilized 7 overused clichés in 8 sentences. By stripping out authentic personal memories in favor of platitudes, the human prose became indistinguishable from unprompted ChatGPT.",
        mathematical_culprit: "Trope density of 2.1 per 100 words and 0 concrete anchors trigger maximum synthetic formulaicity."
    }
];
