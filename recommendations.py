import pandas as pd
import folium

# Load data
df = pd.read_csv("heat_data.csv")

# Recommendation Function
def recommend(ndvi, density):

    recommendations = []

    if ndvi < 0.2:
        recommendations.append("Plant Trees")

    if density > 0.8:
        recommendations.append("Cool Roofs")

    if len(recommendations) == 0:
        recommendations.append("No Immediate Action Needed")

    return ", ".join(recommendations)

# Generate recommendations
df["recommendation"] = df.apply(
    lambda row: recommend(
        row["ndvi"],
        row["building_density"]
    ),
    axis=1
)

# Create map
m = folium.Map(
    location=[24.50, 86.72],
    zoom_start=12
)

for _, row in df.iterrows():

    color = "red" if row["temperature"] > 40 else "green"

    folium.CircleMarker(
        location=[row["lat"], row["lon"]],
        radius=8,
        color=color,
        fill=True,
        popup=f"""
Temperature: {row['temperature']}°C
<br>
Recommendation: {row['recommendation']}
"""
    ).add_to(m)

# Save map
m.save("recommendation_map.html")

print(df[[
    "lat",
    "lon",
    "temperature",
    "recommendation"
]])

print("\nMap saved as recommendation_map.html")