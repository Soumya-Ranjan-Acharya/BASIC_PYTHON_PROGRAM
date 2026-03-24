class student:
    def __init__(self, id=999, name="nameless", ads="unknown"):
        self.id = id
        self.name = name
        self.ads = ads

    def get_student_details(self):
        print(f"id: {self.id}, name: {self.name}, address: {self.ads}")

students = []

nos = int(input("Enter number of students:"))

for i in range(nos):
    s_status = int(input("Enter 1 for permanent and 2 for temporary student:"))

    if s_status == 1:
        id = input("Enter student id:")
        name = input("Enter student name:")
        ads = input("Enter student address:")
        s1 = student(id, name, ads)
    else:
        s1 = student()

    students.append(s1)

print("Printing student details:\n")

for i in students:
    i.get_student_details()