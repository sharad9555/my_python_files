""" store name as a key.and 5 marks in a list as a value in dictionary .
Store details of at least 5 student.print the name of the student who got highest marks"""

student_data={
    "student1":[34,46,49,23,37],
    "student2":[45,32,50,34,44],
    "student3":[34,23,18,50,44],
    "student4":[44,33,22,34,45],
    "student5":[34,44,44,33,50]

}
highest_marks=0
highest_student_name=" "

for name,marks in student_data.items():
    total=sum(marks)
    if total >highest_marks:
        highest_marks=total
        highest_student_name=name

print(f"highest marks is {highest_marks} and student name is :{highest_student_name}")


