import re
from PyPDF2 import PdfReader


# ============================================================
# SKILLS
# ============================================================

SKILLS = [
    "Python",
    "SQL",
    "Statistics",
    "Excel",
    "Power_BI",
    "Tableau",
    "Java",
    "C++",
    "JavaScript",
    "HTML_CSS",
    "Machine_Learning",
    "Data_Analysis",
    "Cloud",
    "Linux",
    "Git",
    "Communication",
    "Problem_Solving",
    "Business",
    "Creativity",
    "Project_Management",
    "Figma",
    "UI_UX",
    "Networking",
    "Cybersecurity",
    "Docker",
    "Kubernetes",
    "TensorFlow",
    "PyTorch",
    "Deep_Learning",
    "APIs"
]


# ============================================================
# KEYWORDS
# ============================================================

SKILL_KEYWORDS = {

    "Python": [
        "python",
        "python programming",
        "python development"
    ],

    "SQL": [
        "sql",
        "mysql",
        "postgresql",
        "oracle database"
    ],

    "Statistics": [
        "statistics",
        "statistical analysis",
        "probability",
        "statistical modeling"
    ],

    "Excel": [
        "excel",
        "microsoft excel",
        "ms excel"
    ],

    "Power_BI": [
        "power bi",
        "powerbi"
    ],

    "Tableau": [
        "tableau"
    ],

    "Java": [
        "java programming",
        "java development",
        "java developer"
    ],

    "C++": [
        "c++",
        "cpp"
    ],

    "JavaScript": [
        "javascript",
        "js"
    ],

    "HTML_CSS": [
        "html",
        "css",
        "html5",
        "css3"
    ],

    "Machine_Learning": [
        "machine learning",
        "machine-learning",
        "ml model",
        "predictive modeling"
    ],

    "Data_Analysis": [
        "data analysis",
        "data analytics",
        "data analyst",
        "data visualization",
        "data exploration"
    ],

    "Cloud": [
        "cloud computing",
        "cloud",
        "aws",
        "amazon web services",
        "azure",
        "microsoft azure",
        "google cloud",
        "gcp"
    ],

    "Linux": [
        "linux",
        "ubuntu",
        "unix"
    ],

    "Git": [
        "git",
        "github",
        "gitlab",
        "version control"
    ],

    "Communication": [
        "communication",
        "presentation",
        "public speaking",
        "team communication",
        "stakeholder communication"
    ],

    "Problem_Solving": [
        "problem solving",
        "problem-solving",
        "analytical thinking",
        "critical thinking"
    ],

    "Business": [
        "business",
        "business analysis",
        "business intelligence",
        "sales",
        "business strategy"
    ],

    "Creativity": [
        "creativity",
        "creative thinking",
        "creative"
    ],

    "Project_Management": [
        "project management",
        "agile",
        "scrum",
        "jira",
        "project planning"
    ],

    "Figma": [
        "figma"
    ],

    "UI_UX": [
        "ui/ux",
        "ui ux",
        "user experience",
        "user interface",
        "ux design",
        "ui design"
    ],

    "Networking": [
        "networking",
        "computer networks",
        "tcp/ip",
        "routing",
        "switching"
    ],

    "Cybersecurity": [
        "cybersecurity",
        "cyber security",
        "information security",
        "penetration testing",
        "ethical hacking"
    ],

    "Docker": [
        "docker",
        "docker containers",
        "containerization"
    ],

    "Kubernetes": [
        "kubernetes",
        "k8s"
    ],

    "TensorFlow": [
        "tensorflow"
    ],

    "PyTorch": [
        "pytorch"
    ],

    "Deep_Learning": [
        "deep learning",
        "neural networks",
        "cnn",
        "convolutional neural network",
        "rnn",
        "transformer"
    ],

    "APIs": [
        "api",
        "apis",
        "rest api",
        "restful api",
        "rest"
    ]
}


# ============================================================
# EXPERIENCE WORDS
# ============================================================

STRONG_WORDS = [
    "expert",
    "advanced",
    "production",
    "developed",
    "implemented",
    "designed",
    "built",
    "deployed",
    "led",
    "managed",
    "professional"
]


MEDIUM_WORDS = [
    "experienced",
    "worked",
    "used",
    "developed",
    "implemented",
    "project",
    "projects",
    "internship"
]


BEGINNER_WORDS = [
    "basic",
    "beginner",
    "familiar",
    "learning",
    "course",
    "studied",
    "understanding"
]


# ============================================================
# PDF TEXT EXTRACTION
# ============================================================

def extract_text_from_pdf(uploaded_file):

    reader = PdfReader(
        uploaded_file
    )

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:

            text += page_text + "\n"

    return text


# ============================================================
# NORMALIZE TEXT
# ============================================================

def normalize_text(text):

    text = text.lower()

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


# ============================================================
# FIND SKILL OCCURRENCES
# ============================================================

def find_skill_occurrences(
    text,
    keywords
):

    occurrences = 0

    for keyword in keywords:

        pattern = re.escape(
            keyword.lower()
        )

        matches = re.findall(
            pattern,
            text
        )

        occurrences += len(matches)

    return occurrences


# ============================================================
# CALCULATE SKILL STRENGTH
# ============================================================

def calculate_skill_strength(
    text,
    skill
):

    keywords = SKILL_KEYWORDS.get(
        skill,
        []
    )

    occurrences = find_skill_occurrences(
        text,
        keywords
    )

    if occurrences == 0:

        return 0


    # --------------------------------------------------------
    # Start with basic presence
    # --------------------------------------------------------

    score = 1


    # --------------------------------------------------------
    # More mentions = more evidence
    # --------------------------------------------------------

    if occurrences >= 2:

        score = 2

    if occurrences >= 4:

        score = 3

    if occurrences >= 7:

        score = 4


    # --------------------------------------------------------
    # Look around skill mentions
    # --------------------------------------------------------

    skill_context = ""

    for keyword in keywords:

        pattern = re.escape(
            keyword.lower()
        )

        matches = list(
            re.finditer(
                pattern,
                text
            )
        )

        for match in matches:

            start = max(
                0,
                match.start() - 120
            )

            end = min(
                len(text),
                match.end() + 120
            )

            skill_context += (
                text[start:end] + " "
            )


    # --------------------------------------------------------
    # Strong experience language
    # --------------------------------------------------------

    strong_count = 0

    for word in STRONG_WORDS:

        if word in skill_context:

            strong_count += 1


    if strong_count >= 2:

        score = min(
            5,
            score + 1
        )


    # --------------------------------------------------------
    # Beginner language
    # --------------------------------------------------------

    beginner_count = 0

    for word in BEGINNER_WORDS:

        if word in skill_context:

            beginner_count += 1


    if beginner_count >= 2:

        score = min(
            score,
            2
        )


    # --------------------------------------------------------
    # Explicit years of experience
    # --------------------------------------------------------

    years_pattern = (
        r"(\d+(?:\.\d+)?)\s*"
        r"(?:\+)?\s*years?"
    )

    year_matches = re.findall(
        years_pattern,
        skill_context
    )


    if year_matches:

        try:

            years = max(
                float(year)
                for year in year_matches
            )

            if years >= 4:

                score = 5

            elif years >= 2:

                score = max(
                    score,
                    4
                )

            elif years >= 1:

                score = max(
                    score,
                    3
                )

        except ValueError:

            pass


    return min(
        5,
        max(
            0,
            score
        )
    )


# ============================================================
# DETECT ALL SKILLS
# ============================================================

def detect_skills(text):

    normalized_text = normalize_text(
        text
    )

    detected_skills = {}

    for skill in SKILLS:

        strength = calculate_skill_strength(
            normalized_text,
            skill
        )

        detected_skills[skill] = strength

    return detected_skills


# ============================================================
# GET SKILL NAMES
# ============================================================

def get_detected_skill_names(
    detected_skills
):

    return [
        skill
        for skill, value
        in detected_skills.items()
        if value > 0
    ]


# ============================================================
# GET STRONG SKILLS
# ============================================================

def get_strong_skills(
    detected_skills
):

    return {
        skill: value
        for skill, value
        in detected_skills.items()
        if value >= 4
    }


# ============================================================
# GET SKILLS TO IMPROVE
# ============================================================

def get_skills_to_improve(
    detected_skills
):

    return {
        skill: value
        for skill, value
        in detected_skills.items()
        if 0 < value <= 2
    }