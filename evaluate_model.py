import pandas as pd
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    precision_score,
    recall_score,
    f1_score
)


# ============================================================
# 1. FILE PATHS
# ============================================================

DATA_PATH = "data/students.csv"
MODEL_PATH = "models/career_model.pkl"


# ============================================================
# 2. SKILLS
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
# 3. LOAD DATA
# ============================================================

print("=" * 70)
print("AI CAREER NAVIGATOR - MODEL EVALUATION")
print("=" * 70)

print("\nLoading dataset...")

df = pd.read_csv(DATA_PATH)

print(
    f"Dataset shape: {df.shape}"
)


# ============================================================
# 4. LOAD MODEL
# ============================================================

print("\nLoading trained model...")

model = joblib.load(
    MODEL_PATH
)

print("Model loaded successfully.")


# ============================================================
# 5. PREPARE DATA
# ============================================================

X = df[SKILLS]

y = df["career"]


# ============================================================
# 6. SAME TRAIN/TEST SPLIT
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ============================================================
# 7. PREDICTIONS
# ============================================================

print("\nGenerating predictions...")

y_pred = model.predict(
    X_test
)


# ============================================================
# 8. BASIC METRICS
# ============================================================

accuracy = accuracy_score(
    y_test,
    y_pred
)

precision = precision_score(
    y_test,
    y_pred,
    average="weighted",
    zero_division=0
)

recall = recall_score(
    y_test,
    y_pred,
    average="weighted",
    zero_division=0
)

f1 = f1_score(
    y_test,
    y_pred,
    average="weighted",
    zero_division=0
)


# ============================================================
# 9. PRINT METRICS
# ============================================================

print("\n")
print("=" * 70)
print("OVERALL MODEL PERFORMANCE")
print("=" * 70)

print(
    f"Accuracy : {accuracy * 100:.2f}%"
)

print(
    f"Precision: {precision * 100:.2f}%"
)

print(
    f"Recall   : {recall * 100:.2f}%"
)

print(
    f"F1 Score : {f1 * 100:.2f}%"
)


# ============================================================
# 10. CLASSIFICATION REPORT
# ============================================================

print("\n")
print("=" * 70)
print("CLASSIFICATION REPORT")
print("=" * 70)

report = classification_report(
    y_test,
    y_pred,
    zero_division=0
)

print(report)


# ============================================================
# 11. CONFUSION MATRIX
# ============================================================

print("\nCreating confusion matrix...")

cm = confusion_matrix(
    y_test,
    y_pred,
    labels=model.classes_
)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=model.classes_
)

fig, ax = plt.subplots(
    figsize=(18, 18)
)

disp.plot(
    ax=ax,
    xticks_rotation=90,
    colorbar=False
)

plt.title(
    "Career Prediction Confusion Matrix"
)

plt.tight_layout()

plt.savefig(
    "confusion_matrix.png",
    dpi=200
)

plt.show()


# ============================================================
# 12. FEATURE IMPORTANCE
# ============================================================

print("\nCalculating feature importance...")

importance = pd.DataFrame({
    "Skill": SKILLS,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)


print("\n")
print("=" * 70)
print("FEATURE IMPORTANCE")
print("=" * 70)

print(
    importance.to_string(
        index=False
    )
)


# ============================================================
# 13. FEATURE IMPORTANCE GRAPH
# ============================================================

plt.figure(
    figsize=(12, 8)
)

plt.barh(
    importance["Skill"],
    importance["Importance"]
)

plt.xlabel(
    "Importance"
)

plt.ylabel(
    "Skill"
)

plt.title(
    "Skills Used by the Model for Career Prediction"
)

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig(
    "feature_importance.png",
    dpi=200
)

plt.show()


# ============================================================
# 14. TOP 10 IMPORTANT SKILLS
# ============================================================

print("\n")
print("=" * 70)
print("TOP 10 IMPORTANT SKILLS")
print("=" * 70)

top_10 = importance.head(10)

for index, row in top_10.iterrows():

    print(
        f"{row['Skill']:<25} "
        f"{row['Importance']:.4f}"
    )


# ============================================================
# 15. SAVE EVALUATION RESULTS
# ============================================================

metrics = pd.DataFrame({
    "Metric": [
        "Accuracy",
        "Precision",
        "Recall",
        "F1 Score"
    ],
    "Score": [
        accuracy,
        precision,
        recall,
        f1
    ]
})

metrics.to_csv(
    "model_metrics.csv",
    index=False
)

importance.to_csv(
    "feature_importance.csv",
    index=False
)


# ============================================================
# 16. FINISHED
# ============================================================

print("\n")
print("=" * 70)
print("EVALUATION COMPLETE")
print("=" * 70)

print(
    "Generated files:"
)

print(
    "1. confusion_matrix.png"
)

print(
    "2. feature_importance.png"
)

print(
    "3. model_metrics.csv"
)

print(
    "4. feature_importance.csv"
)

print("=" * 70)