class Student:
    college = ""
    count = 0

    def __init__(self, name):
        self.name = name
        Student.count = Student.count + 1

    def show(self):
        print(self.name, "studies at", Student.college)


Student.college = input("Enter college name: ")
n = int(input("How many students? "))

for i in range(n):
    name = input("Enter name: ")
    s = Student(name)
    s.show()

print("Total students:", Student.count)