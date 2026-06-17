import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Load data
df = pd.read_csv("heat_data.csv")

# Create hotspot labels
threshold = 40
df["hotspot"] = (df["temperature"] > threshold).astype(int)

# Features and target
X = df[["ndvi", "building_density"]]
y = df["hotspot"]

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# Predictions
df["prediction"] = model.predict(X)

print("\nHeat Hotspot Analysis")
print(df)

# Feature Importance
importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

print("\nFeature Importance")
print(importance.sort_values(
    by="Importance",
    ascending=False
))
