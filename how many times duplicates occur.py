Given an integer array nums, return true if any value appears at least twice in the array,
and return false if every element is distinct.
class Solution:   
  def containsDuplicate(self, nums):
       if len(nums)!=len(set(nums)):
           return True
       else:
           return False
solution=Solution()
nums=list(map(int,input("enter number:").split()))
print(solution.containsDuplicate(nums))
