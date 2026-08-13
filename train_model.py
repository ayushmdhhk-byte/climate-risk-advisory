import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

# Sample climate dataset
data = {
    "temperature": [
        22, 24, 26, 28, 30, 32, 35, 38,
        23, 25, 27, 29, 31, 34, 36, 39,
        21, 25, 28, 33, 37, 40, 24, 30
    ],
    "rainfall": [
        10, 15, 20, 25, 30, 40, 50, 80,
        12, 18, 22, 35, 45, 60, 70, 120,
        5, 25, 40, 75, 100, 150, 20, 55
    ],
    "humidity": [
        40, 45, 50, 55, 60, 65, 70, 80,
        42, 48, 52, 58, 68, 75, 82, 90,
        35, 55, 65, 78, 88, 95, 50, 72
    ],
    "wind_speed": [
        5, 7, 8, 10, 12, 15, 18, 25,
        6, 8, 10, 13, 16, 20, 22, 30,
        4, 9, 14, 19, 24, 35, 8, 17
    ],
    "risk": [
        "Low", "Low", "Low", "Low", "Medium", "Medium", "Medium", "High",
        "Low", "Low", "Low", "Medium", "Medium", "High", "High", "High",
        "Low", "Low", "Medium", "High", "High", "High", "Low", "Medium"
    ]
}

df = pd.DataFrame(data)

# Features and target
X = df[["temperature", "rainfall", "humidity", "wind_speed"]]
y = df["risk"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# Train Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print(f"Model Accuracy: {accuracy * 100:.2f}%")

# Save model
joblib.dump(model, "climate_model.pkl")

print("Model saved successfully as climate_model.pkl")