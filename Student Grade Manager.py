class Student:
    def __init__(self, name, grade1, grade2, grade3, grade4):
        self.name = name
        self.grades = (grade1, grade2, grade3, grade4)

    def average_grade(self):
        return sum(self.grades) / len(self.grades) if self.grades else 0

# Lambda to determine grade category
grade_category = lambda avg: (
    'A' if avg >= 90 else 'B'
    if avg >= 80 else 'C'
    if avg >= 70 else 'D'
    if avg >= 60 else 'F'
)

userName = input("Enter student name: ")
grade1 = int(input("Enter grade 1: "))
grade2 = int(input("Enter grade 2: "))
grade3 = int(input("Enter grade 3: "))
grade4 = int(input("Enter grade 4: "))

student = Student(userName, grade1, grade2, grade3, grade4)
avg = student.average_grade()
category = grade_category(avg)

print(f"\nStudent: {student.name}")
print(f"Grades: {student.grades}")
print(f"Average: {avg:.2f}")
print(f"Grade Category: {category}")