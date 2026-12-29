# title: 2. Functions, loops and if/else: a letter-grade helper
def letter_grade(score):
    """Turn a numeric score (0-100) into a letter grade."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    return "F"

scores = {"Ana": 93, "Ben": 81, "Chen": 67, "Dara": 74, "Eli": 55}

counts = {}
for name, score in scores.items():
    grade = letter_grade(score)
    counts[grade] = counts.get(grade, 0) + 1
    print(f"{name:<5} {score:>3}  ->  {grade}")

print("\nGrade counts:", counts)

# Try it: change a score above, or add a new student, then run again.
