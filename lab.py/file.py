# -------------------------------
# WRITE TO A FILE
# -------------------------------
file = open("example.txt", "w")   # 'w' = write mode (overwrites file)
file.write("Hello, this is the first line.\n")
file.write("Writing into a file in Python.\n")
file.close()

print("Data written successfully.")

# -------------------------------
# APPEND TO A FILE
# -------------------------------
file = open("example.txt", "a")   # 'a' = append mode
file.write("This line is added later.\n")
file.close()

print("Data appended successfully.")

# -------------------------------
# READ FROM THE FILE
# -------------------------------
file = open("example.txt", "r")   # 'r' = read mode
content = file.read()
file.close()

print("\n--- File Content ---")
print(content)
