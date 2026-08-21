"""write a python program to combine two dictionary by adding values for common keys"""
d1={"a":300,"b":200,"c":300}
d2={"a":300,"b":400,"d":350}

result={}

for k,v in d1.items():
    result[k]=v

for k,v in d2.items():
    if k in result:
        result[k]=result[k]+v
    else:
        result[k]=v

print(result)

