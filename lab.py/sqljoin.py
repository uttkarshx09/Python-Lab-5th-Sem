def mini_inner_join(table1, table2, key1, key2):
    result = []

    for row1 in table1:
        for row2 in table2:
            if row1[key1] == row2[key2]:
                merged = {**row1, **row2}
                result.append(merged)

    return result


# TABLE 1
students = [
    {"id": "1", "name": "Alice"},
    {"id": "2", "name": "Bob"},
    {"id": "3", "name": "Charlie"},
]

# TABLE 2
marks = [
    {"student_id": "1", "math": 90},
    {"student_id": "2", "math": 85},
]

# INNER JOIN students.id = marks.student_id
joined = mini_inner_join(students, marks, "id", "student_id")

print(joined)
