class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show_result(self):
        if self.marks >= 40:
            print(self.name, "has passed")
        else:
            print(self.name, "has not passed")


n = int(input("How many students? "))

for i in range(n):
    name = input("Enter name: ")
    marks = int(input("Enter marks: "))
    s = Student(name, marks)
    s.show_result()