"""
n = 1
0 f, 1 b
(
"""
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        curr = []
        def backtrack(l, r):
            if l == 0 and r == 0:
                res.append("".join(curr))
            
            if l > 0:
                curr.append('(')
                backtrack(l - 1, r)
                curr.pop()
            if r > 0 and r > l:
                curr.append(')')
                backtrack(l, r - 1)
                curr.pop()
        backtrack(n, n)
        return res
            
