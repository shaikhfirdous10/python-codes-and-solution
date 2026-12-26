Write a Python program to identify and return the first non-repeating character in a given string. 
If all characters are repeated, display an appropriate message.

def first_unique(s):
    s=s.lower()
    for i in range(len(s)):
         count=s.count(s[i])
         if count==1:
             return s[i]
         
    return None
user_input=input("enter :")
print(first_unique(user_input))
