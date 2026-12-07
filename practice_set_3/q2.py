import csv
with open("menu.csv","r",newline="") as file:
    reader = csv.reader(file)
    header = next(reader)
    print("Header: ", header)

    total_price =  0
    max_price = 0
    most_expensive_item = "" 
    for row in reader:
        raw_price = row[1]
        price_type = type(raw_price).__name__
        price = int(raw_price)

        print(f"{row} -> {price_type} converted to {price}")

        total_price += price
        if price > max_price:
            max_price = price
            most_expensive_item = row[0]

    print(f"Total of all items: Rs {total_price}")
    print(f"Most expensive: {most_expensive_item} {max_price}")