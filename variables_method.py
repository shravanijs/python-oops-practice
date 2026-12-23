class Student:
    college = "Mumbai University"

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def show(self):
        print(f"{self.name}, {self.college}, {self.marks} marks")

    @classmethod
    def change_college(cls, new_name):
        cls.college = new_name

    @staticmethod
    def is_valid_marks(marks):
        return 0 <= marks <= 100


s1 = Student("Asha", 75)
s2 = Student("Ravi", 32)

s1.show()
s2.show()

Student.change_college("University of Mumbai")
s1.show()
s2.show()

print(Student.is_valid_marks(75))
print(Student.is_valid_marks(150))
