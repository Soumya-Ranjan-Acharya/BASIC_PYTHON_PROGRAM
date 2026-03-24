class student:
    def __init__(self, id, name, ads):
        self.id = id
        self.name = name
        self.ads = ads

    def get_student_details(self):
        print(f"The student id is {self.id}")
        print(f"The student name is {self.name}")
        print(f"The student add is {self.ads}")

students = []

nos = int(input("Enter number of students:"))

for i in range(nos):
    id = input("Enter student id:")
    name = input("Enter student name:")
    ads = input("Enter student address:")

    s1 = student(id, name, ads)
    students.append(s1)

print("Printing student details:\n")

for i in students:
    i.get_student_details()