"""
Kyiv Road Damage Map (MVP)

Creates an interactive map of damaged road segments in the Dniprovskyi
District of Kyiv and a CSV table with their repair status.

Run:
    pip install -r requirements.txt
    python prototype.py
"""

import folium
import pandas as pd

# 1. Sample data: damaged road segments in the Dniprovskyi District
data = [
    {
        "id": "DNP-001",
        "location": "Brovarskyi Avenue (near Livoberezhna metro)",
        "cause": "Drone debris",
        "severity": "Medium (asphalt damage)",
        "status": "Under repair",
        "coords": [[50.4515, 30.5982], [50.4528, 30.6045]]
    },
    {
        "id": "DNP-002",
        "location": "Darnytska Square / Sobornosti Avenue",
        "cause": "Missile strike (blast wave)",
        "severity": "High (road surface must be replaced)",
        "status": "Awaiting assessment",
        "coords": [[50.4368, 30.6120], [50.4385, 30.6185]]
    },
    {
        "id": "DNP-003",
        "location": "Rusanivska Embankment",
        "cause": "Drone debris",
        "severity": "Low (one lane partly closed)",
        "status": "Repaired",
        "coords": [[50.4390, 30.5940], [50.4420, 30.5935]]
    }
]

df = pd.DataFrame(data)

# 2. Create an OpenStreetMap map centered on the Dniprovskyi District
dniprovskyi_map = folium.Map(location=[50.4450, 30.6050], zoom_start=13, tiles="OpenStreetMap")

# Line color depends on repair status
status_colors = {
    "Awaiting assessment": "red",
    "Under repair": "orange",
    "Repaired": "green"
}

# 3. Draw each damaged segment with a popup
for _, row in df.iterrows():
    color = status_colors.get(row["status"], "blue")
    popup_text = (
        f"<b>ID:</b> {row['id']}<br>"
        f"<b>Location:</b> {row['location']}<br>"
        f"<b>Cause:</b> {row['cause']}<br>"
        f"<b>Severity:</b> {row['severity']}<br>"
        f"<b>Status:</b> {row['status']}"
    )

    folium.PolyLine(
        locations=row["coords"],
        color=color,
        weight=6,
        opacity=0.85,
        popup=folium.Popup(popup_text, max_width=300)
    ).add_to(dniprovskyi_map)

# 4. Save the interactive map and the status table
dniprovskyi_map.save("dniprovskyi_damage_map.html")
df[["id", "location", "cause", "severity", "status"]].to_csv("damage_status_table.csv", index=False)

print("Done! Files created.")
