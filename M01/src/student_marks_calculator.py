total_marks = int(input())
marks = int(input())

def add_marks (marks):
    global total_marks
    subject_marks = marks
    total_marks +=subject_marks

add_marks (marks)
print(total_marks)