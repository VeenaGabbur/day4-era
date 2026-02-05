student = {
    "name": "Veena",
    "age": 20,
    "course": "CS"
}
print(student)
print(student["name"]) 
print(student["age"]) 
print(student["course"])
 
print(student.get("age"))
print(student.get("grade", "Not Found"))
print(student.update({"age": 21, "grade": "A"}))
print(student.pop("course"))
print(student.popitem())
print(student.popitem())

print(student.keys())
print(student.values())
print(student.items())

print(student.clear())
print(student.copy())
print(new_student = student.copy())

for key, value in student.items():
    print(key, ":", value)