def mini_select(data, columns="*", where=None):
    result = []

    for row in data:
        # APPLY WHERE FILTER
        if where:
            col, op, value = where.split()
            if op == "=" and str(row[col]) != value:
                continue

        # SELECT SPECIFIC COLUMNS
        if columns == "*":
            result.append(row)
        else:
            new_row = {col: row[col] for col in columns}
            result.append(new_row)

    return result


# Sample Data Structure
data = [
    {"id": "1", "name": "Alice", "age": "21"},
    {"id": "2", "name": "Bob", "age": "25"},
    {"id": "3", "name": "Charlie", "age": "23"}
]

# Example Calls
print(mini_select(data, columns=["name", "age"]))
print(mini_select(data, where="age = 25"))
