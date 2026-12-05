"""
[1,2,3]

[1]
[1,2]
[1,2,3]
[1,3]
[1,3,2]
"""

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        curr = []
        currSet = set()
        def backtrack(i):
            if i == len(nums):
                res.append(curr.copy())
            
            for num in nums:
                if num in currSet:
                    continue
                curr.append(num)
                currSet.add(num)
                backtrack(i+1)
                curr.pop()
                currSet.remove(num)
        backtrack(0)
        return res
                
