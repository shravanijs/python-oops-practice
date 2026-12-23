class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def introduce(self):
        print(f"I am {self.name}, roll number {self.roll_no}")

    def has_passed(self):
        if self.marks >= 40:
            print(f"{self.name} has passed")
        else:
            print(f"{self.name} has not passed")


s1 = Student("Asha", 1, 75)
s2 = Student("Ravi", 2, 32)

s1.introduce()
s1.has_passed()
s2.introduce()
s2.has_passed()