
# Q13: Road Project Progress Report
# Create, read, analyze, and report road project data using CSV.

import csv
from pathlib import Path

# Keep CSV files beside this Python script
folder = Path(__file__).parent

input_file = folder / "roads.csv"
output_file = folder / "roads_report.csv"

# Part 1: Create roads.csv
road_data = [
    ["project", "district", "length_km", "budget_crore",
     "spent_crore", "progress"],

    ["Mid-Hill Link", "Kaski", 42, 120, 96, 85],
    ["Valley Ring Road", "Kathmandu", 27, 300, 210, 60],
    ["Terai Feeder", "Bara", 18, 40, 44, 100],
    ["Mountain Access", "Solukhumbu", 35, 150, 30, 15]
]

with open(input_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerows(road_data)


# Part 2: Read the CSV and calculate project results
report_data = []

with open(input_file, "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        # Convert CSV strings into numbers
        length = float(row["length_km"])
        budget = float(row["budget_crore"])
        spent = float(row["spent_crore"])
        progress = int(row["progress"])

        # Calculate cost per kilometer
        cost_per_km = budget / length

        # Determine project status
        if progress == 100:
            status = "Completed"
        elif progress >= 50:
            status = "On track"
        else:
            status = "Delayed"

        # Check whether spending exceeds budget
        over_budget = spent > budget

        if over_budget:
            budget_message = "YES"
        else:
            budget_message = "no"

        # Save the calculated results
        report = {
            "project": row["project"],
            "district": row["district"],
            "cost_per_km": round(cost_per_km, 2),
            "status": status,
            "over_budget": budget_message
        }

        report_data.append(report)

        print(
            f"{row['project']:19} "
            f"{cost_per_km:5.2f} crore/km  "
            f"{status:9} over budget: {budget_message}"
        )


# Part 3: Write results to a new CSV file
with open(output_file, "w", newline="", encoding="utf-8") as file:

    fieldnames = [
        "project",
        "district",
        "cost_per_km",
        "status",
        "over_budget"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    writer.writerows(report_data)


print(f"Saved roads_report.csv with {len(report_data)} projects")
