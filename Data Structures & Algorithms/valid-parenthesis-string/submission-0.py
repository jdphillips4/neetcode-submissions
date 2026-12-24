class Solution:
    def checkValidString(self, s: str) -> bool:
        # decision tree n^3, greedy n
        # (,), * can be either or empty

        # left = num (, decrement if )
        # but wild card gives 2 choices, so need 2 variables
        # leftMax: maximum open left parentheses could have
        # leftMin: minimum open ( could have
        # represents valid range of possibilities, so dont let min go negative
        # can return true if leftMin == 0
        # if leftMax is negative return false (unrecoverable right parentheses)

        leftMin = 0
        leftMax = 0
        # inc/ dec both  if see ( or ), but if * diverge dec min up max, 
        # immediate false if max neg, reset min if neg, return leftMin == 0
        for c in s:
            if c == "(":
                leftMin += 1
                leftMax += 1
            elif c == ")":
                leftMin -= 1
                leftMax -= 1
            else: # *
                leftMin -= 1
                leftMax += 1
            if leftMax < 0:
                return False
            if leftMin < 0:
                leftMin = 0
        return leftMin == 0