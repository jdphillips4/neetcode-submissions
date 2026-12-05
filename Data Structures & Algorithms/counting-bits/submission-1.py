class Solution:
    def countBits(self, n: int) -> List[int]:
        # number 1s for each integer 0 to n
        # use dp previous answers
        # becomes 1 at every % 2
        # then the rest is a repeat of problem before 1 + dp[]
        dp = [0] * (n + 1)
        offset = 1
        for i in range(1, n + 1): # not inclusive, start at 1 since 0 is 0
            if offset * 2 == i:
                offset = i # 4 would be 2 and start from there
            dp[i] = 1 + dp[i - offset]
        return dp
