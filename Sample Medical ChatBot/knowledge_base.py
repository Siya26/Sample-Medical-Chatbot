"""
Sample knowledge base for the RAG demo.
"""

KNOWLEDGE_BASE = [
    {
        "id": "vac-01",
        "title": "How vaccines work",
        "text": (
            "Vaccines train the immune system by exposing it to a harmless piece "
            "or weakened version of a pathogen. This teaches the body to recognize "
            "the real pathogen later and produce antibodies faster, often before "
            "symptoms develop. This is why vaccinated people who do get infected "
            "typically have milder illness."
        ),
    },
    {
        "id": "vac-02",
        "title": "Herd immunity",
        "text": (
            "When enough people in a population are immune to a disease, either "
            "through vaccination or prior infection, the pathogen struggles to "
            "find new hosts. This indirectly protects people who cannot be "
            "vaccinated, such as newborns or those with weakened immune systems, "
            "by reducing overall circulation of the disease."
        ),
    },
    {
        "id": "abx-01",
        "title": "Why antibiotics don't work on colds",
        "text": (
            "The common cold is caused by viruses, and antibiotics only kill "
            "bacteria, not viruses. Taking antibiotics for a viral infection does "
            "nothing to speed recovery and contributes to antibiotic resistance, "
            "where bacteria evolve to survive drugs that once killed them."
        ),
    },
    {
        "id": "abx-02",
        "title": "Antibiotic resistance",
        "text": (
            "Antibiotic resistance develops when bacteria are repeatedly exposed "
            "to antibiotics and the surviving bacteria pass on resistance traits. "
            "Overuse and misuse of antibiotics, including not finishing a "
            "prescribed course, accelerates this process, making some infections "
            "harder to treat over time."
        ),
    },
    {
        "id": "cold-01",
        "title": "Cold vs. flu symptoms",
        "text": (
            "Colds tend to develop gradually, with a runny nose, sore throat, and "
            "mild fatigue. The flu usually comes on suddenly, with high fever, "
            "body aches, and pronounced exhaustion. Flu symptoms are generally "
            "more intense, though both are caused by different families of "
            "viruses."
        ),
    },
    {
        "id": "bp-01",
        "title": "Blood pressure basics",
        "text": (
            "Blood pressure is measured as two numbers: systolic, the pressure "
            "when the heart beats, and diastolic, the pressure between beats. It "
            "rises and falls naturally throughout the day depending on activity, "
            "stress, and hydration, which is why single readings can vary from a "
            "longer-term average."
        ),
    },
    {
        "id": "bp-02",
        "title": "Lifestyle factors and blood pressure",
        "text": (
            "Regular physical activity, reduced sodium intake, and consistent "
            "sleep are commonly associated with healthier blood pressure over "
            "time. Chronic stress and poor sleep are linked to sustained "
            "increases, since both trigger stress hormones that constrict blood "
            "vessels."
        ),
    },
    {
        "id": "sleep-01",
        "title": "Why sleep matters",
        "text": (
            "During deep sleep, the body repairs tissue, consolidates memory, "
            "and regulates hormones including those tied to appetite and "
            "stress. Consistently short sleep is associated with weakened "
            "immune response, making people more susceptible to common "
            "infections like colds."
        ),
    },
    {
        "id": "wound-01",
        "title": "Basic wound care",
        "text": (
            "For minor cuts, cleaning the wound with clean water and covering it "
            "with a sterile bandage helps prevent infection. Keeping a wound "
            "slightly moist, rather than letting it dry out and scab heavily, "
            "has been shown to support faster healing with less scarring."
        ),
    },
    {
        "id": "hyd-01",
        "title": "Hydration and illness",
        "text": (
            "Fluids help thin mucus, making it easier for the body to clear "
            "congestion during a cold or flu, and prevent the dehydration that "
            "fever and sweating can cause. Water, broths, and diluted juices are "
            "commonly recommended over caffeinated or sugary drinks."
        ),
    },
]
