
records = [
    ("S01", 85, 90, 78),
    ("S02", 70, 65, 72),
    ("S03", 92, 88, 95),
    ("S04", 60, 74, 68),
    ("S05", 79, 81, 84)
]


def average(record):
    student_id, score1, score2, score3 = record
    return (score1 + score2 + score3) / 3


def summary(records):
    total = 0

    for record in records:
        student_id = record[0]
        avg = average(record)

        status = "PASSED" if avg >= 75 else "FAILED"

        print(f"{student_id} | {avg:.2f} | {status}")
        total += avg

    class_average = total / len(records)
    print(f"Class Average: {class_average:.2f}")


summary(records)
