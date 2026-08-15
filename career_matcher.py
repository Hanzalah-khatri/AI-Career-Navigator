import pandas as pd


# ============================================================
# CAREER MATCHER
# ============================================================


def calculate_skill_similarity(
    student_skills,
    career_skills
):
    """
    Calculate how closely the student's skills
    match the required career skills.

    Both dictionaries should contain values from 0 to 5.
    """

    if not career_skills:
        return 0.0

    scores = []

    for skill, required_level in career_skills.items():

        student_level = student_skills.get(
            skill,
            0
        )

        try:
            student_level = float(
                student_level
            )
        except:
            student_level = 0

        try:
            required_level = float(
                required_level
            )
        except:
            required_level = 5

        required_level = max(
            required_level,
            1
        )

        match = min(
            student_level / required_level,
            1
        )

        scores.append(
            match
        )

    if not scores:
        return 0.0

    return sum(scores) / len(scores)


# ============================================================
# CORE SKILL MATCH
# ============================================================

def calculate_core_skill_match(
    student_skills,
    career_skills
):
    """
    Calculate how many of the career's important
    skills the student already has at a reasonable level.
    """

    if not career_skills:
        return 0.0

    matched = 0
    total = len(career_skills)

    for skill, required_level in career_skills.items():

        student_level = student_skills.get(
            skill,
            0
        )

        try:
            student_level = float(
                student_level
            )
        except:
            student_level = 0

        try:
            required_level = float(
                required_level
            )
        except:
            required_level = 3

        if student_level >= required_level:

            matched += 1

    return matched / total


# ============================================================
# SKILL GAP
# ============================================================

def calculate_skill_gaps(
    student_skills,
    career_skills
):
    """
    Return the skills where the student is below
    the recommended level.
    """

    gaps = []

    for skill, required_level in career_skills.items():

        student_level = student_skills.get(
            skill,
            0
        )

        try:
            student_level = float(
                student_level
            )
        except:
            student_level = 0

        try:
            required_level = float(
                required_level
            )
        except:
            required_level = 3

        gap = max(
            0,
            required_level - student_level
        )

        if gap > 0:

            gaps.append({

                "skill": skill,

                "current": student_level,

                "required": required_level,

                "gap": gap

            })

    gaps.sort(
        key=lambda x: x["gap"],
        reverse=True
    )

    return gaps


# ============================================================
# STRONG SKILLS
# ============================================================

def get_matching_strong_skills(
    student_skills,
    career_skills
):
    """
    Return student's strong skills that are
    relevant to the career.
    """

    strong = []

    for skill in career_skills:

        level = student_skills.get(
            skill,
            0
        )

        try:
            level = float(level)
        except:
            level = 0

        if level >= 4:

            strong.append({

                "skill": skill,

                "level": level

            })

    strong.sort(
        key=lambda x: x["level"],
        reverse=True
    )

    return strong


# ============================================================
# HYBRID SCORE
# ============================================================

def calculate_hybrid_score(
    ml_probability,
    skill_similarity,
    core_skill_match
):
    """
    Combine machine-learning prediction with
    skill compatibility.

    Weights:

    50% ML prediction
    35% skill similarity
    15% core skill match
    """

    ml_probability = float(
        ml_probability
    )

    skill_similarity = float(
        skill_similarity
    )

    core_skill_match = float(
        core_skill_match
    )

    score = (

        ml_probability * 0.50

        +

        skill_similarity * 0.35

        +

        core_skill_match * 0.15

    )

    return max(
        0,
        min(score, 1)
    )


# ============================================================
# BUILD CAREER MATCH
# ============================================================

def build_career_match(
    career,
    ml_probability,
    student_skills,
    career_skills
):

    similarity = calculate_skill_similarity(

        student_skills,

        career_skills

    )

    core_match = calculate_core_skill_match(

        student_skills,

        career_skills

    )

    final_score = calculate_hybrid_score(

        ml_probability,

        similarity,

        core_match

    )

    gaps = calculate_skill_gaps(

        student_skills,

        career_skills

    )

    strong_skills = get_matching_strong_skills(

        student_skills,

        career_skills

    )

    return {

        "career":
            career,

        "ml_probability":
            ml_probability,

        "skill_similarity":
            similarity,

        "core_skill_match":
            core_match,

        "final_score":
            final_score,

        "gaps":
            gaps,

        "strong_skills":
            strong_skills

    }


# ============================================================
# RANK CAREERS
# ============================================================

def rank_careers(
    model,
    student_skills,
    career_skill_profiles
):
    """
    Generate ML predictions and combine them
    with skill-based matching.
    """

    # --------------------------------------------------------
    # Prepare model input
    # --------------------------------------------------------

    if hasattr(
        model,
        "feature_names_in_"
    ):

        features = list(
            model.feature_names_in_
        )

    else:

        features = list(
            student_skills.keys()
        )


    model_input = {

        feature:
            student_skills.get(
                feature,
                0
            )

        for feature in features

    }


    X = pd.DataFrame(
        [model_input],
        columns=features
    )


    # --------------------------------------------------------
    # ML probabilities
    # --------------------------------------------------------

    probabilities = model.predict_proba(
        X
    )[0]


    careers = model.classes_


    results = []


    # --------------------------------------------------------
    # Combine ML + skills
    # --------------------------------------------------------

    for career, probability in zip(

        careers,

        probabilities

    ):

        career_skills = career_skill_profiles.get(

            career,

            {}

        )


        result = build_career_match(

            career,

            probability,

            student_skills,

            career_skills

        )


        results.append(
            result
        )


    # --------------------------------------------------------
    # Sort by hybrid score
    # --------------------------------------------------------

    results.sort(

        key=lambda x:
            x["final_score"],

        reverse=True

    )


    return results