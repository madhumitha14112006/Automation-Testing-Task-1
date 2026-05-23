import csv

data = [
    ["username", "password"],
    ["admin", "1234"],
    ["test", "abcd"]
]

with open("login_data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)

print("CSV file created successfully!")

with open("login_data.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
