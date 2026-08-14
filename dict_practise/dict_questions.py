#Ask subject name and marks from user and add it to a dictionary
marks={}

subject_count=int(input("enter your total subjects = "))

for _ in range(0,subject_count):
    subject_name=input("enter your subject name = ")
    subject_marks=int(input(f"enter marks for {subject_name} = "))
    marks[subject_name]=subject_marks
    #marks.update({subject_name:subject_marks})

print(marks)    