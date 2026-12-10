#Program to insert and delete from dictionary:
student = {"name":"Pranav",
    "age":18,
    "branch":"CSE-AI"}

student["grade"] = "A"
print("After inserting:",student)

student.update({"city":"Pune","year":1})
print("After update:",student)

del student["age"]
print("after deleting",student)