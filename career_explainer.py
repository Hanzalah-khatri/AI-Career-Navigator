import pandas as pd


def explain_career(
    skill_values,
    career,
    skills
):
    """
    Explain why a particular career was recommended.

    Parameters:
        skill_values: dictionary containing user's skill ratings
        career: predicted career
        skills: list of all skills

    Returns:
        strong_skills
        weak_skills
        explanation
    """

    # --------------------------------------------------------
    # Career-specific skill groups
    # --------------------------------------------------------

    career_skills = {

        "Data Analyst": [
            "Python",
            "SQL",
            "Statistics",
            "Excel",
            "Power_BI",
            "Tableau",
            "Data_Analysis",
            "Communication",
            "Problem_Solving",
            "Business"
        ],

        "Data Scientist": [
            "Python",
            "SQL",
            "Statistics",
            "Machine_Learning",
            "Data_Analysis",
            "Problem_Solving",
            "Deep_Learning"
        ],

        "Data Engineer": [
            "Python",
            "SQL",
            "Cloud",
            "Linux",
            "Docker",
            "Git",
            "APIs",
            "Problem_Solving"
        ],

        "Machine Learning Engineer": [
            "Python",
            "Machine_Learning",
            "Deep_Learning",
            "TensorFlow",
            "PyTorch",
            "Docker",
            "Cloud",
            "Problem_Solving"
        ],

        "AI Engineer": [
            "Python",
            "Machine_Learning",
            "Deep_Learning",
            "TensorFlow",
            "PyTorch",
            "APIs",
            "Docker",
            "Cloud"
        ],

        "MLOps Engineer": [
            "Python",
            "Machine_Learning",
            "Docker",
            "Kubernetes",
            "Linux",
            "Cloud",
            "Git"
        ],

        "NLP Engineer": [
            "Python",
            "Machine_Learning",
            "Deep_Learning",
            "PyTorch",
            "TensorFlow",
            "APIs"
        ],

        "Computer Vision Engineer": [
            "Python",
            "Machine_Learning",
            "Deep_Learning",
            "PyTorch",
            "TensorFlow",
            "Problem_Solving"
        ],

        "Research Scientist": [
            "Python",
            "Statistics",
            "Machine_Learning",
            "Deep_Learning",
            "Problem_Solving"
        ],

        "Software Engineer": [
            "Java",
            "C++",
            "Python",
            "Git",
            "Problem_Solving",
            "APIs"
        ],

        "Backend Developer": [
            "Python",
            "Java",
            "SQL",
            "APIs",
            "Git",
            "Docker",
            "Problem_Solving"
        ],

        "Frontend Developer": [
            "JavaScript",
            "HTML_CSS",
            "Figma",
            "UI_UX",
            "Git",
            "Creativity"
        ],

        "Full Stack Developer": [
            "JavaScript",
            "HTML_CSS",
            "Python",
            "SQL",
            "APIs",
            "Git"
        ],

        "Mobile App Developer": [
            "Java",
            "JavaScript",
            "Figma",
            "APIs",
            "Git",
            "UI_UX"
        ],

        "Cloud Engineer": [
            "Cloud",
            "Linux",
            "Docker",
            "Kubernetes",
            "Networking",
            "Git",
            "Problem_Solving"
        ],

        "DevOps Engineer": [
            "Linux",
            "Git",
            "Docker",
            "Kubernetes",
            "Cloud",
            "APIs"
        ],

        "Solutions Architect": [
            "Cloud",
            "Networking",
            "APIs",
            "Linux",
            "Docker",
            "Problem_Solving",
            "Communication"
        ],

        "Network Engineer": [
            "Networking",
            "Linux",
            "Cloud",
            "Cybersecurity",
            "Problem_Solving"
        ],

        "Cybersecurity Analyst": [
            "Cybersecurity",
            "Networking",
            "Linux",
            "Python",
            "Cloud",
            "Problem_Solving"
        ],

        "Database Administrator": [
            "SQL",
            "Linux",
            "Python",
            "Cloud",
            "Problem_Solving"
        ],

        "Business Analyst": [
            "Excel",
            "SQL",
            "Power_BI",
            "Tableau",
            "Business",
            "Communication",
            "Problem_Solving",
            "Project_Management"
        ],

        "Product Manager": [
            "Business",
            "Communication",
            "Project_Management",
            "Figma",
            "UI_UX",
            "Problem_Solving"
        ],

        "QA / Test Engineer": [
            "Python",
            "Java",
            "SQL",
            "APIs",
            "Git",
            "Problem_Solving"
        ],

        "UI/UX Designer": [
            "Figma",
            "UI_UX",
            "HTML_CSS",
            "Creativity",
            "Communication",
            "Problem_Solving"
        ]
    }


    # --------------------------------------------------------
    # Get relevant skills
    # --------------------------------------------------------

    relevant_skills = career_skills.get(
        career,
        skills
    )


    # --------------------------------------------------------
    # Create skill DataFrame
    # --------------------------------------------------------

    skill_data = []

    for skill in relevant_skills:

        if skill in skill_values:

            skill_data.append({
                "skill": skill,
                "rating": skill_values[skill]
            })


    skill_df = pd.DataFrame(
        skill_data
    )


    # --------------------------------------------------------
    # Strong skills
    # --------------------------------------------------------

    strong_skills = skill_df[
        skill_df["rating"] >= 4
    ].sort_values(
        by="rating",
        ascending=False
    )


    # --------------------------------------------------------
    # Weak skills
    # --------------------------------------------------------

    weak_skills = skill_df[
        skill_df["rating"] <= 2
    ].sort_values(
        by="rating",
        ascending=True
    )


    # --------------------------------------------------------
    # Generate explanation
    # --------------------------------------------------------

    if len(strong_skills) >= 3:

        top_names = strong_skills.head(3)["skill"].tolist()

        readable_names = [
            skill.replace("_", " ")
            for skill in top_names
        ]

        explanation = (
            f"Your strongest skills for {career} are "
            f"{', '.join(readable_names)}. "
            f"These skills align well with the requirements "
            f"of this career."
        )

    elif len(strong_skills) > 0:

        top_names = strong_skills["skill"].tolist()

        readable_names = [
            skill.replace("_", " ")
            for skill in top_names
        ]

        explanation = (
            f"You have a good foundation for {career}, "
            f"particularly in {', '.join(readable_names)}."
        )

    else:

        explanation = (
            f"Your current skill profile has some alignment "
            f"with {career}, but you should strengthen the "
            f"core skills listed below."
        )


    return (
        strong_skills,
        weak_skills,
        explanation
    )