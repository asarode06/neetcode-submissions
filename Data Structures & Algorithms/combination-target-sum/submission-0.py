"""
nums = [2,5,6,9]

res = []
target = 9
curr = []
sumCurr = 0
[]
[2]
[2,2] [2,6]


"""

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        curr = []
        sumCurr = 0
        def backtrack(i):
            nonlocal sumCurr
            for j in range(i, len(nums)):
                curr.append(nums[j])
                sumCurr += nums[j]
                if sumCurr >= target:
                    if sumCurr == target:
                        res.append(curr.copy())
                    curr.pop()
                    sumCurr -= nums[j]
                    break
                backtrack(j)
                curr.pop()
                sumCurr -= nums[j]
            return
        nums.sort()
        backtrack(0)
        return res
        