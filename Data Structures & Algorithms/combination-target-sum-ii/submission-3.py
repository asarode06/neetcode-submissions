class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        curr = []
        def backtrack(i, currSum):
            if currSum == target:
                res.append(curr.copy())
                return
            if i == len(candidates) or currSum > target:
                return
            
            for j in range(i, len(candidates)): # [1,2,2,2,6] [1,2,2]
                if j > 0 and candidates[j] == candidates[j - 1] and i != j:
                    continue
                if currSum + candidates[j] > target:
                    return
                
                currSum += candidates[j]
                curr.append(candidates[j])
                backtrack(j + 1, currSum)
                currSum -= candidates[j]
                curr.pop()
        
        candidates.sort()
        backtrack(0, 0)
        return res