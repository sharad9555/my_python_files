"""store marks of 5 different subjects in a dictionary.ask subject name as an
 input from the user. print the mars of that subject entered by user.If subject diws not exist ,print "invailid"  """

subject_marks_dict={
    "math":90,
    "english":85,
    "hindi":75,
    "computer science":88,
    "history":98
}
subject_name=input("enter subject name: ")

if subject_name in subject_marks_dict:
    print(subject_marks_dict[subject_name])

else:
    print("invailid subject")    
