# ============================================================
# AI CAREER NAVIGATOR
# COMPLETE APP - STEPS 1 TO 5
# ============================================================

import streamlit as st
import pandas as pd
import joblib


# ============================================================
# PROJECT MODULES
# ============================================================

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from career_explainer import explain_career

from resume_analyzer import (
    extract_text_from_pdf,
    detect_skills,
    get_strong_skills,
    get_skills_to_improve
)

from learning_roadmap import generate_roadmap

from career_matcher import rank_careers

from career_requirements import CAREER_REQUIREMENTS

from skill_gap_analyzer import (
    analyze_skill_gaps,
    create_learning_plan
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Career Navigator",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    /* =====================================================
       GLOBAL
       ===================================================== */

    .main {
        padding-top: 1rem;
    }

    h1, h2, h3 {
        font-weight: 700;
    }


    /* =====================================================
       MAIN TITLE
       ===================================================== */

    .main-title {
        font-size: 44px;
        font-weight: 800;
        margin-bottom: 5px;
        letter-spacing: -1px;
    }

    .subtitle {
        font-size: 18px;
        color: #6b7280;
        margin-bottom: 25px;
    }


    /* =====================================================
       DASHBOARD CARDS
       ===================================================== */

    .dashboard-card {
        padding: 20px;
        border-radius: 16px;
        border: 1px solid rgba(128,128,128,0.25);
        background: rgba(128,128,128,0.05);
        margin-bottom: 15px;
    }

    .dashboard-card h3 {
        margin-top: 0;
    }


    /* =====================================================
       CAREER CARD
       ===================================================== */

    .career-card {
        padding: 25px;
        border-radius: 18px;
        border: 1px solid rgba(128,128,128,0.25);
        background: rgba(128,128,128,0.05);
        margin-bottom: 20px;
    }

    .career-name {
        font-size: 28px;
        font-weight: 800;
    }

    .career-score {
        font-size: 34px;
        font-weight: 800;
    }


    /* =====================================================
       SECTION
       ===================================================== */

    .section-title {
        font-size: 26px;
        font-weight: 750;
        margin-top: 25px;
        margin-bottom: 15px;
    }


    /* =====================================================
       BADGES
       ===================================================== */

    .badge {
        display: inline-block;
        padding: 6px 12px;
        border-radius: 20px;
        font-size: 13px;
        font-weight: 600;
        margin-right: 5px;
    }


    /* =====================================================
       INFO BOX
       ===================================================== */

    .info-box {
        padding: 18px;
        border-radius: 14px;
        border: 1px solid rgba(128,128,128,0.25);
        margin: 10px 0;
    }


    /* =====================================================
       SIDEBAR
       ===================================================== */

    section[data-testid="stSidebar"] {
        border-right: 1px solid rgba(128,128,128,0.2);
    }


    /* =====================================================
       BUTTONS
       ===================================================== */

    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
    }


    /* =====================================================
       FILE UPLOADER
       ===================================================== */

    [data-testid="stFileUploader"] {
        border-radius: 14px;
    }


    /* =====================================================
       METRICS
       ===================================================== */

    [data-testid="stMetric"] {
        padding: 15px;
        border-radius: 14px;
        border: 1px solid rgba(128,128,128,0.20);
        background: rgba(128,128,128,0.04);
    }


    /* =====================================================
       DATAFRAME
       ===================================================== */

    [data-testid="stDataFrame"] {
        border-radius: 12px;
    }


    /* =====================================================
       FOOTER
       ===================================================== */

    .footer {
        text-align: center;
        padding: 30px 0 10px 0;
        color: #777777;
        font-size: 13px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ============================================================
# FILE PATHS
# ============================================================

MODEL_PATH = "models/career_model.pkl"
PROFILE_PATH = "data/career_profiles.csv"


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
# LOAD MODEL
# ============================================================

@st.cache_resource
def load_model():

    return joblib.load(
        MODEL_PATH
    )


# ============================================================
# LOAD CAREER PROFILES
# ============================================================

@st.cache_data
def load_profiles():

    return pd.read_csv(
        PROFILE_PATH
    )


# ============================================================
# SAFE MODEL LOADING
# ============================================================

try:

    model = load_model()

except Exception as e:

    st.error(
        "❌ Machine learning model could not be loaded."
    )

    st.write(
        "Make sure this file exists:"
    )

    st.code(
        MODEL_PATH
    )

    st.exception(e)

    st.stop()


# ============================================================
# SAFE PROFILE LOADING
# ============================================================

try:

    profiles = load_profiles()

except Exception as e:

    st.error(
        "❌ Career profiles dataset could not be loaded."
    )

    st.code(
        PROFILE_PATH
    )

    st.exception(e)

    st.stop()


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def format_skill_name(skill):

    return skill.replace(
        "_",
        " "
    )


def safe_percentage(value):

    try:

        value = float(value)

    except Exception:

        value = 0

    return max(
        0,
        min(
            100,
            value
        )
    )


def display_roadmap(roadmap, prefix="main"):

    if not roadmap:

        st.info(
            "No personalized roadmap is currently available."
        )

        return


    # ========================================================
    # FOUNDATION
    # ========================================================

    st.subheader(
        "1️⃣ Foundation"
    )

    foundation = roadmap.get(
        "foundation",
        {}
    )

    for skill in foundation.get(
        "completed",
        []
    ):

        st.write(
            f"✅ {skill}"
        )

    for item in foundation.get(
        "learning",
        []
    ):

        if isinstance(
            item,
            dict
        ):

            st.write(
                f"📚 **{item.get('skill', '')}** "
                f"— Current: "
                f"{item.get('rating', 0)}/5"
            )

        else:

            st.write(
                f"📚 {item}"
            )


    # ========================================================
    # INTERMEDIATE
    # ========================================================

    st.subheader(
        "2️⃣ Intermediate"
    )

    intermediate = roadmap.get(
        "intermediate",
        {}
    )

    for skill in intermediate.get(
        "completed",
        []
    ):

        st.write(
            f"✅ {skill}"
        )

    for item in intermediate.get(
        "learning",
        []
    ):

        if isinstance(
            item,
            dict
        ):

            st.write(
                f"📚 **{item.get('skill', '')}** "
                f"— Current: "
                f"{item.get('rating', 0)}/5"
            )

        else:

            st.write(
                f"📚 {item}"
            )


    # ========================================================
    # ADVANCED
    # ========================================================

    st.subheader(
        "3️⃣ Advanced"
    )

    advanced = roadmap.get(
        "advanced",
        {}
    )

    for skill in advanced.get(
        "completed",
        []
    ):

        st.write(
            f"✅ {skill}"
        )

    for item in advanced.get(
        "learning",
        []
    ):

        if isinstance(
            item,
            dict
        ):

            st.write(
                f"🚀 **{item.get('skill', '')}** "
                f"— Current: "
                f"{item.get('rating', 0)}/5"
            )

        else:

            st.write(
                f"🚀 {item}"
            )


    # ========================================================
    # PROJECTS
    # ========================================================

    projects = roadmap.get(
        "projects",
        []
    )

    if projects:

        st.subheader(
            "4️⃣ Portfolio Projects"
        )

        for index, project in enumerate(
            projects,
            start=1
        ):

            st.write(
                f"**Project {index}:** {project}"
            )


    # ========================================================
    # JOB READY
    # ========================================================

    st.subheader(
        "5️⃣ Job Ready"
    )

    st.write(
        """
        Complete the required skills, build portfolio
        projects and prepare your professional profile.
        """
    )

    st.checkbox(
        "Complete required technical skills",
        key=f"{prefix}_job_skill"
    )

    st.checkbox(
        "Build portfolio projects",
        key=f"{prefix}_portfolio"
    )

    st.checkbox(
        "Prepare resume and LinkedIn",
        key=f"{prefix}_resume"
    )

    st.checkbox(
        "Start applying for internships/jobs",
        key=f"{prefix}_jobs"
    )


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="main-title">🎯 AI Career Navigator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered career discovery, skill-gap analysis and personalized learning'
    '</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "🎓 Career Profiles",
        len(CAREER_REQUIREMENTS)
    )

with col2:
    st.metric(
        "🧠 Skills Analyzed",
        len(SKILLS)
    )

with col3:
    st.metric(
        "🤖 ML Model",
        "Random Forest"
    )

with col4:
    st.metric(
        "📄 Resume Analysis",
        "Available"
    )

st.divider()

st.write(
    """
    AI Career Navigator analyzes technical and soft skills,
    recommends suitable technology careers, identifies skill
    gaps and generates personalized learning roadmaps.
    """
)

st.divider()


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.title(
    "🎯 AI Career Navigator"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Career Recommendation",
        "📄 Resume Analyzer",
        "📊 ML Model Evaluation",
        "ℹ️ About the Project"
    ],
    key="main_navigation"
)


# ============================================================
# CAREER RECOMMENDATION
# ============================================================

if page == "🏠 Career Recommendation":

    st.header(
        "🧑‍💻 Career Recommendation"
    )

    st.write(
        """
        Rate your current knowledge in each skill.
        The AI will use these ratings to recommend suitable careers.
        """
    )

    st.caption(
        "0 = No knowledge | 1 = Beginner | 2 = Basic | "
        "3 = Intermediate | 4 = Advanced | 5 = Excellent"
    )

    skill_values = {}

    columns = st.columns(3)

    for index, skill in enumerate(SKILLS):

        with columns[index % 3]:

            skill_values[skill] = st.slider(

                format_skill_name(skill),

                min_value=0,

                max_value=5,

                value=0,

                step=1,

                key=f"career_skill_{skill}"

            )

    st.divider()

    if st.button(
        "🚀 Find My Career",
        type="primary",
        use_container_width=True,
        key="find_career_button"
    ):

        try:

            results = rank_careers(
                model=model,
                student_skills=skill_values,
                career_skill_profiles=CAREER_REQUIREMENTS
            )

        except Exception as e:

            st.error(
                "❌ Career prediction failed."
            )

            st.exception(e)

            st.stop()


        if not results:

            st.warning(
                "No career recommendations were generated."
            )

            st.stop()


        top_results = results[:5]
        st.subheader("🏆 Top 5 Career Matches")

        career_chart_data = []

        for rank, result in enumerate(
            top_results,
            start=1
        ):

            career_chart_data.append({

                "Career":
                    result["career"],

                "Match":
                    round(
                        result["final_score"] * 100,
                        1
                    )

            })

        career_chart_df = pd.DataFrame(
            career_chart_data
        )

        st.dataframe(
            career_chart_df,
            use_container_width=True,
            hide_index=True
        )

        st.bar_chart(
            career_chart_df.set_index("Career")
        )

        best_result = top_results[0]

        best_career = best_result["career"]

        best_score = safe_percentage(
            best_result["final_score"] * 100
        )


        st.markdown(
            f"""
            <div style="padding: 20px; border-radius: 10px; background-color: #f0f2f6; border-left: 5px solid #1f77e0;">
                <h3 style="color: #1f77e0; margin-top: 0;">🎯 Best Career Match</h3>
                <h2 style="color: #0d3b66; margin: 15px 0;">{best_career}</h2>
                <p style="font-size: 16px; color: #333;">Your AI compatibility score: <strong style="color: #1f77e0; font-size: 18px;">{best_score:.1f}%</strong></p>
            </div>
            """,
            unsafe_allow_html=True
        )


        # ====================================================
        # SCORE BREAKDOWN
        # ====================================================

        st.header(
            "🧠 AI Match Analysis"
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "🤖 ML Prediction",
                f"{best_result['ml_probability'] * 100:.1f}%"
            )

        with col2:

            st.metric(
                "🧠 Skill Compatibility",
                f"{best_result['skill_similarity'] * 100:.1f}%"
            )

        with col3:

            st.metric(
                "🎯 Core Skill Match",
                f"{best_result['core_skill_match'] * 100:.1f}%"
            )


        st.divider()


        # ====================================================
        # SKILL GAP
        # ====================================================

        requirements = CAREER_REQUIREMENTS.get(
            best_career,
            {}
        )

        try:

            gap_analysis = analyze_skill_gaps(
                student_skills=skill_values,
                career_requirements=requirements
            )

            learning_plan = create_learning_plan(
                gap_analysis
            )

        except Exception as e:

            st.warning(
                "Skill gap analysis could not be generated."
            )

            st.exception(e)

            gap_analysis = {
                "strong_skills": [],
                "developing_skills": [],
                "skill_gaps": [],
                "overall_percentage": 0
            }

            learning_plan = []


        # ====================================================
        # READINESS
        # ====================================================

        st.header(
            "🎓 Career Readiness"
        )

        readiness = safe_percentage(
            gap_analysis.get(
                "overall_percentage",
                0
            )
        )

        col1, col2 = st.columns([1, 2])

        with col1:

            st.metric(
                "Career Readiness",
                f"{readiness:.1f}%"
            )

        with col2:

            st.progress(
                int(readiness)
            )

            if readiness >= 85:

                st.success(
                    "🟢 Highly Ready"
                )

            elif readiness >= 65:

                st.info(
                    "🟡 Developing"
                )

            else:

                st.warning(
                    "🔴 Needs Improvement"
                )

        st.write(
            f"""
            You currently match approximately
            **{readiness:.1f}%** of the required skills
            for **{best_career}**.
            """
        )


        # ====================================================
        # TOP CAREERS
        # ====================================================

        st.header(
            "🏆 Top Career Matches"
        )

        comparison_data = []

        for rank, result in enumerate(
            top_results,
            start=1
        ):

            comparison_data.append({

                "Rank": rank,

                "Career": result["career"],

                "Overall Match":
                    f"{result['final_score'] * 100:.1f}%",

                "ML Prediction":
                    f"{result['ml_probability'] * 100:.1f}%",

                "Skill Match":
                    f"{result['skill_similarity'] * 100:.1f}%",

                "Core Skills":
                    f"{result['core_skill_match'] * 100:.1f}%"

            })

        st.dataframe(
            pd.DataFrame(comparison_data),
            use_container_width=True,
            hide_index=True
        )


        # ====================================================
        # CHART
        # ====================================================

        st.subheader(
            "📈 Career Match Visualization"
        )

        chart_data = pd.DataFrame({

            "Career": [
                result["career"]
                for result in top_results
            ],

            "Match Score": [
                result["final_score"] * 100
                for result in top_results
            ]

        })

        st.bar_chart(
            chart_data.set_index(
                "Career"
            )
        )


        # ====================================================
        # STRONG SKILLS
        # ====================================================

        st.header(
            "🟢 Your Strong Skills"
        )

        strong_skills = gap_analysis.get(
            "strong_skills",
            []
        )

        if strong_skills:

            for item in strong_skills[:10]:

                st.success(
                    f"**{format_skill_name(item['skill'])}** — "
                    f"{item['current']:.0f}/5"
                )

        else:

            st.info(
                "No strong skills detected."
            )


        # ====================================================
        # DEVELOPING SKILLS
        # ====================================================

        st.header(
            "🟡 Developing Skills"
        )

        developing_skills = gap_analysis.get(
            "developing_skills",
            []
        )

        if developing_skills:

            developing_data = []

            for item in developing_skills:

                developing_data.append({

                    "Skill":
                        format_skill_name(
                            item["skill"]
                        ),

                    "Current":
                        f"{item['current']:.0f}/5",

                    "Required":
                        f"{item['required']:.0f}/5",

                    "Gap":
                        f"{item['gap']:.0f}"

                })

            st.dataframe(
                pd.DataFrame(developing_data),
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "No developing skills detected."
            )


        # ====================================================
        # MAJOR GAPS
        # ====================================================

        st.header(
            "🔴 Major Skill Gaps"
        )

        major_gaps = gap_analysis.get(
            "skill_gaps",
            []
        )

        if major_gaps:

            gap_chart_data = []

            for item in major_gaps:

                gap_chart_data.append({

                    "Skill":
                        format_skill_name(
                            item["skill"]
                        ),

                    "Gap":
                        item["gap"]

                })

            gap_chart_df = pd.DataFrame(
                gap_chart_data
            )

            st.subheader(
                "📊 Skill Gap Visualization"
            )

            st.bar_chart(
                gap_chart_df.set_index(
                    "Skill"
                )
            )

            st.dataframe(
                gap_chart_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.success(
                "🎉 No major skill gaps!"
            )


        # ====================================================
        # LEARNING PLAN
        # ====================================================

        st.header(
            "📚 Personalized Learning Priorities"
        )

        if learning_plan:

            for index, item in enumerate(
                learning_plan[:10],
                start=1
            ):

                st.write(
                    f"""
                    ### {index}. {format_skill_name(item['skill'])}

                    Current: **{item['current']}/5**

                    Required: **{item['required']}/5**

                    Gap: **{item['gap']}**

                    Priority: **{item['priority']}**
                    """
                )

                st.divider()

        else:

            st.success(
                "🎉 You already have the required skills!"
            )


        # ====================================================
        # EXPLANATION
        # ====================================================

        st.header(
            "💡 Why Did the AI Recommend This Career?"
        )

        try:

            explanation_result = explain_career(
                skill_values,
                best_career,
                SKILLS
            )

            st.write(
                explanation_result
            )

        except Exception:

            st.info(
                "Detailed explanation is not available."
            )


        # ====================================================
        # ROADMAP
        # ====================================================

        st.header(
            "🗺️ Personalized Learning Roadmap"
        )

        try:

            roadmap = generate_roadmap(
                best_career,
                skill_values
            )

        except Exception:

            roadmap = None

        display_roadmap(
            roadmap,
            prefix="career"
        )


        # ====================================================
        # CAREER PROFILE
        # ====================================================

        st.header(
            "💼 Career Profile"
        )

        if "career" in profiles.columns:

            profile_rows = profiles[
                profiles["career"] == best_career
            ]

        else:

            profile_rows = pd.DataFrame()


        if not profile_rows.empty:

            profile = profile_rows.iloc[0]

            col1, col2 = st.columns(2)

            with col1:

                if "description" in profile:

                    st.subheader(
                        "📖 Description"
                    )

                    st.write(
                        profile["description"]
                    )

                if "tools" in profile:

                    st.subheader(
                        "🛠️ Tools"
                    )

                    st.write(
                        profile["tools"]
                    )

                if "difficulty" in profile:

                    st.subheader(
                        "📊 Difficulty"
                    )

                    st.write(
                        profile["difficulty"]
                    )

            with col2:

                if "job_tasks" in profile:

                    st.subheader(
                        "💼 Job Tasks"
                    )

                    st.write(
                        profile["job_tasks"]
                    )

                if "recommended_projects" in profile:

                    st.subheader(
                        "🚀 Recommended Projects"
                    )

                    st.write(
                        profile["recommended_projects"]
                    )

                if "learning_path" in profile:

                    st.subheader(
                        "🗺️ Learning Path"
                    )

                    st.write(
                        profile["learning_path"]
                    )


# ============================================================
# RESUME ANALYZER
# ============================================================

elif page == "📄 Resume Analyzer":

    st.header(
        "📄 AI Resume Analyzer"
    )

    st.write(
        """
        Upload your PDF resume and the AI will analyze your
        skills and generate career recommendations.
        """
    )


    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        key="resume_pdf_upload"
    )


    if uploaded_file:

        st.success(
            f"Uploaded: {uploaded_file.name}"
        )


        # ====================================================
        # EXTRACT RESUME TEXT
        # ====================================================

        try:

            with st.spinner(
                "Reading your resume..."
            ):

                resume_text = extract_text_from_pdf(
                    uploaded_file
                )

        except Exception as e:

            st.error(
                "❌ Could not extract text."
            )

            st.exception(e)

            st.stop()


        if not resume_text:

            st.warning(
                "No readable text was found."
            )

            st.stop()


        # ====================================================
        # DETECT SKILLS
        # ====================================================

        try:

            with st.spinner(
                "Detecting skills..."
            ):

                detected_skills = detect_skills(
                    resume_text
                )

        except Exception as e:

            st.error(
                "❌ Skill detection failed."
            )

            st.exception(e)

            st.stop()

        st.subheader(
            "📊 Resume Skill Summary"
        )

        total_detected = sum(
            1
            for rating in detected_skills.values()
            if rating > 0
        )

        strong_count = sum(
            1
            for rating in detected_skills.values()
            if rating >= 4
        )

        developing_count = sum(
            1
            for rating in detected_skills.values()
            if 1 <= rating < 4
        )

        missing_count = len(SKILLS) - total_detected

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            st.metric(
                "🧠 Detected Skills",
                total_detected
            )

        with c2:
            st.metric(
                "🟢 Strong",
                strong_count
            )

        with c3:
            st.metric(
                "🟡 Developing",
                developing_count
            )

        with c4:
            st.metric(
                "⚪ Missing",
                missing_count
            )


        # ====================================================
        # STEP 5.1
        # RESUME SKILL SUMMARY
        # ====================================================

        st.header(
            "1️⃣ Resume Skill Summary"
        )

        detected = {

            skill: rating

            for skill, rating
            in detected_skills.items()

            if rating > 0

        }


        if detected:

            skill_summary = []

            for skill, rating in detected.items():

                skill_summary.append({

                    "Skill":
                        format_skill_name(skill),

                    "Level":
                        f"{rating}/5",

                    "Status":
                        (
                            "Strong"
                            if rating >= 4
                            else
                            "Developing"
                        )

                })


            st.dataframe(
                pd.DataFrame(skill_summary),
                use_container_width=True,
                hide_index=True
            )


            strong = get_strong_skills(
                detected_skills
            )

            improve = get_skills_to_improve(
                detected_skills
            )


            col1, col2 = st.columns(2)

            with col1:

                st.subheader(
                    "🟢 Strong Skills"
                )

                if strong:

                    for skill, rating in strong.items():

                        st.write(
                            f"✅ {format_skill_name(skill)} "
                            f"— {rating}/5"
                        )

                else:

                    st.info(
                        "No strong skills detected."
                    )


            with col2:

                st.subheader(
                    "🟡 Skills to Improve"
                )

                if improve:

                    for skill, rating in improve.items():

                        st.write(
                            f"⚠️ {format_skill_name(skill)} "
                            f"— {rating}/5"
                        )

                else:

                    st.info(
                        "No major improvement areas detected."
                    )

        else:

            st.warning(
                "No recognized skills were found in the resume."
            )


        st.divider()


        # ====================================================
        # COMPLETE SKILL VECTOR
        # ====================================================

        resume_skill_values = {

            skill:
            detected_skills.get(
                skill,
                0
            )

            for skill in SKILLS

        }


        # ====================================================
        # CAREER PREDICTION
        # ====================================================

        try:

            with st.spinner(
                "Finding the best career matches..."
            ):

                resume_results = rank_careers(
                    model=model,
                    student_skills=resume_skill_values,
                    career_skill_profiles=CAREER_REQUIREMENTS
                )

        except Exception as e:

            st.error(
                "❌ Resume career prediction failed."
            )

            st.exception(e)

            st.stop()


        if not resume_results:

            st.warning(
                "No career matches found."
            )

            st.stop()


        # ====================================================
        # STEP 5.2
        # TOP 5 CAREER MATCHES
        # ====================================================

        st.header(
            "2️⃣ Top 5 Career Matches"
        )

        resume_top = resume_results[:5]

        st.subheader(
            "🏆 Top 5 Career Matches"
        )

        resume_chart_data = []

        for result in resume_top:

            resume_chart_data.append({

                "Career":
                    result["career"],

                "Compatibility":
                    round(
                        result["final_score"] * 100,
                        1
                    )

            })

        resume_chart_df = pd.DataFrame(
            resume_chart_data
        )

        st.bar_chart(
            resume_chart_df.set_index(
                "Career"
            )
        )

        best_resume = resume_top[0]


        st.success(
            f"""
            🎯 Your strongest career match is:

            ## {best_resume['career']}

            Match Score:
            **{best_resume['final_score'] * 100:.1f}%**
            """
        )


        resume_table = []

        for index, result in enumerate(
            resume_top,
            start=1
        ):

            resume_table.append({

                "Rank":
                    index,

                "Career":
                    result["career"],

                "Overall Match":
                    f"{result['final_score'] * 100:.1f}%",

                "ML Prediction":
                    f"{result['ml_probability'] * 100:.1f}%",

                "Skill Match":
                    f"{result['skill_similarity'] * 100:.1f}%",

                "Core Skill Match":
                    f"{result['core_skill_match'] * 100:.1f}%"

            })


        st.dataframe(
            pd.DataFrame(resume_table),
            use_container_width=True,
            hide_index=True
        )


        # ====================================================
        # STEP 5.3
        # CAREER COMPATIBILITY CHART
        # ====================================================

        st.subheader(
            "🎯 Career Compatibility"
        )

        for result in resume_top:

            score = (
                result["final_score"] * 100
            )

            st.write(
                f"**{result['career']} — {score:.1f}%**"
            )

            st.progress(
                int(
                    max(
                        0,
                        min(
                            100,
                            score
                        )
                    )
                )
            )


        # ====================================================
        # SCORE BREAKDOWN
        # ====================================================

        st.subheader(
            "🧠 Best Career Score Breakdown"
        )

        c1, c2, c3 = st.columns(3)

        with c1:

            st.metric(
                "ML Prediction",
                f"{best_resume['ml_probability'] * 100:.1f}%"
            )

        with c2:

            st.metric(
                "Skill Match",
                f"{best_resume['skill_similarity'] * 100:.1f}%"
            )

        with c3:

            st.metric(
                "Core Skill Match",
                f"{best_resume['core_skill_match'] * 100:.1f}%"
            )


        st.divider()


        # ====================================================
        # BEST CAREER REQUIREMENTS
        # ====================================================

        best_resume_career = best_resume["career"]

        resume_requirements = CAREER_REQUIREMENTS.get(
            best_resume_career,
            {}
        )


        # ====================================================
        # SKILL GAP ANALYSIS
        # ====================================================

        try:

            resume_gap = analyze_skill_gaps(
                student_skills=resume_skill_values,
                career_requirements=resume_requirements
            )

            resume_plan = create_learning_plan(
                resume_gap
            )

        except Exception as e:

            st.error(
                "❌ Resume skill gap analysis failed."
            )

            st.exception(e)

        st.subheader(
            "🎯 Recommended Action Plan"
        )

        if resume_plan:

            for index, item in enumerate(
                resume_plan[:5],
                start=1
            ):

                skill_name = format_skill_name(
                    item["skill"]
                )

                st.markdown(
                    f"""
                    <div class="dashboard-card">

                    <b>{index}. Improve {skill_name}</b>

                    <br><br>

                    Current Level:
                    {item["current"]}/5

                    <br>

                    Required Level:
                    {item["required"]}/5

                    <br>

                    Skill Gap:
                    {item["gap"]}

                    <br><br>

                    Priority:
                    <b>{item["priority"]}</b>

                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:

            st.success(
                "🎉 No major action items were identified."
            )    

            resume_gap = {
                "strong_skills": [],
                "developing_skills": [],
                "skill_gaps": [],
                "overall_percentage": 0
            }

            resume_plan = []


        # ====================================================
        # STEP 5.4
        # CAREER READINESS
        # ====================================================

        st.header(
            "4️⃣ Career Readiness"
        )

        resume_readiness = safe_percentage(
            resume_gap.get(
                "overall_percentage",
                0
            )
        )
        st.subheader(
            "🎓 Career Readiness"
        )

        resume_readiness = max(
            0,
            min(
                100,
                resume_readiness
            )
        )

        col1, col2 = st.columns(
            [1, 2]
        )

        with col1:

            st.metric(
                "Readiness",
                f"{resume_readiness:.1f}%"
            )

        with col2:

            st.progress(
                int(resume_readiness)
            )

            if resume_readiness >= 85:

                st.success(
                    "🟢 You are highly prepared."
                )

            elif resume_readiness >= 65:

                st.info(
                    "🟡 You have a good foundation."
                )

            else:

                st.warning(
                    "🔴 Significant learning is required."
                )


        st.progress(
            int(resume_readiness)
        )


        readiness_col1, readiness_col2 = st.columns(2)


        with readiness_col1:

            st.metric(
                "Career Readiness",
                f"{resume_readiness:.1f}%"
            )


        with readiness_col2:

            if resume_readiness >= 85:

                st.success(
                    "🟢 Highly prepared"
                )

            elif resume_readiness >= 65:

                st.info(
                    "🟡 Good foundation"
                )

            else:

                st.warning(
                    "🔴 More preparation required"
                )


        st.write(
            f"""
            Based on the skills detected in your resume,
            you currently demonstrate approximately
            **{resume_readiness:.1f}%** of the skills expected
            for **{best_resume_career}**.
            """
        )


        st.divider()


        # ====================================================
        # STEP 5.5
        # DETAILED SKILL GAPS
        # ====================================================

        st.header(
            "5️⃣ Detailed Skill Gaps"
        )


        strong_resume_skills = resume_gap.get(
            "strong_skills",
            []
        )


        developing_resume_skills = resume_gap.get(
            "developing_skills",
            []
        )


        major_resume_gaps = resume_gap.get(
            "skill_gaps",
            []
        )


        # ----------------------------------------------------
        # STRONG
        # ----------------------------------------------------

        st.subheader(
            "🟢 Strong Skills"
        )


        if strong_resume_skills:

            strong_data = []

            for item in strong_resume_skills:

                strong_data.append({

                    "Skill":
                        format_skill_name(
                            item["skill"]
                        ),

                    "Current":
                        f"{item['current']:.0f}/5",

                    "Required":
                        f"{item['required']:.0f}/5",

                    "Gap":
                        f"{item['gap']:.0f}"

                })


            st.dataframe(
                pd.DataFrame(strong_data),
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "No strong skills identified."
            )


        # ----------------------------------------------------
        # DEVELOPING
        # ----------------------------------------------------

        st.subheader(
            "🟡 Developing Skills"
        )


        if developing_resume_skills:

            developing_data = []

            for item in developing_resume_skills:

                developing_data.append({

                    "Skill":
                        format_skill_name(
                            item["skill"]
                        ),

                    "Current":
                        f"{item['current']:.0f}/5",

                    "Required":
                        f"{item['required']:.0f}/5",

                    "Gap":
                        f"{item['gap']:.0f}"

                })


            st.dataframe(
                pd.DataFrame(developing_data),
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "No developing skills identified."
            )


        # ----------------------------------------------------
        # MAJOR GAPS
        # ----------------------------------------------------

        st.subheader(
            "🔴 Major Skill Gaps"
        )


        if major_resume_gaps:

            major_gap_data = []

            for item in major_resume_gaps:

                major_gap_data.append({

                    "Skill":
                        format_skill_name(
                            item["skill"]
                        ),

                    "Current":
                        f"{item['current']:.0f}/5",

                    "Required":
                        f"{item['required']:.0f}/5",

                    "Gap":
                        f"{item['gap']:.0f}"

                })


            st.dataframe(
                pd.DataFrame(major_gap_data),
                use_container_width=True,
                hide_index=True
            )

        else:

            st.success(
                "🎉 No major skill gaps detected."
            )


        st.divider()


        # ====================================================
        # STEP 5.6
        # RECOMMENDED ACTION PLAN
        # ====================================================

        st.header(
            "6️⃣ Recommended Action Plan"
        )

        st.write(
            """
            Based on your resume, career match and skill gaps,
            the following actions should be completed in order.
            """
        )


        if resume_plan:

            for index, item in enumerate(
                resume_plan[:10],
                start=1
            ):

                skill_name = format_skill_name(
                    item["skill"]
                )


                st.subheader(
                    f"{index}. Improve {skill_name}"
                )


                action_col1, action_col2, action_col3 = st.columns(3)


                with action_col1:

                    st.metric(
                        "Current Level",
                        f"{item['current']}/5"
                    )


                with action_col2:

                    st.metric(
                        "Required Level",
                        f"{item['required']}/5"
                    )


                with action_col3:

                    st.metric(
                        "Skill Gap",
                        f"{item['gap']}"
                    )


                st.write(
                    f"""
                    **Priority:** {item['priority']}

                    **Recommended action:** Study and practice
                    {skill_name}, complete practical exercises,
                    and build a portfolio project demonstrating
                    this skill.
                    """
                )


                st.divider()


        else:

            st.success(
                """
                🎉 No major learning actions are currently required.
                Focus on projects, portfolio development and job
                preparation.
                """
            )


        # ====================================================
        # STEP 5.7
        # RESUME-BASED LEARNING ROADMAP
        # ====================================================

        st.header(
            "7️⃣ Resume-Based Learning Roadmap"
        )

        st.write(
            f"""
            This roadmap is personalized for your detected
            resume skills and recommended career:
            **{best_resume_career}**
            """
        )


        try:

            resume_roadmap = generate_roadmap(
                best_resume_career,
                resume_skill_values
            )

        except Exception as e:

            resume_roadmap = None

            st.warning(
                "The resume-based roadmap could not be generated."
            )


        display_roadmap(
            resume_roadmap,
            prefix="resume"
        )


        # ====================================================
        # CAREER EXPLANATION
        # ====================================================

        st.header(
            "💡 Why Was This Career Recommended?"
        )


        try:

            explanation = explain_career(
                resume_skill_values,
                best_resume_career,
                SKILLS
            )

            st.write(
                explanation
            )

        except Exception:

            st.info(
                "Detailed career explanation is not available."
            )


        # ====================================================
        # CAREER PROFILE
        # ====================================================

        st.header(
            "💼 Recommended Career Profile"
        )


        if "career" in profiles.columns:

            profile_rows = profiles[
                profiles["career"] == best_resume_career
            ]

        else:

            profile_rows = pd.DataFrame()


        if not profile_rows.empty:

            profile = profile_rows.iloc[0]

            col1, col2 = st.columns(2)


            with col1:

                if "description" in profile:

                    st.subheader(
                        "📖 Description"
                    )

                    st.write(
                        profile["description"]
                    )


                if "tools" in profile:

                    st.subheader(
                        "🛠️ Tools"
                    )

                    st.write(
                        profile["tools"]
                    )


                if "difficulty" in profile:

                    st.subheader(
                        "📊 Difficulty"
                    )

                    st.write(
                        profile["difficulty"]
                    )


            with col2:

                if "job_tasks" in profile:

                    st.subheader(
                        "💼 Job Tasks"
                    )

                    st.write(
                        profile["job_tasks"]
                    )


                if "recommended_projects" in profile:

                    st.subheader(
                        "🚀 Recommended Projects"
                    )

                    st.write(
                        profile["recommended_projects"]
                    )


                if "learning_path" in profile:

                    st.subheader(
                        "🗺️ Learning Path"
                    )

                    st.write(
                        profile["learning_path"]
                    )


        # ====================================================
        # EXTRACTED TEXT
        # ====================================================

        with st.expander(
            "📄 View Extracted Resume Text"
        ):

            st.text(
                resume_text
            )


# ============================================================
# ML MODEL EVALUATION
# ============================================================

elif page == "📊 ML Model Evaluation":

    st.header("📊 Machine Learning Model Evaluation")

    st.write(
        """
        This section evaluates the trained machine-learning model
        using the test portion of the student dataset.

        The evaluation helps determine how accurately the model
        predicts career categories for students whose data was
        not used during training.
        """
    )

    st.divider()

    # ========================================================
    # LOAD DATA
    # ========================================================

    try:

        evaluation_df = pd.read_csv(
            "data/students.csv"
        )

    except Exception as e:

        st.error("❌ Could not load students.csv.")
        st.exception(e)
        st.stop()

    if "career" not in evaluation_df.columns:

        st.error(
            "❌ The dataset does not contain the 'career' column."
        )

        st.stop()

    missing_skills = [
        skill
        for skill in SKILLS
        if skill not in evaluation_df.columns
    ]

    if missing_skills:

        st.error(
            "❌ The following skill columns are missing:"
        )

        st.write(missing_skills)

        st.stop()

    # ========================================================
    # PREPARE DATA
    # ========================================================

    evaluation_df = evaluation_df.dropna(
        subset=["career"]
    )

    for skill in SKILLS:

        evaluation_df[skill] = pd.to_numeric(
            evaluation_df[skill],
            errors="coerce"
        )

        evaluation_df[skill] = (
            evaluation_df[skill]
            .fillna(0)
            .clip(0, 5)
        )

    X_eval = evaluation_df[SKILLS]

    y_eval = evaluation_df["career"]

    # ========================================================
    # SAME TRAIN / TEST SPLIT
    # ========================================================

    try:

        X_train_eval, X_test_eval, y_train_eval, y_test_eval = (
            train_test_split(
                X_eval,
                y_eval,
                test_size=0.20,
                random_state=42,
                stratify=y_eval
            )
        )

    except Exception as e:

        st.error(
            "❌ Could not create the evaluation test set."
        )

        st.exception(e)

        st.stop()

    # ========================================================
    # MODEL PREDICTIONS
    # ========================================================

    try:

        predictions = model.predict(
            X_test_eval
        )

    except Exception as e:

        st.error(
            "❌ Model evaluation failed."
        )

        st.exception(e)

        st.stop()

    # ========================================================
    # METRICS
    # ========================================================

    accuracy = accuracy_score(
        y_test_eval,
        predictions
    )

    report = classification_report(
        y_test_eval,
        predictions,
        output_dict=True,
        zero_division=0
    )

    weighted_precision = report[
        "weighted avg"
    ]["precision"]

    weighted_recall = report[
        "weighted avg"
    ]["recall"]

    weighted_f1 = report[
        "weighted avg"
    ]["f1-score"]

    # ========================================================
    # MAIN METRICS
    # ========================================================

    st.subheader(
        "📈 Model Performance"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Accuracy",
            f"{accuracy * 100:.2f}%"
        )

    with col2:

        st.metric(
            "Precision",
            f"{weighted_precision * 100:.2f}%"
        )

    with col3:

        st.metric(
            "Recall",
            f"{weighted_recall * 100:.2f}%"
        )

    with col4:

        st.metric(
            "F1 Score",
            f"{weighted_f1 * 100:.2f}%"
        )

    st.divider()

    # ========================================================
    # TEST SET INFORMATION
    # ========================================================

    st.subheader(
        "🧪 Test Dataset Information"
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Total Students",
            len(evaluation_df)
        )

    with col2:

        st.metric(
            "Training Samples",
            len(X_train_eval)
        )

    with col3:

        st.metric(
            "Testing Samples",
            len(X_test_eval)
        )

    st.divider()

    # ========================================================
    # INTERPRETATION
    # ========================================================

    st.subheader(
        "🧠 Evaluation Interpretation"
    )

    if accuracy >= 0.90:

        st.success(
            "🟢 Excellent model performance. "
            "The model is correctly classifying most test students."
        )

    elif accuracy >= 0.75:

        st.info(
            "🟡 Good model performance. "
            "The model provides useful career predictions, "
            "but there is room for improvement."
        )

    elif accuracy >= 0.60:

        st.warning(
            "🟠 Moderate model performance. "
            "Consider improving the dataset and feature quality."
        )

    else:

        st.error(
            "🔴 Low model performance. "
            "The dataset or model configuration should be improved."
        )

    st.divider()

    # ========================================================
    # CLASSIFICATION REPORT
    # ========================================================

    st.subheader(
        "📋 Classification Report"
    )

    report_df = pd.DataFrame(
        report
    ).transpose()

    report_df = report_df.round(
        3
    )

    st.dataframe(
        report_df,
        use_container_width=True
    )

    st.divider()

    # ========================================================
    # CONFUSION MATRIX
    # ========================================================

    st.subheader(
        "🔲 Confusion Matrix"
    )

    try:

        from sklearn.metrics import confusion_matrix

        confusion = confusion_matrix(
            y_test_eval,
            predictions,
            labels=model.classes_
        )

        confusion_df = pd.DataFrame(
            confusion,
            index=model.classes_,
            columns=model.classes_
        )

        st.dataframe(
            confusion_df,
            use_container_width=True
        )

        st.caption(
            """
            Rows represent the actual career.
            Columns represent the career predicted by the model.
            Higher values along the diagonal indicate correct predictions.
            """
        )

    except Exception as e:

        st.warning(
            "Confusion matrix could not be generated."
        )

    st.divider()

    # ========================================================
    # FEATURE IMPORTANCE
    # ========================================================

    st.subheader(
        "⭐ Most Important Skills"
    )

    if hasattr(
        model,
        "feature_importances_"
    ):

        importance_df = pd.DataFrame({

            "Skill": SKILLS,

            "Importance":
                model.feature_importances_

        })

        importance_df = (
            importance_df
            .sort_values(
                "Importance",
                ascending=False
            )
        )

        importance_display = (
            importance_df
            .head(10)
            .copy()
        )

        importance_display["Skill"] = (
            importance_display["Skill"]
            .str.replace(
                "_",
                " ",
                regex=False
            )
        )

        st.dataframe(
            importance_display,
            use_container_width=True,
            hide_index=True
        )

        chart_data = (
            importance_display
            .set_index("Skill")
        )

        st.bar_chart(
            chart_data["Importance"]
        )

    else:

        st.info(
            "Feature importance is not available for this model."
        )

    st.divider()

    # ========================================================
    # MODEL INFORMATION
    # ========================================================

    st.subheader(
        "🤖 Model Information"
    )

    model_col1, model_col2, model_col3 = st.columns(3)

    with model_col1:

        st.write(
            "**Algorithm:** Random Forest"
        )

    with model_col2:

        if hasattr(model, "n_estimators"):

            st.write(
                f"**Trees:** {model.n_estimators}"
            )

    with model_col3:

        st.write(
            f"**Features:** {len(SKILLS)}"
        )

    st.write(
        f"**Career Classes:** {len(model.classes_)}"
    )

    st.write(
        "**Train/Test Split:** 80% / 20%"
    )

    st.write(
        "**Random State:** 42"
    )

    st.success(
        "✅ ML Model Evaluation completed successfully."
    )


# ============================================================
# ABOUT PROJECT
# ============================================================

        
elif page == "ℹ️ About the Project":

    st.header(
        "ℹ️ About AI Career Navigator"
    )


    st.write(
        """
        AI Career Navigator is a machine-learning based
        career recommendation system designed to help students
        identify suitable technology careers and understand
        the skills required to become job-ready.
        """
    )


    st.divider()


    # ========================================================
    # OBJECTIVE
    # ========================================================

    st.subheader(
        "🎯 Project Objective"
    )

    st.write(
        """
        The system analyzes student skills or resumes and
        recommends suitable technology careers. It then
        identifies skill gaps and creates a personalized
        learning roadmap.
        """
    )


    # ========================================================
    # ML
    # ========================================================

    st.subheader(
        "🤖 Machine Learning"
    )

    st.write(
        """
        A Random Forest machine-learning model is trained
        using student skill data and career labels.
        """
    )


    # ========================================================
    # HYBRID MATCHING
    # ========================================================

    st.subheader(
        "🧠 Hybrid Career Recommendation"
    )

    st.write(
        """
        The final career recommendation combines:

        • Machine-learning prediction
        • Skill similarity
        • Core skill compatibility
        • Career requirements
        """
    )


    # ========================================================
    # RESUME ANALYSIS
    # ========================================================

    st.subheader(
        "📄 Resume Analysis"
    )

    st.write(
        """
        The Resume Analyzer extracts text from a PDF,
        detects skills, ranks the top five careers,
        calculates career readiness, identifies skill gaps
        and creates a resume-based learning roadmap.
        """
    )


    # ========================================================
    # STEP 5
    # ========================================================

    st.subheader(
        "📊 Step 5 - Resume Intelligence"
    )

    st.write(
        """
        Step 5 adds seven major resume-analysis features:

        1. Resume Skill Summary
        2. Top 5 Career Matches
        3. Career Compatibility Chart
        4. Career Readiness
        5. Detailed Skill Gaps
        6. Recommended Action Plan
        7. Resume-Based Learning Roadmap
        """
    )


    # ========================================================
    # TECHNOLOGIES
    # ========================================================

    st.subheader(
        "🛠️ Technologies Used"
    )

    technologies = [

        "Python",
        "Streamlit",
        "Pandas",
        "Scikit-learn",
        "Random Forest",
        "Joblib",
        "PDF Text Extraction",
        "Machine Learning",
        "Career Knowledge Base",
        "Skill Gap Analysis"

    ]


    for technology in technologies:

        st.write(
            f"• {technology}"
        )


    # ========================================================
    # SYSTEM PIPELINE
    # ========================================================

    st.subheader(
        "🔄 Complete System Pipeline"
    )

    st.code(
        """
Student
   ↓
Skill Input / Resume PDF
   ↓
Resume Text Extraction
   ↓
Skill Detection
   ↓
30-Skill Vector
   ↓
Machine Learning Model
   ↓
Hybrid Career Matching
   ↓
Top 5 Career Matches
   ↓
Career Compatibility Chart
   ↓
Career Requirements
   ↓
Skill Gap Analysis
   ↓
Career Readiness
   ↓
Recommended Action Plan
   ↓
Resume-Based Learning Roadmap
   ↓
Portfolio Projects
   ↓
Job Readiness
        """
    )


    st.success(
        "🎯 AI Career Navigator — From Resume to Career."
    )


# ============================================================
# SIDEBAR FOOTER
# ============================================================

st.sidebar.divider()

st.sidebar.caption(
    "AI Career Navigator"
)

st.sidebar.caption(
    "Skills → Career → Skill Gap → Roadmap"
)

st.markdown(
    """
    <div class="footer">

    🎯 <b>AI Career Navigator</b>

    <br>

    Machine Learning • Skill Gap Analysis • Resume Analysis
    • Personalized Learning Roadmap

    </div>
    """,
    unsafe_allow_html=True
)