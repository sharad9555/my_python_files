"""ask a string from user.display the dictionary where each key is a character and value is the frequency of that character that comes in that string"""


my_string=input("enter string = ")
freq={}

for ch in my_string:
    if ch in freq:
        freq[ch]+=1

    else:
        freq[ch]=1

print(freq)            