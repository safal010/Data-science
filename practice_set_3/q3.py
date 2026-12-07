import csv


with open("marks.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "python", "stats", "english"])
    writer.writerows([
        ["Sandip", 78, 65, 82],
        ["Shanti", 92, 88, 74],
        ["Arjun", 45, 30, 61],
        ["Kritika", 67, 72, 90]
    ])


def get_grade(mark):
    if mark >= 90:
        return "A+"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B+"
    elif mark >= 60:
        return "B"
    elif mark >= 50:
        return "C+"
    elif mark >= 40:
        return "C"
    elif mark >= 35:
        return "D"
    else:
        return "NG"


with open("marks.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    
    passed_count = 0
    total_students = 0

    for row in reader:
        total_students += 1
        name = row["name"]
        
        
        marks = [
            int(row["python"]),
            int(row["stats"]),
            int(row["english"])
        ]
        
        
        grades = [get_grade(m) for m in marks]
        
        # Determine Pass or Not Graded
        if "NG" in grades:
            result = "Not Graded"
        else:
            result = "Pass"
            passed_count += 1
            
        print(f"{name:<8} {marks} {grades} {result}")

    print(f"Students passed: {passed_count} of {total_students}")