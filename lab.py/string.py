# Program: Demonstrate major string functions in Python

s = "  Hello World 123  "
s2 = "python programming"
s3 = "HELLO"
s4 = "hello\nworld"
s5 = "banana"

print("Original String:", s)

# ---------------------- CASE FUNCTIONS ----------------------
print("\n--- Case Conversion Functions ---")
print("upper():", s.upper())
print("lower():", s.lower())
print("title():", s.title())
print("capitalize():", s.capitalize())
print("swapcase():", s.swapcase())

# ---------------------- CHECK FUNCTIONS ----------------------
print("\n--- Checking Functions ---")
print("isalpha():", "abc".isalpha())
print("isdigit():", "123".isdigit())
print("isnumeric():", "123".isnumeric())
print("isalnum():", "abc123".isalnum())
print("isspace():", "   ".isspace())
print("islower():", "python".islower())
print("isupper():", s3.isupper())
print("istitle():", "Hello World".istitle())
print("isidentifier():", "my_var1".isidentifier())
print("isprintable():", "hello".isprintable())

# ---------------------- SEARCH FUNCTIONS ----------------------
print("\n--- Search & Find Functions ---")
print("find('o'):", s.find("o"))
print("rfind('o'):", s.rfind("o"))
print("count('l'):", s.count("l"))
print("startswith('  He'):", s.startswith("  He"))
print("endswith('123  '):", s.endswith("123  "))

# ---------------------- MODIFY FUNCTIONS ----------------------
print("\n--- Modify Functions ---")
print("replace('Hello', 'Hi'):", s.replace("Hello", "Hi"))
print("strip():", s.strip())
print("lstrip():", s.lstrip())
print("rstrip():", s.rstrip())
print("split():", s.strip().split())
print("splitlines():", s4.splitlines())
print("join(['a','b','c']):", "-".join(["a", "b", "c"]))

# ---------------------- ALIGNMENT & FORMAT ----------------------
print("\n--- Alignment & Formatting ---")
print("center(20, '*'):", s3.center(20, '*'))
print("ljust(10, '.'): ", s3.ljust(10, '.'))
print("rjust(10, '.'): ", s3.rjust(10, '.'))
print("zfill(10):", "42".zfill(10))
print("format():", "Name: {}, Age: {}".format("Tom", 20))

# ---------------------- TRANSLATE & MAP ----------------------
print("\n--- Translate & Mapping ---")
table = str.maketrans("aeiou", "12345")
print("translate():", "hello world".translate(table))

# ---------------------- PARTITION FUNCTIONS ----------------------
print("\n--- Partition Functions ---")
print("partition(' '):", s.partition(" "))
print("rpartition(' '):", s.rpartition(" "))

# ---------------------- ENCODING ----------------------
print("\n--- Encoding ---")
print("encode():", s.encode())
print("decode():", s.encode().decode())