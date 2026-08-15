import os
import joblib
import pandas as pd
import numpy as np

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)


# ============================================================
# CONFIGURATION
# ============================================================

DATA_PATH = "data/students.csv"
MODEL_PATH = "models/career_model.pkl"
EVALUATION_PATH = "models/model_evaluation.pkl"


# ============================================================
# EXPECTED SKILLS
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


TARGET = "career"


# ============================================================
# HEADER
# ============================================================

print("=" * 70)
print("AI CAREER NAVIGATOR - MODEL TRAINING & EVALUATION")
print("=" * 70)


# ============================================================
# CHECK DATASET
# ============================================================

print("\nLoading dataset...")

if not os.path.exists(DATA_PATH):

    raise FileNotFoundError(
        f"""
Dataset not found:

{DATA_PATH}

Make sure your dataset is located at:

data/students.csv
"""
    )


df = pd.read_csv(DATA_PATH)


print(
    f"Dataset loaded successfully: "
    f"{df.shape[0]} rows, {df.shape[1]} columns"
)


# ============================================================
# CHECK TARGET
# ============================================================

if TARGET not in df.columns:

    raise ValueError(
        """
The dataset does not contain the required
'career' column.
"""
    )


# ============================================================
# CHECK SKILLS
# ============================================================

missing_skills = [

    skill

    for skill in SKILLS

    if skill not in df.columns

]


if missing_skills:

    print("\nMissing skill columns:")

    for skill in missing_skills:

        print(f"  - {skill}")

    raise ValueError(
        "Dataset does not contain all required skill columns."
    )


print(
    "\nAll required skill columns found successfully."
)


# ============================================================
# REMOVE EMPTY TARGET ROWS
# ============================================================

before = len(df)

df = df.dropna(
    subset=[TARGET]
)

after = len(df)


if before != after:

    print(
        f"\nRemoved {before - after} rows "
        "with missing career labels."
    )


# ============================================================
# CONVERT SKILLS TO NUMERIC
# ============================================================

for skill in SKILLS:

    df[skill] = pd.to_numeric(
        df[skill],
        errors="coerce"
    )


# ============================================================
# HANDLE MISSING VALUES
# ============================================================

missing_values = df[SKILLS].isna().sum().sum()


if missing_values > 0:

    print(
        f"\nFound {missing_values} missing skill values."
    )

    df[SKILLS] = df[SKILLS].fillna(0)


# ============================================================
# LIMIT SKILL VALUES
# ============================================================

for skill in SKILLS:

    df[skill] = df[skill].clip(
        lower=0,
        upper=5
    )


# ============================================================
# CAREER DISTRIBUTION
# ============================================================

print("\nCareer distribution:")
print("-" * 40)

career_counts = df[TARGET].value_counts()


for career, count in career_counts.items():

    print(
        f"{career:<35} {count}"
    )


print(
    f"\nTotal careers: {df[TARGET].nunique()}"
)


# ============================================================
# PREPARE DATA
# ============================================================

X = df[SKILLS].copy()

y = df[TARGET].copy()


# ============================================================
# TRAIN / TEST SPLIT
# ============================================================

print("\nSplitting dataset...")


X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.20,

    random_state=42,

    stratify=y

)


print(
    f"Training samples: {len(X_train)}"
)

print(
    f"Testing samples: {len(X_test)}"
)


# ============================================================
# CREATE RANDOM FOREST
# ============================================================

print("\nCreating Random Forest model...")


model = RandomForestClassifier(

    n_estimators=500,

    max_depth=None,

    min_samples_split=2,

    min_samples_leaf=1,

    max_features="sqrt",

    class_weight="balanced",

    random_state=42,

    n_jobs=-1

)


# ============================================================
# TRAIN MODEL
# ============================================================

print("\nTraining model...")


model.fit(

    X_train,

    y_train

)


print(
    "Model training completed successfully."
)


# ============================================================
# TEST PREDICTIONS
# ============================================================

print("\nGenerating test predictions...")


predictions = model.predict(
    X_test
)


# ============================================================
# ACCURACY
# ============================================================

accuracy = accuracy_score(

    y_test,

    predictions

)


# ============================================================
# PRECISION
# ============================================================

precision = precision_score(

    y_test,

    predictions,

    average="weighted",

    zero_division=0

)


# ============================================================
# RECALL
# ============================================================

recall = recall_score(

    y_test,

    predictions,

    average="weighted",

    zero_division=0

)


# ============================================================
# F1 SCORE
# ============================================================

f1 = f1_score(

    y_test,

    predictions,

    average="weighted",

    zero_division=0

)


# ============================================================
# PRINT BASIC METRICS
# ============================================================

print("\n")
print("=" * 70)
print("MODEL EVALUATION")
print("=" * 70)


print(
    f"\nAccuracy:  "
    f"{accuracy * 100:.2f}%"
)


print(
    f"Precision: "
    f"{precision * 100:.2f}%"
)


print(
    f"Recall:    "
    f"{recall * 100:.2f}%"
)


print(
    f"F1 Score:  "
    f"{f1 * 100:.2f}%"
)


# ============================================================
# CLASSIFICATION REPORT
# ============================================================

print("\n")
print("=" * 70)
print("CLASSIFICATION REPORT")
print("=" * 70)


report = classification_report(

    y_test,

    predictions,

    zero_division=0

)


print(report)


# ============================================================
# CONFUSION MATRIX
# ============================================================

print("\n")
print("=" * 70)
print("CONFUSION MATRIX")
print("=" * 70)


labels = sorted(
    y.unique()
)


cm = confusion_matrix(

    y_test,

    predictions,

    labels=labels

)


print("\nCareer labels:")

print(
    labels
)


print("\nConfusion Matrix:")

print(
    cm
)


# ============================================================
# CROSS VALIDATION
# ============================================================

print("\n")
print("=" * 70)
print("5-FOLD CROSS VALIDATION")
print("=" * 70)


print(
    "\nRunning cross-validation..."
)


cv_scores = cross_val_score(

    model,

    X,

    y,

    cv=5,

    scoring="accuracy",

    n_jobs=-1

)


cv_mean = cv_scores.mean()

cv_std = cv_scores.std()


print(
    "\nCross-validation scores:"
)


for index, score in enumerate(

    cv_scores,

    start=1

):

    print(
        f"Fold {index}: "
        f"{score * 100:.2f}%"
    )


print(
    f"\nMean CV Accuracy: "
    f"{cv_mean * 100:.2f}%"
)


print(
    f"CV Standard Deviation: "
    f"{cv_std * 100:.2f}%"
)


# ============================================================
# FEATURE IMPORTANCE
# ============================================================

print("\n")
print("=" * 70)
print("FEATURE IMPORTANCE")
print("=" * 70)


importance_df = pd.DataFrame({

    "skill": SKILLS,

    "importance":
        model.feature_importances_

})


importance_df = importance_df.sort_values(

    by="importance",

    ascending=False

)


print(
    "\nTop 15 important skills:"
)


for _, row in importance_df.head(15).iterrows():

    print(

        f"{row['skill']:<30}"
        f"{row['importance']:.4f}"

    )


# ============================================================
# SAVE MODEL
# ============================================================

print("\n")
print("Saving model...")


os.makedirs(

    "models",

    exist_ok=True

)


joblib.dump(

    model,

    MODEL_PATH

)


print(
    f"Model saved successfully:"
)

print(
    MODEL_PATH
)


# ============================================================
# SAVE EVALUATION RESULTS
# ============================================================

evaluation_data = {

    "accuracy":
        float(accuracy),

    "precision":
        float(precision),

    "recall":
        float(recall),

    "f1_score":
        float(f1),

    "cv_scores":
        cv_scores.tolist(),

    "cv_mean":
        float(cv_mean),

    "cv_std":
        float(cv_std),

    "confusion_matrix":
        cm.tolist(),

    "labels":
        labels,

    "classification_report":
        report,

    "feature_importance":
        importance_df.to_dict(
            orient="records"
        ),

    "number_of_features":
        len(SKILLS),

    "number_of_careers":
        len(model.classes_),

    "number_of_training_samples":
        len(X_train),

    "number_of_testing_samples":
        len(X_test)

}


joblib.dump(

    evaluation_data,

    EVALUATION_PATH

)


print(
    "\nEvaluation results saved successfully:"
)

print(
    EVALUATION_PATH
)


# ============================================================
# MODEL INFORMATION
# ============================================================

print("\n")
print("=" * 70)
print("MODEL INFORMATION")
print("=" * 70)


print(
    f"\nNumber of trees: "
    f"{model.n_estimators}"
)


print(
    f"Number of features: "
    f"{len(SKILLS)}"
)


print(
    f"Number of careers: "
    f"{len(model.classes_)}"
)


print(
    f"Training samples: "
    f"{len(X_train)}"
)


print(
    f"Testing samples: "
    f"{len(X_test)}"
)


print(
    "\nCareer classes:"
)


for career in model.classes_:

    print(
        f"  ✓ {career}"
    )


# ============================================================
# FINAL RESULT
# ============================================================

print("\n")
print("=" * 70)
print("MODEL TRAINING & EVALUATION COMPLETE!")
print("=" * 70)


print(
    """
Your model has now been:

✓ Trained
✓ Tested
✓ Evaluated
✓ Cross-validated
✓ Analyzed for feature importance
✓ Saved

Generated files:

models/career_model.pkl
models/model_evaluation.pkl
"""
)