import pandas as pd
import random
import os


# ============================================================
# CONFIGURATION
# ============================================================

random.seed(42)


OUTPUT_PATH = "data/students.csv"


# ============================================================
# 30 SKILLS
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
# CAREERS
# ============================================================

CAREERS = [
    "Data Analyst",
    "Data Scientist",
    "Data Engineer",
    "Machine Learning Engineer",
    "AI Engineer",
    "MLOps Engineer",
    "NLP Engineer",
    "Computer Vision Engineer",
    "Research Scientist",
    "Software Engineer",
    "Backend Developer",
    "Frontend Developer",
    "Full Stack Developer",
    "Mobile App Developer",
    "Cloud Engineer",
    "DevOps Engineer",
    "Solutions Architect",
    "Network Engineer",
    "Cybersecurity Analyst",
    "Database Administrator",
    "Business Analyst",
    "Product Manager",
    "QA / Test Engineer",
    "UI/UX Designer"
]


# ============================================================
# CAREER SKILL PROFILES
#
# 1 = low importance
# 2 = basic
# 3 = moderate
# 4 = strong
# 5 = very strong
# ============================================================

CAREER_PROFILES = {

    "Data Analyst": {
        "Python": 4,
        "SQL": 5,
        "Statistics": 5,
        "Excel": 5,
        "Power_BI": 5,
        "Tableau": 4,
        "Java": 1,
        "C++": 1,
        "JavaScript": 2,
        "HTML_CSS": 2,
        "Machine_Learning": 2,
        "Data_Analysis": 5,
        "Cloud": 2,
        "Linux": 2,
        "Git": 3,
        "Communication": 4,
        "Problem_Solving": 5,
        "Business": 5,
        "Creativity": 3,
        "Project_Management": 3,
        "Figma": 1,
        "UI_UX": 2,
        "Networking": 1,
        "Cybersecurity": 1,
        "Docker": 1,
        "Kubernetes": 1,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 2
    },


    "Data Scientist": {
        "Python": 5,
        "SQL": 4,
        "Statistics": 5,
        "Excel": 3,
        "Power_BI": 3,
        "Tableau": 3,
        "Java": 1,
        "C++": 2,
        "JavaScript": 1,
        "HTML_CSS": 1,
        "Machine_Learning": 5,
        "Data_Analysis": 5,
        "Cloud": 3,
        "Linux": 3,
        "Git": 4,
        "Communication": 4,
        "Problem_Solving": 5,
        "Business": 3,
        "Creativity": 4,
        "Project_Management": 3,
        "Figma": 1,
        "UI_UX": 1,
        "Networking": 1,
        "Cybersecurity": 1,
        "Docker": 2,
        "Kubernetes": 1,
        "TensorFlow": 4,
        "PyTorch": 4,
        "Deep_Learning": 4,
        "APIs": 2
    },


    "Data Engineer": {
        "Python": 5,
        "SQL": 5,
        "Statistics": 3,
        "Excel": 2,
        "Power_BI": 2,
        "Tableau": 2,
        "Java": 3,
        "C++": 2,
        "JavaScript": 1,
        "HTML_CSS": 1,
        "Machine_Learning": 2,
        "Data_Analysis": 4,
        "Cloud": 5,
        "Linux": 4,
        "Git": 5,
        "Communication": 3,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 3,
        "Project_Management": 3,
        "Figma": 1,
        "UI_UX": 1,
        "Networking": 3,
        "Cybersecurity": 2,
        "Docker": 4,
        "Kubernetes": 3,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 4
    },


    "Machine Learning Engineer": {
        "Python": 5,
        "SQL": 3,
        "Statistics": 4,
        "Excel": 1,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 2,
        "C++": 4,
        "JavaScript": 2,
        "HTML_CSS": 1,
        "Machine_Learning": 5,
        "Data_Analysis": 4,
        "Cloud": 4,
        "Linux": 4,
        "Git": 5,
        "Communication": 3,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 4,
        "Project_Management": 3,
        "Figma": 1,
        "UI_UX": 1,
        "Networking": 2,
        "Cybersecurity": 2,
        "Docker": 5,
        "Kubernetes": 4,
        "TensorFlow": 5,
        "PyTorch": 5,
        "Deep_Learning": 5,
        "APIs": 4
    },


    "AI Engineer": {
        "Python": 5,
        "SQL": 3,
        "Statistics": 4,
        "Excel": 1,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 2,
        "C++": 3,
        "JavaScript": 3,
        "HTML_CSS": 2,
        "Machine_Learning": 5,
        "Data_Analysis": 4,
        "Cloud": 4,
        "Linux": 4,
        "Git": 5,
        "Communication": 3,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 5,
        "Project_Management": 3,
        "Figma": 1,
        "UI_UX": 2,
        "Networking": 2,
        "Cybersecurity": 2,
        "Docker": 4,
        "Kubernetes": 3,
        "TensorFlow": 5,
        "PyTorch": 5,
        "Deep_Learning": 5,
        "APIs": 5
    },


    "MLOps Engineer": {
        "Python": 4,
        "SQL": 3,
        "Statistics": 3,
        "Excel": 1,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 2,
        "C++": 2,
        "JavaScript": 2,
        "HTML_CSS": 1,
        "Machine_Learning": 5,
        "Data_Analysis": 3,
        "Cloud": 5,
        "Linux": 5,
        "Git": 5,
        "Communication": 3,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 3,
        "Project_Management": 4,
        "Figma": 1,
        "UI_UX": 1,
        "Networking": 3,
        "Cybersecurity": 3,
        "Docker": 5,
        "Kubernetes": 5,
        "TensorFlow": 3,
        "PyTorch": 3,
        "Deep_Learning": 3,
        "APIs": 4
    },


    "NLP Engineer": {
        "Python": 5,
        "SQL": 2,
        "Statistics": 4,
        "Excel": 1,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 1,
        "C++": 2,
        "JavaScript": 2,
        "HTML_CSS": 1,
        "Machine_Learning": 5,
        "Data_Analysis": 4,
        "Cloud": 3,
        "Linux": 3,
        "Git": 4,
        "Communication": 3,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 4,
        "Project_Management": 2,
        "Figma": 1,
        "UI_UX": 2,
        "Networking": 1,
        "Cybersecurity": 1,
        "Docker": 3,
        "Kubernetes": 2,
        "TensorFlow": 4,
        "PyTorch": 5,
        "Deep_Learning": 5,
        "APIs": 4
    },


    "Computer Vision Engineer": {
        "Python": 5,
        "SQL": 2,
        "Statistics": 4,
        "Excel": 1,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 1,
        "C++": 4,
        "JavaScript": 2,
        "HTML_CSS": 1,
        "Machine_Learning": 5,
        "Data_Analysis": 3,
        "Cloud": 3,
        "Linux": 4,
        "Git": 4,
        "Communication": 3,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 4,
        "Project_Management": 2,
        "Figma": 1,
        "UI_UX": 2,
        "Networking": 1,
        "Cybersecurity": 1,
        "Docker": 3,
        "Kubernetes": 2,
        "TensorFlow": 5,
        "PyTorch": 5,
        "Deep_Learning": 5,
        "APIs": 3
    },


    "Research Scientist": {
        "Python": 5,
        "SQL": 2,
        "Statistics": 5,
        "Excel": 2,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 1,
        "C++": 4,
        "JavaScript": 1,
        "HTML_CSS": 1,
        "Machine_Learning": 5,
        "Data_Analysis": 5,
        "Cloud": 2,
        "Linux": 3,
        "Git": 4,
        "Communication": 4,
        "Problem_Solving": 5,
        "Business": 1,
        "Creativity": 5,
        "Project_Management": 3,
        "Figma": 1,
        "UI_UX": 1,
        "Networking": 1,
        "Cybersecurity": 1,
        "Docker": 2,
        "Kubernetes": 1,
        "TensorFlow": 5,
        "PyTorch": 5,
        "Deep_Learning": 5,
        "APIs": 2
    },


    "Software Engineer": {
        "Python": 3,
        "SQL": 3,
        "Statistics": 2,
        "Excel": 1,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 5,
        "C++": 4,
        "JavaScript": 4,
        "HTML_CSS": 3,
        "Machine_Learning": 1,
        "Data_Analysis": 2,
        "Cloud": 3,
        "Linux": 4,
        "Git": 5,
        "Communication": 4,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 4,
        "Project_Management": 3,
        "Figma": 1,
        "UI_UX": 2,
        "Networking": 2,
        "Cybersecurity": 2,
        "Docker": 3,
        "Kubernetes": 2,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 4
    },


    "Backend Developer": {
        "Python": 4,
        "SQL": 5,
        "Statistics": 1,
        "Excel": 1,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 5,
        "C++": 3,
        "JavaScript": 4,
        "HTML_CSS": 2,
        "Machine_Learning": 1,
        "Data_Analysis": 2,
        "Cloud": 4,
        "Linux": 4,
        "Git": 5,
        "Communication": 3,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 3,
        "Project_Management": 3,
        "Figma": 1,
        "UI_UX": 1,
        "Networking": 3,
        "Cybersecurity": 2,
        "Docker": 4,
        "Kubernetes": 3,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 5
    },


    "Frontend Developer": {
        "Python": 1,
        "SQL": 1,
        "Statistics": 1,
        "Excel": 1,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 2,
        "C++": 1,
        "JavaScript": 5,
        "HTML_CSS": 5,
        "Machine_Learning": 1,
        "Data_Analysis": 1,
        "Cloud": 2,
        "Linux": 2,
        "Git": 5,
        "Communication": 4,
        "Problem_Solving": 4,
        "Business": 2,
        "Creativity": 5,
        "Project_Management": 2,
        "Figma": 4,
        "UI_UX": 5,
        "Networking": 1,
        "Cybersecurity": 1,
        "Docker": 2,
        "Kubernetes": 1,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 4
    },


    "Full Stack Developer": {
        "Python": 3,
        "SQL": 4,
        "Statistics": 1,
        "Excel": 1,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 3,
        "C++": 2,
        "JavaScript": 5,
        "HTML_CSS": 5,
        "Machine_Learning": 1,
        "Data_Analysis": 2,
        "Cloud": 3,
        "Linux": 3,
        "Git": 5,
        "Communication": 4,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 4,
        "Project_Management": 3,
        "Figma": 3,
        "UI_UX": 3,
        "Networking": 2,
        "Cybersecurity": 2,
        "Docker": 3,
        "Kubernetes": 2,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 5
    },


    "Mobile App Developer": {
        "Python": 2,
        "SQL": 3,
        "Statistics": 1,
        "Excel": 1,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 4,
        "C++": 2,
        "JavaScript": 4,
        "HTML_CSS": 3,
        "Machine_Learning": 1,
        "Data_Analysis": 1,
        "Cloud": 3,
        "Linux": 2,
        "Git": 5,
        "Communication": 4,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 5,
        "Project_Management": 3,
        "Figma": 3,
        "UI_UX": 4,
        "Networking": 1,
        "Cybersecurity": 1,
        "Docker": 2,
        "Kubernetes": 1,
        "TensorFlow": 2,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 4
    },


    "Cloud Engineer": {
        "Python": 3,
        "SQL": 2,
        "Statistics": 1,
        "Excel": 1,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 2,
        "C++": 2,
        "JavaScript": 2,
        "HTML_CSS": 1,
        "Machine_Learning": 1,
        "Data_Analysis": 1,
        "Cloud": 5,
        "Linux": 5,
        "Git": 5,
        "Communication": 3,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 2,
        "Project_Management": 4,
        "Figma": 1,
        "UI_UX": 1,
        "Networking": 5,
        "Cybersecurity": 4,
        "Docker": 5,
        "Kubernetes": 5,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 4
    },


    "DevOps Engineer": {
        "Python": 3,
        "SQL": 2,
        "Statistics": 1,
        "Excel": 1,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 2,
        "C++": 2,
        "JavaScript": 2,
        "HTML_CSS": 1,
        "Machine_Learning": 1,
        "Data_Analysis": 1,
        "Cloud": 5,
        "Linux": 5,
        "Git": 5,
        "Communication": 3,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 2,
        "Project_Management": 4,
        "Figma": 1,
        "UI_UX": 1,
        "Networking": 4,
        "Cybersecurity": 4,
        "Docker": 5,
        "Kubernetes": 5,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 4
    },


    "Solutions Architect": {
        "Python": 3,
        "SQL": 3,
        "Statistics": 1,
        "Excel": 2,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 3,
        "C++": 2,
        "JavaScript": 3,
        "HTML_CSS": 2,
        "Machine_Learning": 2,
        "Data_Analysis": 2,
        "Cloud": 5,
        "Linux": 4,
        "Git": 4,
        "Communication": 5,
        "Problem_Solving": 5,
        "Business": 5,
        "Creativity": 4,
        "Project_Management": 5,
        "Figma": 1,
        "UI_UX": 2,
        "Networking": 5,
        "Cybersecurity": 4,
        "Docker": 4,
        "Kubernetes": 4,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 5
    },


    "Network Engineer": {
        "Python": 2,
        "SQL": 1,
        "Statistics": 1,
        "Excel": 2,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 1,
        "C++": 2,
        "JavaScript": 1,
        "HTML_CSS": 1,
        "Machine_Learning": 1,
        "Data_Analysis": 1,
        "Cloud": 4,
        "Linux": 5,
        "Git": 3,
        "Communication": 4,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 2,
        "Project_Management": 3,
        "Figma": 1,
        "UI_UX": 1,
        "Networking": 5,
        "Cybersecurity": 5,
        "Docker": 2,
        "Kubernetes": 3,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 2
    },


    "Cybersecurity Analyst": {
        "Python": 3,
        "SQL": 2,
        "Statistics": 2,
        "Excel": 2,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 1,
        "C++": 2,
        "JavaScript": 2,
        "HTML_CSS": 1,
        "Machine_Learning": 2,
        "Data_Analysis": 3,
        "Cloud": 4,
        "Linux": 5,
        "Git": 3,
        "Communication": 4,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 3,
        "Project_Management": 3,
        "Figma": 1,
        "UI_UX": 1,
        "Networking": 5,
        "Cybersecurity": 5,
        "Docker": 2,
        "Kubernetes": 2,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 2
    },


    "Database Administrator": {
        "Python": 2,
        "SQL": 5,
        "Statistics": 2,
        "Excel": 3,
        "Power_BI": 2,
        "Tableau": 1,
        "Java": 2,
        "C++": 1,
        "JavaScript": 1,
        "HTML_CSS": 1,
        "Machine_Learning": 1,
        "Data_Analysis": 3,
        "Cloud": 4,
        "Linux": 4,
        "Git": 3,
        "Communication": 3,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 2,
        "Project_Management": 3,
        "Figma": 1,
        "UI_UX": 1,
        "Networking": 3,
        "Cybersecurity": 3,
        "Docker": 3,
        "Kubernetes": 2,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 3
    },


    "Business Analyst": {
        "Python": 2,
        "SQL": 3,
        "Statistics": 3,
        "Excel": 5,
        "Power_BI": 4,
        "Tableau": 3,
        "Java": 1,
        "C++": 1,
        "JavaScript": 1,
        "HTML_CSS": 1,
        "Machine_Learning": 1,
        "Data_Analysis": 4,
        "Cloud": 1,
        "Linux": 1,
        "Git": 2,
        "Communication": 5,
        "Problem_Solving": 5,
        "Business": 5,
        "Creativity": 4,
        "Project_Management": 5,
        "Figma": 2,
        "UI_UX": 2,
        "Networking": 1,
        "Cybersecurity": 1,
        "Docker": 1,
        "Kubernetes": 1,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 2
    },


    "Product Manager": {
        "Python": 1,
        "SQL": 2,
        "Statistics": 2,
        "Excel": 3,
        "Power_BI": 2,
        "Tableau": 1,
        "Java": 1,
        "C++": 1,
        "JavaScript": 2,
        "HTML_CSS": 2,
        "Machine_Learning": 2,
        "Data_Analysis": 3,
        "Cloud": 1,
        "Linux": 1,
        "Git": 2,
        "Communication": 5,
        "Problem_Solving": 5,
        "Business": 5,
        "Creativity": 5,
        "Project_Management": 5,
        "Figma": 4,
        "UI_UX": 4,
        "Networking": 1,
        "Cybersecurity": 1,
        "Docker": 1,
        "Kubernetes": 1,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 3
    },


    "QA / Test Engineer": {
        "Python": 3,
        "SQL": 3,
        "Statistics": 2,
        "Excel": 2,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 3,
        "C++": 2,
        "JavaScript": 3,
        "HTML_CSS": 2,
        "Machine_Learning": 1,
        "Data_Analysis": 2,
        "Cloud": 2,
        "Linux": 3,
        "Git": 4,
        "Communication": 4,
        "Problem_Solving": 5,
        "Business": 2,
        "Creativity": 3,
        "Project_Management": 3,
        "Figma": 1,
        "UI_UX": 2,
        "Networking": 2,
        "Cybersecurity": 2,
        "Docker": 3,
        "Kubernetes": 2,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 4
    },


    "UI/UX Designer": {
        "Python": 1,
        "SQL": 1,
        "Statistics": 1,
        "Excel": 1,
        "Power_BI": 1,
        "Tableau": 1,
        "Java": 1,
        "C++": 1,
        "JavaScript": 2,
        "HTML_CSS": 3,
        "Machine_Learning": 1,
        "Data_Analysis": 2,
        "Cloud": 1,
        "Linux": 1,
        "Git": 2,
        "Communication": 5,
        "Problem_Solving": 4,
        "Business": 3,
        "Creativity": 5,
        "Project_Management": 3,
        "Figma": 5,
        "UI_UX": 5,
        "Networking": 1,
        "Cybersecurity": 1,
        "Docker": 1,
        "Kubernetes": 1,
        "TensorFlow": 1,
        "PyTorch": 1,
        "Deep_Learning": 1,
        "APIs": 1
    }
}


# ============================================================
# CHECK ALL CAREERS HAVE ALL SKILLS
# ============================================================

for career in CAREERS:

    if career not in CAREER_PROFILES:

        raise ValueError(
            f"Missing profile for: {career}"
        )

    for skill in SKILLS:

        if skill not in CAREER_PROFILES[career]:

            raise ValueError(
                f"Missing skill '{skill}' "
                f"for career '{career}'"
            )


# ============================================================
# GENERATE VARIATION
# ============================================================

def generate_skill_value(base_value):

    # Small random variation around
    # the career's base skill level.

    variation = random.choice(
        [-1, 0, 0, 0, 1]
    )

    value = (
        base_value
        + variation
    )

    return max(
        1,
        min(
            5,
            value
        )
    )


# ============================================================
# GENERATE DATA
# ============================================================

rows = []


# Number of examples per career

EXAMPLES_PER_CAREER = 50


for career in CAREERS:

    profile = CAREER_PROFILES[
        career
    ]

    for _ in range(
        EXAMPLES_PER_CAREER
    ):

        row = {}

        for skill in SKILLS:

            base_value = profile[
                skill
            ]

            row[skill] = generate_skill_value(
                base_value
            )

        row["career"] = career

        rows.append(row)


# ============================================================
# CREATE DATAFRAME
# ============================================================

df = pd.DataFrame(
    rows
)


# ============================================================
# SHUFFLE DATASET
# ============================================================

df = df.sample(
    frac=1,
    random_state=42
).reset_index(
    drop=True
)


# ============================================================
# CREATE DATA DIRECTORY
# ============================================================

os.makedirs(
    "data",
    exist_ok=True
)


# ============================================================
# SAVE CSV
# ============================================================

df.to_csv(
    OUTPUT_PATH,
    index=False
)


# ============================================================
# INFORMATION
# ============================================================

print()
print("=" * 60)
print("DATASET GENERATED SUCCESSFULLY")
print("=" * 60)

print(
    f"Total rows: {len(df)}"
)

print(
    f"Total features: {len(SKILLS)}"
)

print(
    f"Total careers: {len(CAREERS)}"
)

print()
print(
    "Career distribution:"
)

print(
    df["career"].value_counts()
)

print()
print(
    "Dataset saved to:"
)

print(
    OUTPUT_PATH
)

print("=" * 60)