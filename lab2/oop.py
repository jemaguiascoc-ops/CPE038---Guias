
records = [
    ("S01", 85, 90, 78),
    ("S02", 70, 65, 72),
    ("S03", 92, 88, 95),
    ("S04", 60, 74, 68),
    ("S05", 79, 81, 84)
]


class Student:
    def __init__(self, student_id, score1, score2, score3):
        self.student_id = student_id
        self.score1 = score1
        self.score2 = score2
        self.score3 = score3

    def average(self):
        return (self.score1 + self.score2 + self.score3) / 3

    def status(self):
        return "PASSED" if self.average() >= 75 else "FAILED"


students = []

for record in records:
    student = Student(*record)
    students.append(student)

total = 0

for student in students:
    avg = student.average()
    print(f"{student.student_id} | {avg:.2f} | {student.status()}")
    total += avg

class_average = total / len(students)
print(f"Class Average: {class_average:.2f}")
