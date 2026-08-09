import os
import webbrowser
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


print("\n" + "=" * 55)
print("           IRIS FLOWER CLASSIFICATION")
print("=" * 55)


# Get the folder where this Python file is located
folder = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(folder, "Iris.csv")

# Load dataset
df = pd.read_csv(csv_path)

# Remove ID column if present
if "Id" in df.columns:
    df = df.drop("Id", axis=1)


# Dataset information
print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nSpecies distribution:")
print(df["Species"].value_counts())


# Features and target
X = df.drop("Species", axis=1)
y = df["Species"]


# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))


# Train Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)


# Prediction
y_pred = model.predict(X_test)


# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print(f"\nAccuracy: {accuracy * 100:.2f}%")


# Classification report
print("\nClassification Report:")
print(classification_report(y_test, y_pred))


# Example prediction
example = pd.DataFrame(
    [[5.1, 3.5, 1.4, 0.2]],
    columns=X.columns
)

prediction = model.predict(example)[0]

print("\nExample Prediction:")
print("Measurements:", [5.1, 3.5, 1.4, 0.2])
print("Predicted Species:", prediction)


# Feature importance
importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
}).sort_values("Importance", ascending=False)

print("\nFeature Importance:")
print(importance)


# Save trained model
model_path = os.path.join(folder, "iris_model.pkl")
joblib.dump(model, model_path)

print("\nModel saved as: iris_model.pkl")


# ============================================================
# GRAPH 1 - Species Distribution
# ============================================================

plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Species")
plt.title("Iris Species Distribution")
plt.xlabel("Species")
plt.ylabel("Count")
plt.tight_layout()

graph1 = os.path.join(folder, "species_distribution.png")
plt.savefig(graph1, dpi=150)
plt.close()


# ============================================================
# GRAPH 2 - Sepal Scatter Plot
# ============================================================

plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="SepalLengthCm",
    y="SepalWidthCm",
    hue="Species",
    s=80
)

plt.title("Sepal Length vs Sepal Width")
plt.xlabel("Sepal Length (cm)")
plt.ylabel("Sepal Width (cm)")
plt.tight_layout()

graph2 = os.path.join(folder, "sepal_scatter.png")
plt.savefig(graph2, dpi=150)
plt.close()


# ============================================================
# GRAPH 3 - Petal Scatter Plot
# ============================================================

plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="PetalLengthCm",
    y="PetalWidthCm",
    hue="Species",
    s=80
)

plt.title("Petal Length vs Petal Width")
plt.xlabel("Petal Length (cm)")
plt.ylabel("Petal Width (cm)")
plt.tight_layout()

graph3 = os.path.join(folder, "petal_scatter.png")
plt.savefig(graph3, dpi=150)
plt.close()


# ============================================================
# GRAPH 4 - Feature Importance
# ============================================================

plt.figure(figsize=(8, 5))
sns.barplot(
    data=importance,
    x="Importance",
    y="Feature"
)

plt.title("Random Forest Feature Importance")
plt.xlabel("Importance")
plt.ylabel("Feature")
plt.tight_layout()

graph4 = os.path.join(folder, "feature_importance.png")
plt.savefig(graph4, dpi=150)
plt.close()


# ============================================================
# GRAPH 5 - Confusion Matrix
# ============================================================

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(7, 5))
sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=model.classes_,
    yticklabels=model.classes_
)

plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.tight_layout()

graph5 = os.path.join(folder, "confusion_matrix.png")
plt.savefig(graph5, dpi=150)
plt.close()


# ============================================================
# RESULTS
# ============================================================

print("\nGraphs saved successfully!")

print("\nGenerated files:")
print("1. iris_model.pkl")
print("2. species_distribution.png")
print("3. sepal_scatter.png")
print("4. petal_scatter.png")
print("5. feature_importance.png")
print("6. confusion_matrix.png")


# ============================================================
# AUTOMATICALLY OPEN ALL GRAPHS
# ============================================================

print("\nOpening graphs...")

for graph in [graph1, graph2, graph3, graph4, graph5]:
    webbrowser.open("file://" + os.path.abspath(graph))


print("\n" + "=" * 55)
print("        IRIS CLASSIFICATION COMPLETED")
print("=" * 55)