class Person:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print("Name:", self.name)


class Student(Person):
    def __init__(self, name, marks):
        super().__init__(name)
        self.marks = marks

    def show_marks(self):
        print("Marks:", self.marks)


name = input("Enter name: ")
marks = int(input("Enter marks: "))

s = Student(name, marks)
s.show_name()
s.show_marks()