import os
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC

from sklearn.metrics import accuracy_score

DATA_PATH = "dataset/diabetes.csv.xlsx"

df = pd.read_excel(DATA_PATH)

print("\n================ DATASET INFO ================\n")
print(df.head())

print("\nShape :", df.shape)

print("\nMissing Values")
print(df.isnull().sum())

zero_columns = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI"
]

for col in zero_columns:
    df[col] = df[col].replace(0, pd.NA)
    df[col] = df[col].fillna(df[col].median())

print("\nMissing Values After Cleaning\n")
print(df.isnull().sum())

print("\nAfter Cleaning\n")
print(df.describe())

X = df.drop("Outcome", axis=1)
y = df["Outcome"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

models = {

    "Logistic Regression":
        LogisticRegression(max_iter=1000),

    "Decision Tree":
        DecisionTreeClassifier(random_state=42),

    "Random Forest":
        RandomForestClassifier(random_state=42),

    "KNN":
        KNeighborsClassifier(),

    "SVM":
        SVC(probability=True)
}

best_model = None
best_accuracy = 0

print("\n============= MODEL ACCURACY =============\n")

for name, model in models.items():

    model.fit(X_train_scaled, y_train)

    prediction = model.predict(X_test_scaled)

    accuracy = accuracy_score(y_test, prediction)

    print(f"{name} : {accuracy:.4f}")

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = model

print("\n===========================================")
print(f"Best Accuracy : {best_accuracy:.4f}")
print("===========================================")

os.makedirs("model", exist_ok=True)

joblib.dump(best_model, "model/diabetes_model.pkl")
joblib.dump(scaler, "model/scaler.pkl")

print("\nModel Saved Successfully!")
print("Scaler Saved Successfully!")