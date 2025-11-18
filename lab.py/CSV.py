import csv

# -----------------------------
# Create CSV File
# -----------------------------
header = ["id", "name", "age"]
rows = [
    [1, "Alice", 21],
    [2, "Bob", 25],
    [3, "Charlie", 23]
]

filename = "students.csv"

# Writing CSV
with open(filename, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(rows)

print("CSV file created successfully.")

# -----------------------------
# Load CSV into Internal Data Structure
# Each row becomes a dict
# -----------------------------
data = []
with open(filename, "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        data.append(row)

print("Loaded Data Structure:")
print(data)


import csv

with open('data.csv', 'r', newline='') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)