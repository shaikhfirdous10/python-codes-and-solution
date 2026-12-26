Write a Python program to find two elements in a given list whose sum equals a specified target value. 
Return the indices of those two elements.

def two_sum(nums,target):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i]+nums[j]==target:
                return[i,j]
nums=list(map(int,input("enter numbers:").split()))
target=int(input("ente target:")) 

print(two_sum(nums,target))              
     
