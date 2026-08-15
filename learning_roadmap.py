# ============================================================
# PERSONALIZED LEARNING ROADMAP
# ============================================================


# ============================================================
# CAREER ROADMAP DATA
# ============================================================

ROADMAPS = {

    "Data Analyst": {

        "foundation": [
            "Excel",
            "SQL",
            "Statistics",
            "Data Analysis"
        ],

        "intermediate": [
            "Python",
            "Power BI",
            "Tableau"
        ],

        "advanced": [
            "Advanced SQL",
            "Data Visualization",
            "Statistical Analysis"
        ],

        "projects": [
            "Sales Dashboard",
            "Customer Churn Analysis",
            "E-commerce Data Analysis",
            "Financial Data Dashboard"
        ]
    },


    "Data Scientist": {

        "foundation": [
            "Python",
            "SQL",
            "Statistics",
            "Data Analysis"
        ],

        "intermediate": [
            "Machine Learning",
            "Feature Engineering",
            "Data Visualization"
        ],

        "advanced": [
            "Deep Learning",
            "Model Deployment",
            "Advanced Machine Learning"
        ],

        "projects": [
            "House Price Prediction",
            "Customer Churn Prediction",
            "Fraud Detection System",
            "Recommendation System"
        ]
    },


    "Data Engineer": {

        "foundation": [
            "Python",
            "SQL",
            "Linux"
        ],

        "intermediate": [
            "Cloud",
            "Docker",
            "APIs",
            "Git"
        ],

        "advanced": [
            "Kubernetes",
            "Data Pipelines",
            "Distributed Systems"
        ],

        "projects": [
            "ETL Data Pipeline",
            "Real-Time Data Pipeline",
            "Cloud Data Warehouse",
            "Big Data Processing System"
        ]
    },


    "Machine Learning Engineer": {

        "foundation": [
            "Python",
            "Statistics",
            "Machine Learning"
        ],

        "intermediate": [
            "Deep Learning",
            "PyTorch",
            "TensorFlow",
            "Git"
        ],

        "advanced": [
            "Docker",
            "Cloud",
            "Model Deployment"
        ],

        "projects": [
            "Image Classification System",
            "Recommendation Engine",
            "Fraud Detection Model",
            "Customer Churn Predictor"
        ]
    },


    "AI Engineer": {

        "foundation": [
            "Python",
            "Machine Learning",
            "Statistics"
        ],

        "intermediate": [
            "Deep Learning",
            "PyTorch",
            "TensorFlow",
            "APIs"
        ],

        "advanced": [
            "Cloud",
            "Docker",
            "Model Deployment"
        ],

        "projects": [
            "AI Chatbot",
            "Image Recognition System",
            "Recommendation System",
            "AI Document Analyzer"
        ]
    },


    "Cybersecurity Analyst": {

        "foundation": [
            "Networking",
            "Linux",
            "Cybersecurity"
        ],

        "intermediate": [
            "Python",
            "Cloud",
            "APIs"
        ],

        "advanced": [
            "Penetration Testing",
            "Security Monitoring",
            "Incident Response"
        ],

        "projects": [
            "Network Security Scanner",
            "Password Security Analyzer",
            "Log Monitoring System",
            "Vulnerability Scanner"
        ]
    },


    "Cloud Engineer": {

        "foundation": [
            "Linux",
            "Networking",
            "Cloud"
        ],

        "intermediate": [
            "Docker",
            "Git",
            "APIs"
        ],

        "advanced": [
            "Kubernetes",
            "Cloud Architecture",
            "Infrastructure Automation"
        ],

        "projects": [
            "Cloud Web Application",
            "Dockerized Application",
            "Cloud Monitoring System",
            "Automated Deployment Pipeline"
        ]
    },


    "DevOps Engineer": {

        "foundation": [
            "Linux",
            "Git",
            "Networking"
        ],

        "intermediate": [
            "Docker",
            "Cloud",
            "APIs"
        ],

        "advanced": [
            "Kubernetes",
            "CI/CD",
            "Infrastructure Automation"
        ],

        "projects": [
            "CI/CD Pipeline",
            "Docker Deployment System",
            "Kubernetes Application",
            "Cloud DevOps Pipeline"
        ]
    },


    "Software Engineer": {

        "foundation": [
            "Python",
            "Java",
            "C++",
            "Problem_Solving"
        ],

        "intermediate": [
            "Git",
            "SQL",
            "APIs"
        ],

        "advanced": [
            "System Design",
            "Cloud",
            "Docker"
        ],

        "projects": [
            "Task Management Application",
            "E-commerce Backend",
            "Student Management System",
            "REST API Project"
        ]
    },


    "Backend Developer": {

        "foundation": [
            "Python",
            "Java",
            "SQL"
        ],

        "intermediate": [
            "APIs",
            "Git",
            "Docker"
        ],

        "advanced": [
            "Cloud",
            "System Design",
            "Database Optimization"
        ],

        "projects": [
            "REST API",
            "Authentication System",
            "E-commerce Backend",
            "Social Media API"
        ]
    },


    "Frontend Developer": {

        "foundation": [
            "HTML_CSS",
            "JavaScript",
            "Git"
        ],

        "intermediate": [
            "UI_UX",
            "Figma",
            "APIs"
        ],

        "advanced": [
            "Frontend Architecture",
            "Performance Optimization",
            "Testing"
        ],

        "projects": [
            "Portfolio Website",
            "E-commerce Website",
            "Dashboard UI",
            "Social Media Interface"
        ]
    },


    "Full Stack Developer": {

        "foundation": [
            "HTML_CSS",
            "JavaScript",
            "Python",
            "SQL"
        ],

        "intermediate": [
            "APIs",
            "Git",
            "UI_UX"
        ],

        "advanced": [
            "Docker",
            "Cloud",
            "System Design"
        ],

        "projects": [
            "Full Stack E-commerce App",
            "Blog Platform",
            "Job Portal",
            "Learning Management System"
        ]
    }
}


# ============================================================
# FIND CAREER ROADMAP
# ============================================================

def find_career_roadmap(career):

    if career is None:
        return None

    career = str(career).strip()

    # Exact match
    if career in ROADMAPS:
        return ROADMAPS[career]

    # Case-insensitive match
    for roadmap_career in ROADMAPS:

        if roadmap_career.lower() == career.lower():

            return ROADMAPS[roadmap_career]

    return None


# ============================================================
# NORMALIZE SKILL NAME
# ============================================================

def normalize_skill(skill):

    return str(skill).replace("_", " ").lower().strip()


# ============================================================
# GET USER SKILL RATING
# ============================================================

def get_skill_rating(user_skills, skill):

    if not user_skills:
        return 0

    # Direct match
    if skill in user_skills:
        return user_skills[skill]

    # Underscore version
    underscore_skill = skill.replace(" ", "_")

    if underscore_skill in user_skills:
        return user_skills[underscore_skill]

    # Case-insensitive normalized match
    target = normalize_skill(skill)

    for user_skill, rating in user_skills.items():

        if normalize_skill(user_skill) == target:

            return rating

    return 0


# ============================================================
# CREATE PERSONALIZED ROADMAP
# ============================================================

def generate_roadmap(career, user_skills):

    roadmap = find_career_roadmap(career)

    # --------------------------------------------------------
    # SAFETY CHECK
    # --------------------------------------------------------

    if roadmap is None:

        print(
            f"WARNING: No roadmap found for career: {career}"
        )

        print(
            "Available careers:"
        )

        print(
            list(ROADMAPS.keys())
        )

        return None


    personalized = {}


    # ========================================================
    # FOUNDATION / INTERMEDIATE / ADVANCED
    # ========================================================

    for level in [
        "foundation",
        "intermediate",
        "advanced"
    ]:

        required_skills = roadmap.get(
            level,
            []
        )

        completed = []

        learning = []


        for skill in required_skills:

            rating = get_skill_rating(
                user_skills,
                skill
            )


            if rating >= 4:

                completed.append(
                    skill
                )

            else:

                learning.append({

                    "skill": skill,

                    "rating": rating

                })


        personalized[level] = {

            "completed": completed,

            "learning": learning

        }


    # ========================================================
    # PROJECTS
    # ========================================================

    personalized["projects"] = roadmap.get(
        "projects",
        []
    )


    return personalized