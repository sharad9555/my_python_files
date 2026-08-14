"""convert two list in to dictionary ,make two list on your own of same lenght, and convert them to dictionarty
"""
lst1=["python","good","done","bye"]
lst2=[54,"wow","aniridh",99]
result={}
for i in range(0,len(lst1)):
    result[lst1[i]]=lst2[i]

print(result)    