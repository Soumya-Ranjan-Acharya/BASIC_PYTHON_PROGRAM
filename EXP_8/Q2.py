class student:
    def __init__(self, id, name, ads):
        self.id = id
        self.name = name
        self.ads = ads

    def get_student_details(self):
        print(f"The student id is {self.id}")
        print(f"The student name is {self.name}")
        print(f"The student add is {self.ads}")

s1 = student(999, "ramesh", "vskp")
s2 = student(786, "kalam sir", "rameshwaram")
s3 = student(123, "sir jamesh", "USA")

s1.get_student_details()
s2.get_student_details()
s3.get_student_details()