import csv


with open("rainfall.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["district", "date", "rain_mm"])
    writer.writerows([
        ["Kaski", "2026-07-10", 145.5],
        ["Kathmandu", "2026-07-10", 32.0],
        ["Sunsari", "2026-07-10", 88.4],
        ["Jumla", "2026-07-10", 4.2],
        ["Chitwan", "2026-07-10", 66.0]
    ])


with open("rainfall.csv", "r", newline="") as infile, open("rain_alerts.csv", "w", newline="") as outfile:
    reader = csv.DictReader(infile)
    new_fields = reader.fieldnames + ["alert"]

    writer = csv.DictWriter(outfile, fieldnames=new_fields)
    writer.writeheader()

    alert_count = 0

    for row in reader:
        rain = float(row["rain_mm"])

        if rain >= 100:
            row["alert"] = "RED"
        elif rain >= 64.5:
            row["alert"] = "ORANGE"
        else:
            continue  

        writer.writerow(row)
        alert_count += 1

# 3. Print the new file and alert count
with open("rain_alerts.csv", "r") as file:
    print(file.read().strip())

print(f"Districts with an alert: {alert_count}")