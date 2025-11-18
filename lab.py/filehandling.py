import os

# -----------------------------
# 1. WRITE to a file (create + write)
# -----------------------------
with open("sample.txt", "w") as f:
    f.write("Hello, this is a new file.\n")
    f.write("Writing again.\n")

# -----------------------------
# 2. READ a file
# -----------------------------
with open("sample.txt", "r") as f:
    print("Reading complete file:")
    print(f.read())

# -----------------------------
# 3. APPEND to file
# -----------------------------
with open("sample.txt", "a") as f:
    f.write("This line is appended.\n")

# -----------------------------
# 4. READ line by line
# -----------------------------
with open("sample.txt", "r") as f:
    print("\nReading line by line:")
    for line in f:
        print(line, end="")

# -----------------------------
# 5. READ + WRITE using r+
# -----------------------------
with open("sample.txt", "r+") as f:
    data = f.read()
    f.write("\nAdded using r+ mode.")

# -----------------------------
# 6. WRITE + READ using w+
# -----------------------------
with open("newfile.txt", "w+") as f:
    f.write("This file is created using w+ mode.")
    f.seek(0)
    print("\n\nContent of newfile.txt:")
    print(f.read())

# -----------------------------
# 7. CHECK if file exists
# -----------------------------
print("\nChecking file existence:")
if os.path.exists("sample.txt"):
    print("sample.txt exists")
else:
    print("sample.txt does not exist")

# -----------------------------
# 8. COPY content from sample.txt to copy.txt
# -----------------------------
with open("sample.txt", "r") as src, open("copy.txt", "w") as dest:
    for line in src:
        dest.write(line)

print("\nContent copied to copy.txt")

# -----------------------------
# 9. DELETE a file
# -----------------------------
if os.path.exists("to_delete.txt"):
    os.remove("to_delete.txt")
else:
    print("\nFile 'to_delete.txt' not found, so cannot delete.")

# -----------------------------
# 10. ERROR HANDLING example
# -----------------------------
try:
    with open("nofile.txt", "r") as f:
        print(f.read())
except FileNotFoundError:
    print("\nError: nofile.txt does not exist!")
