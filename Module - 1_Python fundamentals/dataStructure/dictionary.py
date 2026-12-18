# A dictinary is something which stores information in key-value pairs
student = {
    "name": "Rahul",
    "age": 25,
    "marks": 85
}
# add a new key value pair
student["city"] = "New York"
student["age"] = 40

print(student)
print(student.get("name"))
print(student["name"])

#the output using get will be None if key is not existing, so its safer method to use
print(student.get("email", "Not available"))

# python gives an error if key doesn't exist
# print(student["email"])

# print(student[0]) ---------> we cannot access using index, we normally access data using the key
student2 = ["RAHUL", 25,85]
if 25 in student2:
    print("25 is present")
print(student2)

#Check whether a key Exists
if "email" in student:
    print("Email is available")
    print(student.get("email"))
    print(student["email"])
else:
    print("Email is not available")

# print all keys
print(student.keys())

# print all values
print(student.values())

# print both
print(student.items())

# check if student city is new york or not
list = student.values()
print(list)

for i in student.values():
    if i == "New York":
        print("yes new york is available")


# Remove a key
student.pop("name")
print(student)

# Remove all entry
student.clear()
print(student)
