# ============================================================
# SKILL GAP ANALYZER
# ============================================================


def analyze_skill_gaps(student_skills, career_requirements):
    """
    Compare a student's current skills with
    the skills required for a career.
    """

    strong_skills = []
    developing_skills = []
    skill_gaps = []

    if not career_requirements:
        return {
            "strong_skills": [],
            "developing_skills": [],
            "skill_gaps": [],
            "overall_percentage": 0
        }

    total_required = 0
    total_current = 0

    for skill, required_value in career_requirements.items():

        # Get student's current level
        current_value = student_skills.get(
            skill,
            0
        )

        # Convert values to numbers
        try:
            required_value = float(
                required_value
            )
        except (ValueError, TypeError):
            continue

        try:
            current_value = float(
                current_value
            )
        except (ValueError, TypeError):
            current_value = 0

        # Keep values between 0 and 5
        required_value = max(
            0,
            min(
                5,
                required_value
            )
        )

        current_value = max(
            0,
            min(
                5,
                current_value
            )
        )

        # Calculate skill gap
        gap = max(
            0,
            required_value - current_value
        )

        total_required += required_value

        total_current += min(
            current_value,
            required_value
        )

        skill_data = {
            "skill": skill,
            "current": current_value,
            "required": required_value,
            "gap": gap
        }

        # ----------------------------------------------------
        # STRONG SKILL
        # ----------------------------------------------------

        if current_value >= required_value:

            strong_skills.append(
                skill_data
            )

        # ----------------------------------------------------
        # DEVELOPING SKILL
        # ----------------------------------------------------

        elif gap <= 2:

            developing_skills.append(
                skill_data
            )

        # ----------------------------------------------------
        # MAJOR GAP
        # ----------------------------------------------------

        else:

            skill_gaps.append(
                skill_data
            )

    # ========================================================
    # SORT RESULTS
    # ========================================================

    strong_skills.sort(
        key=lambda x: x["gap"]
    )

    developing_skills.sort(
        key=lambda x: x["gap"],
        reverse=True
    )

    skill_gaps.sort(
        key=lambda x: x["gap"],
        reverse=True
    )

    # ========================================================
    # CAREER READINESS
    # ========================================================

    if total_required > 0:

        overall_percentage = (
            total_current /
            total_required
        ) * 100

    else:

        overall_percentage = 0

    overall_percentage = max(
        0,
        min(
            100,
            overall_percentage
        )
    )

    return {
        "strong_skills": strong_skills,
        "developing_skills": developing_skills,
        "skill_gaps": skill_gaps,
        "overall_percentage": overall_percentage
    }


# ============================================================
# CREATE LEARNING PLAN
# ============================================================

def create_learning_plan(gap_analysis):
    """
    Create a prioritized learning plan from
    the skill-gap analysis.
    """

    learning_plan = []

    all_skills = []

    # Add major gaps
    all_skills.extend(
        gap_analysis.get(
            "skill_gaps",
            []
        )
    )

    # Add developing skills
    all_skills.extend(
        gap_analysis.get(
            "developing_skills",
            []
        )
    )

    # Sort by largest gap
    all_skills.sort(
        key=lambda x: x.get(
            "gap",
            0
        ),
        reverse=True
    )

    # ========================================================
    # ASSIGN PRIORITIES
    # ========================================================

    for item in all_skills:

        gap = item.get(
            "gap",
            0
        )

        if gap >= 3:

            priority = "🔴 HIGH"

        elif gap >= 2:

            priority = "🟡 MEDIUM"

        elif gap > 0:

            priority = "🟢 LOW"

        else:

            continue

        learning_plan.append({

            "skill":
                item["skill"],

            "current":
                item["current"],

            "required":
                item["required"],

            "gap":
                item["gap"],

            "priority":
                priority

        })

    return learning_plan