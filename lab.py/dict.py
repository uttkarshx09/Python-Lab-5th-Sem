# Dictionary creation
student_dict = {
    "name": "Alice",
    "age": 21,
    "course": "Computer Science",
    "marks": [85, 90, 88]
}

print("Dictionary:", student_dict)

# Accessing value using key
print("Name:", student_dict["name"])

# Adding new key–value pair
student_dict["year"] = "Final"
print("After adding year:", student_dict)

# Updating value
student_dict["age"] = 22
print("After updating age:", student_dict)

# Removing key–value pair
del student_dict["course"]
print("After deleting course:", student_dict)
