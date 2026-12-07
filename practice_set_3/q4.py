import csv

tourists = [
    {"name": "Emma", "country": "UK", "nights": 4, "spend_usd": 800},
    {"name": "Yuki", "country": "Japan", "nights": 6, "spend_usd": 1200},
    {"name": "Liam", "country": "USA", "nights": 3, "spend_usd": 650},
]
fields = ["name", "country", "nights", "spend_usd"]


with open("tourists.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(tourists)


with open("tourists.csv", "a", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writerow({"name": "Priya", "country": "India", "nights": 2, "spend_usd": 300})


with open("tourists.csv", "r") as file:
    print(file.read().strip())


with open("tourists.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    row_count = 0
    total_spend = 0

    for row in reader:
        row_count += 1
        total_spend += int(row["spend_usd"])

    print(f"Rows (without header): {row_count}")
    print(f"Total spend: USD {total_spend}")