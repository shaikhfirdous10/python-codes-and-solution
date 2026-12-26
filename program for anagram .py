Write a Python program to determine whether two given strings are anagrams of each other.
Display an appropriate message indicating whether the strings are anagrams.

def is_anagram(s1,s2):
    s1=s1.lower().replace(" ","")
    s2=s2.lower().replace(" ","")
    s1=sorted(s1)
    s2=sorted(s2)#arranges he letters alphabetically
    if s1==s2:
        return True
    else:
        return False
s1=input("enter 1:")
s2=input("enter 2:")

print(is_anagram(s1,s2))
