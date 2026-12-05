"""
[[1,1,1,2], [1,1,1], [1,1,2], ]
[1,1] 2
"""
class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        curr = []
        def backtrack(i):
            if i == len(nums):
                res.append(curr.copy())
                return
            curr.append(nums[i])
            backtrack(i + 1)
            num = curr.pop()
            j = i
            while j + 1 < len(nums) and num == nums[j + 1]:
                j += 1
            backtrack(j + 1)

        nums.sort()
        backtrack(0)
        return res