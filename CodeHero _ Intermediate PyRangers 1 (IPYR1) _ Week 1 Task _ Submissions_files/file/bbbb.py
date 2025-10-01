


class Student:
    def __init__(self, name, age, grade, subject):
        self.name = name
        self.age = age
        self.grade = grade
        self.subject = subject

    def study (self, subject):
        print (f"{self.name}is studying {subject}")

name = input("Enter a name")
age = int (input("Enter your age"))
grade = int(input("Enter grade"))
subject = input("enter subject")

g = Student(name, age, grade, subject)
g.study(subject)