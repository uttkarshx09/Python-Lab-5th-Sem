my_string = "hello, World!"

print(my_string)

capitalized_H = my_string[:1].upper() + my_string[1:]
print("'H' capitalized:", capitalized_H)

first_letter = my_string[0:1]
print("First letter:", first_letter)

all_letters = my_string[::]
print("All letters:", all_letters)

upper_string = my_string.upper()
print("Uppercase:", upper_string)

lower_string = my_string.lower()
print("Lowercase:", lower_string)

split_string = my_string.split()
print("Split:", split_string)

split_by_l = my_string.split('l')
print("Split by 'l':", split_by_l)

print("hello{}".format(", Jago Jago Jago Subah Hogyi"))

print("sum is {}".format(5 + 10))

print("The Quick{1}{0}".format(" Fox", " Brown"))

print("The Sum %s" % (3 + 2))

x = 10
y = 11
z = x / y
print("The value of z is {:.2f}".format(z))
print("The value of z is {}".format(z))

my_list = [20, 12, 34, 24, 5]
print("List:", my_list)
sliced_list = my_list[0:2]
print("Sliced list (index 0 to 2):", sliced_list + ["19"])

my_list.append(99)
print("After append:", my_list)

my_list.sort()
print("After sort:", my_list)

popped_element = my_list.pop()
print("After pop:", my_list)
print("Popped element:", popped_element)

my_list.sort()
print("After sort:", my_list)

matrix = [
	[1, 2, 3],
	[4, 5, 6],
	[7, 8, 9]
]
print("Matrix:")
for row in matrix:
	print(row)
print("Second row:", matrix[1])

my_dict = {"name": "Alice", "age": 25, "city": "New York"}
print("Dictionary:", my_dict)

print("Name:", my_dict["name"])

my_dict["age"] = 26
print("Updated age:", my_dict["age"])

my_dict["country"] = "USA"
print("Added country:", my_dict)

removed_city = my_dict.pop("city")
print("Removed city:", removed_city)
print("Dictionary after removal:", my_dict)

for key, value in my_dict.items():
    print(f"{key}: {value}")