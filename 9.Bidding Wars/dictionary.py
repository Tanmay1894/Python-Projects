student_scores = {
    'Harry': 88,
    'Ron': 78,
    'Hermione': 95,
    'Draco': 75,
    'Neville': 60
}
for x in student_scores:
    if student_scores[x]>90:
        student_scores[x]="Outstanding"
    elif student_scores[x]>80:
        student_scores[x]="Exceeds Expectations"
    elif student_scores[x]>70:
        student_scores[x]="Acceptable"
    else:
        student_scores[x]="Fail"
print(student_scores)