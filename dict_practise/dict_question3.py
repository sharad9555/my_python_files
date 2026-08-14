"""write a python program to sum all the items in a dictionary"""
marks={
    "physics":88,
    "chemistry":89,
    "math":77,
    "english":64    
}
total=0
for i in marks.values():
    total=total+i
print(total)    
