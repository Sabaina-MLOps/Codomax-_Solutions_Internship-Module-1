import pickle

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

# 1. Load the data
df = pd.read_csv("data/diabetes.csv")
print(df.shape)
print(df.head())

# 2. Treat impossible zeros as missing values
zero_as_missing = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
df[zero_as_missing] = df[zero_as_missing].replace(0, np.nan)
print(df.isnull().sum())

# 3. Features and target
X = df.drop(columns=["Outcome"])
y = df["Outcome"]

# 4. Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 5. Candidate models (imputation is learned from training data only)
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(max_depth=4, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=200, random_state=42),
}

best_name, best_pipeline, best_auc = None, None, 0

for name, clf in models.items():
    pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("model", clf),
    ])
    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)
    probabilities = pipeline.predict_proba(X_test)[:, 1]
    auc = roc_auc_score(y_test, probabilities)

    print(f"\n=== {name} ===")
    print(confusion_matrix(y_test, predictions))
    print(classification_report(y_test, predictions))
    print("ROC-AUC:", round(auc, 3))

    if auc > best_auc:
        best_name, best_pipeline, best_auc = name, pipeline, auc

print(f"\nBest model by ROC-AUC: {best_name} ({best_auc:.3f})")

# Note: selecting the "best" model on the test set, as done here for simplicity,
# slightly overestimates performance. For more rigorous work, use cross-validation
# on the training data and keep the test set for a single final evaluation.

# 6. Save the best model
with open("models/diabetes_model.pkl", "wb") as f:
    pickle.dump(best_pipeline, f)
