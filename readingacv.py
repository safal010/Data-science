import csv

with open("student_performance.csv", "r", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)
    print(header)

    pass_count = 0
    fail_count = 0
    above_90_count = 0 

    all_cities = []

    for row in reader:
        student_id = row[0]
        final_score = int(row[-2]) 
        status = row[-1]
        city = row[1].strip()
        all_cities.append(city)

        unique_cities = set(all_cities)

        if status == "Pass":
            print(student_id, " passed the exam")
            pass_count += 1
        else:
            print(student_id, " failed the exam")
            fail_count += 1

        if final_score >= 90:
            above_90_count += 1

       

    
    print("Total Passed:", pass_count)
    print("Total Failed:", fail_count)
    print("Students with 90+ score:", above_90_count)

    print("Student By City")
    for city in unique_cities:
        count = all_cities.count(city)
        print(city, " : ", count)